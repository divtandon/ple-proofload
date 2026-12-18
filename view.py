"""Renders an image file or a PDF page for a model to look at."""

import io
import warnings

import pypdfium2
from PIL import Image

MAX_SIDE = 1600  # pixels; a model sees large sheets shrunk, so detail needs a region
MAX_BYTES = 3_000_000


def box(region):
  """Checks `region`, [left, top, right, bottom] as fractions of the sheet."""
  try:
    left, top, right, bottom = (float(v) for v in region or (0, 0, 1, 1))
  except (TypeError, ValueError):
    left = top = right = bottom = 0
  if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
    raise ValueError("region must be [left, top, right, bottom], fractions from 0 to 1")
  return left, top, right, bottom


def pdf_page(data, page, region):
  """Draws the region of a PDF page at full output size; returns (image, description)."""
  left, top, right, bottom = region
  doc = pypdfium2.PdfDocument(data)
  try:
    if not 1 <= page <= len(doc):
      raise ValueError(f"the PDF has {len(doc)} page(s); there is no page {page}")
    sheet = doc[page - 1]
    w, h = sheet.get_size()
    scale = MAX_SIDE / max(w * (right - left), h * (bottom - top))
    crop = (w * left, h * (1 - bottom), w * (1 - right), h * top)  # cut from left, bottom, right, top
    return sheet.render(scale=scale, crop=crop).to_pil(), f"page {page} of {len(doc)}"
  finally:
    doc.close()


def picture(data, region):
  """Cuts the region out of an image file; returns (image, description)."""
  with warnings.catch_warnings():
    warnings.simplefilter("ignore", Image.DecompressionBombWarning)
    image = Image.open(io.BytesIO(data))
    image.load()
  w, h = image.size
  left, top, right, bottom = region
  cut = (int(w * left), int(h * top), max(int(w * right), int(w * left) + 1), max(int(h * bottom), int(h * top) + 1))
  return image.crop(cut), f"{w}x{h} pixels"


def render(data, page=1, region=None):
  """Returns (PNG or JPEG bytes in RGB, at most MAX_SIDE a side, and a note for the model)."""
  region = box(region)
  try:
    image, note = pdf_page(data, int(page), region) if data.startswith(b"%PDF-") else picture(data, region)
    if image.mode in ("RGBA", "LA", "P"):  # transparent areas would turn black
      image = image.convert("RGBA")
      image = Image.alpha_composite(Image.new("RGBA", image.size, "white"), image)
    image = image.convert("RGB")
  except (OSError, SyntaxError, Image.DecompressionBombError, pypdfium2.PdfiumError) as exc:
    raise ValueError(f"cannot show this file as an image: {exc}") from exc
  if max(image.size) > MAX_SIDE:
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    note += f", shown at {image.width}x{image.height}; pass region to zoom into small text"
  out = io.BytesIO()
  image.save(out, "PNG")
  if out.tell() > MAX_BYTES:
    out = io.BytesIO()
    image.save(out, "JPEG", quality=85)
  return out.getvalue(), note
