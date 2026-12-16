import asyncio
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
serve = pytest.importorskip("serve")  # needs requirements.txt (openai)


class FakeSession:
  workdir = "/work"
  limits = {}

  def __init__(self, data, output, code=0):
    self.data, self.output, self.code, self.commands = data, output, code, []

  async def read_file(self, path):
    return self.data

  async def exec(self, command, timeout):
    self.commands.append(command)
    return {"exit_code": self.code, "output": self.output}

  def time_left(self):
    return None


def read(session, path="plans/sheet 1.pdf"):
  return asyncio.run(serve.Agent(session).read_file(path))


def test_pdf_text_is_extracted():
  s = FakeSession(b"%PDF-1.7\0...", "SHEET A-101\fNOTES")
  out = read(s)
  assert "SHEET A-101" in out and out.startswith("[text extracted from PDF")
  assert "'/work/plans/sheet 1.pdf'" in s.commands[0]  # quoted, workdir-relative


def test_pdf_without_text_says_so():
  for code, output in ((1, "pdftotext: not found"), (0, "")):
    assert "no extractable text" in read(FakeSession(b"%PDF-1.4", output, code))


def test_other_binary_unchanged():
  assert "binary file" in read(FakeSession(b"PK\3\4\0\0", ""), "a.xlsx")


def test_read_file_typed_as_shell_command_runs_the_tool():
  s = FakeSession(b"%PDF-1.7", "MEMO TEXT")
  out = asyncio.run(serve.Agent(s).bash("read_file './Val/memo 1.pdf'"))
  assert "MEMO TEXT" in out and "'/work/./Val/memo 1.pdf'" in s.commands[0]


def test_other_shell_commands_unchanged():
  s = FakeSession(b"", "hi")
  assert asyncio.run(serve.Agent(s).bash("read_file a.pdf && ls")).startswith("exit code 0")
  assert s.commands == ["read_file a.pdf && ls"]
