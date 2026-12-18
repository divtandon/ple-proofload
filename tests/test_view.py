import asyncio
import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
Image = pytest.importorskip("PIL.Image")
pytest.importorskip("pypdfium2")
view = pytest.importorskip("view")
serve = pytest.importorskip("serve")
from test_serve_check import FakeSession  # noqa: E402


def sheet(size=(400, 200), mode="RGB", fmt="PNG"):
  """A white sheet whose right half is black."""
  image = Image.new("L", size, 255)
  image.paste(0, (size[0] // 2, 0, size[0], size[1]))
  out = io.BytesIO()
  image.convert(mode).save(out, fmt)
  return out.getvalue()


def opened(data):
  return Image.open(io.BytesIO(data))


@pytest.mark.parametrize("mode", ["L", "RGBA", "P", "1"])
def test_images_become_rgb(mode):
  data, _ = view.render(sheet(mode=mode))
  assert opened(data).mode == "RGB"


def test_large_sheet_is_shrunk_and_note_offers_zoom():
  data, note = view.render(sheet((6800, 4400)))
  assert max(opened(data).size) == view.MAX_SIDE
  assert "6800x4400" in note and "region" in note


def test_region_zooms_into_the_original():
  data, _ = view.render(sheet((6800, 4400)), region=[0.5, 0, 0.6, 0.1])
  image = opened(data)
  assert image.size == (680, 440) and image.getpixel((300, 200)) == (0, 0, 0)


@pytest.mark.parametrize("region", [[0, 0, 1], [0.5, 0, 0.5, 1], [0, 0, 2, 1], ["a", 0, 1, 1], "all"])
def test_bad_region_is_refused(region):
  with pytest.raises(ValueError):
    view.render(sheet(), region=region)


def test_pdf_page_and_region():
  pdf = sheet(fmt="PDF")
  data, note = view.render(pdf, page=1, region=[0.6, 0.2, 0.9, 0.8])
  image = opened(data)
  assert max(image.size) == view.MAX_SIDE and image.getpixel((200, 200))[0] < 30
  assert "page 1 of 1" in note
  with pytest.raises(ValueError, match="1 page"):
    view.render(pdf, page=2)


@pytest.mark.parametrize("data", [b"not an image", b"%PDF-broken", b""])
def test_unreadable_file_is_a_value_error(data):
  with pytest.raises(ValueError):
    view.render(data)


def agent_with(data=None):
  agent = serve.Agent(FakeSession(3600))

  async def read_file(path):
    return data or sheet()

  agent.session.read_file = read_file
  return agent


def look(agent, calls=1, turns=1):
  """Runs the loop: `turns` replies of `calls` view_image calls each, then an answer."""
  n = 0

  async def no_mcp():
    return ""

  async def complete(**_):
    nonlocal n
    reply = serve.Reply()
    n += 1
    if n <= turns:
      reply.calls = {i: {"id": f"c{n}-{i}", "name": "view_image", "extra": {}, "function_extra": {},
                         "arguments": f'{{"path": "s{n}-{i}.png"}}'} for i in range(calls)}
      reply.finish = "tool_calls"
    else:
      reply.text, reply.finish = "Done.", "stop"
    return reply

  agent.connect_mcp, agent.complete = no_mcp, complete
  asyncio.run(agent.run())
  return agent.messages


def images(messages):
  return [p for m in messages if isinstance(m.get("content"), list) for p in m["content"] if p["type"] == "image_url"]


def test_image_follows_all_tool_results_of_the_turn():
  messages = look(agent_with(), calls=2)
  roles = [m["role"] for m in messages[2:6]]
  assert roles == ["assistant", "tool", "tool", "user"]
  assert len(images([messages[5]])) == 2
  assert images(messages)[0]["image_url"]["url"].startswith("data:image/")


def test_old_images_are_dropped():
  messages = look(agent_with(), turns=serve.MAX_IMAGES + 1)
  assert len(images(messages)) == serve.KEEP_IMAGES
  assert "view it again" in str(messages)


def test_image_does_not_count_as_text_tokens():
  agent = agent_with()
  look(agent)
  size = len(images(agent.messages)[0]["image_url"]["url"])
  images(agent.messages)[0]["image_url"]["url"] += "A" * 4_000_000
  assert agent.estimate_prompt_tokens() < 10_000 + size


def test_model_without_vision_continues_without_images():
  agent = agent_with()
  look(agent)
  assert asyncio.run(agent.remedy("400: image input is not supported by this model"))
  assert not images(agent.messages)
  assert "cannot read images" in asyncio.run(agent.run_tool("view_image", {"path": "a.png"}))
  assert not asyncio.run(agent.remedy("400: image input is not supported by this model"))


def test_responses_api_gets_its_own_image_format():
  agent = agent_with()
  look(agent)
  parts = [i for i in serve.response_input(agent.messages) if isinstance(i.get("content"), list)][0]["content"]
  assert {p["type"] for p in parts} == {"input_text", "input_image"}
  assert isinstance([p for p in parts if p["type"] == "input_image"][0]["image_url"], str)
