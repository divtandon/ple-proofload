import asyncio
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
serve = pytest.importorskip("serve")  # needs requirements.txt (openai)


class FakeSession:
  workdir, instruction, final_message = "/work", "Size the beam.", ""

  def __init__(self, left, lint=""):
    self.left, self.lint, self.commands = left, lint, []

  async def exec(self, command, timeout_sec=120):
    self.commands.append(command)
    out = self.lint if command.startswith("python3 - ") else ""
    return {"exit_code": 0, "output": out}

  def time_left(self):
    return self.left

  async def log(self, text):
    pass


def run(left, answers, tokens=0, lint="", cached=0):
  agent = serve.Agent(FakeSession(left, lint))
  replies = iter(answers)

  async def no_mcp():
    return ""

  async def complete(**_):
    reply, answer = serve.Reply(), next(replies)
    agent.prompt_tokens, agent.cached_tokens = tokens, cached
    if isinstance(answer, dict):  # a tool call
      reply.calls = {0: {"id": "c", "name": "bash", "arguments": json.dumps(answer),
                         "extra": {}, "function_extra": {}}}
      reply.finish = "tool_calls"
    else:
      reply.text, reply.finish = answer, "stop"
    return reply

  ran = []

  async def bash(command, timeout_sec=120):
    ran.append(command)
    return "exit code 0\nsame"

  agent.bash = bash
  agent.ran = ran

  agent.connect_mcp, agent.complete = no_mcp, complete
  return asyncio.run(agent.run()), agent.messages, agent.ran


def prompts(messages):
  return [m for m in messages if (m["content"] or "").startswith(serve.CHECK_PROMPT)]


def test_review_turn_given_once_before_finishing():
  out, messages, _ = run(3600, ["Done: beam.md", "Checked; fixed units. beam.md"])
  assert out == "Checked; fixed units. beam.md"
  assert len(prompts(messages)) == 1


def test_no_review_when_time_is_short():
  out, messages, _ = run(serve.FINISH_MARGIN_SEC + 60, ["Done: beam.md"])
  assert out == "Done: beam.md" and not prompts(messages)


def test_repeat_guard_stops_third_identical_call():
  grep, ls = {"command": "grep -r 131 ."}, {"command": "ls"}
  _, messages, ran = run(3600, [grep, grep, grep, grep, ls, grep, "Done", "Done"])
  assert ran == ["grep -r 131 .", "grep -r 131 .", "ls", "grep -r 131 ."]
  notes = [m for m in messages if m["role"] == "tool" and m["content"].startswith("Not run")]
  assert len(notes) == 2


def test_time_budget_ends_the_run(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_SEC", 0)
  out, messages, ran = run(3600, ["Summary: partial beam.md", {"command": "ls"}])
  assert out == "Summary: partial beam.md" and ran == []
  assert "budget" in messages[-1]["content"]


def test_token_budget_ends_the_run(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_TOKENS", 2_500_000)
  ls = {"command": "ls"}
  out, _, ran = run(3600, [ls, ls | {"timeout_sec": 5}, {"command": "pwd"}, "Summary", "x"],
                    tokens=1_000_000)
  assert out == "Summary" and len(ran) == 3


def test_repeated_guard_hits_end_the_run():
  grep = {"command": "grep -r 131 ."}
  answers = [grep] * (2 + serve.GUARD_STOP) + ["Summary: stopped looping", "x"]
  out, messages, ran = run(3600, answers)
  assert out == "Summary: stopped looping" and len(ran) == 2


def test_review_turn_lists_hollow_deliverables():
  out, messages, _ = run(3600, ["Done", "Fixed"], lint="out/basis.md: placeholder text ('dummy')\n")
  [review] = prompts(messages)
  assert "out/basis.md: placeholder text ('dummy')" in review["content"]


def test_review_turn_without_findings_is_the_plain_prompt():
  _, messages, _ = run(3600, ["Done", "Fixed"])
  assert [m["content"] for m in prompts(messages)] == [serve.CHECK_PROMPT]


def test_review_turn_comes_before_the_budget_runs_out(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_TOKENS", 2_500_000)
  ls = {"command": "ls"}
  out, messages, ran = run(3600, [ls, {"command": "pwd"}, {"command": "ls -l"}, "Summary", "x"],
                           tokens=1_000_000)
  [review] = prompts(messages)
  assert "budget" in review["content"] and out == "Summary"


def test_leaked_call_with_recipient():
  text = '<|channel|>commentary to=functions.bash <|constrain|>json<|message|>{"command": "ls"}'
  assert serve.leaked_call(text) == ("bash", '{"command": "ls"}')


def test_leaked_call_without_recipient_is_matched_by_its_arguments():
  assert serve.leaked_call('<|channel|>commentary<|message|>{\n  "path": "task.md"\n}')[0] == "read_file"
  assert serve.leaked_call('<|message|>{"path": "a.md", "content": "x"}')[0] == "write_file"


def test_plain_text_and_bad_json_are_not_calls():
  assert serve.leaked_call("Done: wrote out.md") is None
  assert serve.leaked_call("<|message|>{not json") is None


def test_a_call_written_as_text_is_run():
  leaked = '<|channel|>commentary<|message|>{"command": "ls -R"}'
  out, _, ran = run(3600, [leaked, "Done", "Checked. Done"])
  assert ran == ["ls -R"] and out == "Checked. Done"


def test_a_burst_of_identical_calls_in_one_reply_is_one_refusal():
  agent = serve.Agent(FakeSession(3600))
  burst = serve.Reply()
  call = {"name": "bash", "arguments": json.dumps({"command": "ls"}), "extra": {}, "function_extra": {}}
  burst.calls = {i: {**call, "id": f"c{i}"} for i in range(3 + serve.GUARD_STOP)}
  burst.finish = "tool_calls"
  answers = iter([burst, "Wrote memo.md", "Checked. memo.md"])

  async def complete(**_):
    a = next(answers)
    if isinstance(a, str):
      r = serve.Reply(); r.text, r.finish = a, "stop"; return r
    return a

  async def no_mcp():
    return ""

  async def bash(command, timeout_sec=120):
    return "exit code 0\nsame"

  agent.connect_mcp, agent.complete, agent.bash = no_mcp, complete, bash
  assert asyncio.run(agent.run()) == "Checked. memo.md"


def test_empty_replies_are_retried_until_the_model_acts():
  # gpt-oss on Vertex returns an empty reply about half the time
  agent = serve.Agent(FakeSession(3600))
  empty = [""] * (serve.EMPTY_STOP - 1)
  answers = iter(empty + ["Wrote memo.md", "Checked. memo.md"])

  async def complete(**_):
    r = serve.Reply(); r.text, r.finish = next(answers), "stop"; return r

  async def no_mcp():
    return ""

  agent.connect_mcp, agent.complete = no_mcp, complete
  assert asyncio.run(agent.run()) == "Checked. memo.md"


def drafts(messages):
  return [m for m in messages if m["role"] == "user" and m["content"].startswith(serve.DRAFT_PROMPT)]


def test_cached_tokens_count_at_their_price(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_TOKENS", 2_500_000)
  calls = [{"command": f"echo {i}"} for i in range(8)]
  # 8 calls of 1M tokens, all cached: 0.8M at a tenth of the price, so no budget stop
  out, _, ran = run(3600, calls + ["Done", "Checked"], tokens=1_000_000, cached=1_000_000)
  assert out == "Checked" and len(ran) == 8


def test_agent_is_told_the_budget_not_the_kits_time():
  _, messages, _ = run(6 * 3600, [{"command": "ls"}, "Done", "Checked"])
  assert "about 20 minutes in total" in messages[0]["content"]
  [result] = [m for m in messages if m["role"] == "tool"]
  assert result["content"].endswith(("[19 minutes left]", "[20 minutes left]"))


def test_draft_is_requested_once_when_nothing_is_saved(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_TOKENS", 10_000_000)
  calls = [{"command": f"echo {i}"} for i in range(6)]
  _, messages, _ = run(3600, calls + ["Done", "Checked"], tokens=1_000_000,
                       lint=serve.deliverable_check.MISSING + "\n")
  assert len(drafts(messages)) == 1
  assert not prompts(messages[:messages.index(drafts(messages)[0])])  # before the review


def test_no_draft_request_when_a_file_is_saved(monkeypatch):
  monkeypatch.setattr(serve, "BUDGET_TOKENS", 10_000_000)
  calls = [{"command": f"echo {i}"} for i in range(6)]
  _, messages, _ = run(3600, calls + ["Done", "Checked"], tokens=1_000_000)
  assert not drafts(messages)


def test_usage_records_cached_tokens():
  agent, reply = serve.Agent(FakeSession(3600)), serve.Reply()

  async def usage(*_, **__):
    pass

  agent.session.usage = usage
  reply.usage = serve.types.SimpleNamespace(
      prompt_tokens=100, completion_tokens=5,
      prompt_tokens_details=serve.types.SimpleNamespace(cached_tokens=80))
  asyncio.run(agent.record(reply))
  assert agent.cached_tokens == 80
