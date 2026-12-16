import asyncio
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
serve = pytest.importorskip("serve")  # needs requirements.txt (openai)


class FakeSession:
  workdir, instruction, final_message = "/work", "Size the beam.", ""

  def __init__(self, left):
    self.left = left

  def time_left(self):
    return self.left

  async def log(self, text):
    pass


def run(left, answers):
  agent = serve.Agent(FakeSession(left))
  replies = iter(answers)

  async def no_mcp():
    return ""

  async def complete(**_):
    reply = serve.Reply()
    reply.text, reply.finish = next(replies), "stop"
    return reply

  agent.connect_mcp, agent.complete = no_mcp, complete
  return asyncio.run(agent.run()), agent.messages


def prompts(messages):
  return [m for m in messages if m["content"] == serve.CHECK_PROMPT]


def test_review_turn_given_once_before_finishing():
  out, messages = run(3600, ["Done: beam.md", "Checked; fixed units. beam.md"])
  assert out == "Checked; fixed units. beam.md"
  assert len(prompts(messages)) == 1


def test_no_review_when_time_is_short():
  out, messages = run(serve.FINISH_MARGIN_SEC + 60, ["Done: beam.md"])
  assert out == "Done: beam.md" and not prompts(messages)
