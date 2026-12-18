"""Flags hollow deliverables: empty files, placeholder text, identical copies,
near-empty worksheets and CSV rows that don't match their header.

The harness runs this in the task container (stdlib only) on the files the agent
wrote, because the model reports "verified" without opening its files.

Usage: python3 - MARKER DIR...  (checks files under DIR newer than MARKER)
"""
import csv
import hashlib
import io
import os
import re
import sys
import zipfile

PLACEHOLDER = re.compile(
    rb"\b(dummy|placeholder|lorem ipsum|initial version|to be completed|tbd|todo)\b", re.I)
TEXT = (".md", ".txt", ".csv", ".json", ".py", ".dxf", ".html", ".tex")


def worksheet_rows(data):
  """Sheet names with at most one data row (a header plus one), or None."""
  try:
    z = zipfile.ZipFile(io.BytesIO(data))
    names = re.findall(rb'<sheet [^>]*name="([^"]+)"', z.read("xl/workbook.xml"))
    thin = []
    for i, name in enumerate(names, 1):
      sheet = f"xl/worksheets/sheet{i}.xml"
      if sheet in z.namelist() and z.read(sheet).count(b"<row ") <= 2:
        thin.append(name.decode())
    return thin
  except (zipfile.BadZipFile, KeyError):
    return None


def check_one(name, data):
  if not data:
    return [f"{name}: empty file"]
  low = name.lower()
  out = []
  if low.endswith(TEXT) and PLACEHOLDER.search(data[:200000]):
    out.append(f"{name}: placeholder text ({PLACEHOLDER.search(data).group().decode()!r})")
  if low.endswith(".csv"):
    rows = list(csv.reader(io.StringIO(data.decode("utf-8", "replace"))))
    rows = [r for r in rows if r]
    if len(rows) > 1:
      bad = sum(len(r) != len(rows[0]) for r in rows[1:])
      if bad:
        out.append(f"{name}: {bad} of {len(rows) - 1} rows have a different number of fields"
                   f" than the header ({len(rows[0])})")
  if low.endswith(".xlsx"):
    thin = worksheet_rows(data)
    if thin is None:
      out.append(f"{name}: not a readable workbook")
    elif thin:
      out.append(f"{name}: sheets {', '.join(thin)} have at most one data row")
  if low.endswith(".zip"):
    try:
      z = zipfile.ZipFile(io.BytesIO(data))
      members = {f"{name}/{i.filename}": z.read(i) for i in z.infolist() if not i.is_dir()}
    except zipfile.BadZipFile:
      return out + [f"{name}: not a readable zip"]
    out += check(members)
  return out


def check(files):
  """Findings for `files`: paths, or a {name: bytes} dict (zip members)."""
  if not isinstance(files, dict):
    files = {os.path.basename(str(p)): open(p, "rb").read() for p in files}
  out, seen = [], {}
  for name, data in files.items():
    if os.path.basename(name).startswith("."):
      continue
    out += check_one(name, data)
    if len(data) > 64:
      seen.setdefault(hashlib.sha256(data).hexdigest(), []).append(name)
  for names in seen.values():
    if len(names) > 1:
      out.append(f"identical files: {', '.join(names)}")
  return out


MISSING = ("NO DELIVERABLE SAVED: no file has been written in the task's folders. Files in /tmp are not graded."
           " If the task asks for files, write a complete version to the required path now.")


def main(marker, dirs):
  since = os.path.getmtime(marker)
  paths = []
  for d in dirs:
    for root, _, names in os.walk(d):
      paths += [os.path.join(root, n) for n in names
                if not n.startswith(".") and os.path.exists(os.path.join(root, n))
                and os.path.getmtime(os.path.join(root, n)) > since]
  if not paths:
    print(MISSING)
  files = {}
  for p in paths[:200]:
    try:
      if os.path.getsize(p) < 50_000_000:
        files[p] = open(p, "rb").read()
    except OSError:
      pass
  for line in check(files):
    print(line)


if __name__ == "__main__":
  main(sys.argv[1], sys.argv[2:])
