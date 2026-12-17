import asyncio
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
serve = pytest.importorskip("serve")  # needs requirements.txt (openai)


class FakeSession:
  async def log(self, text):
    pass


def call(**args):
  return asyncio.run(serve.Agent(FakeSession()).run_tool("units", args))


def test_units_tool_converts_to_six_figures():
  assert call(value=1, from_unit="kip", to_unit="kN") == "4.44822 kN"


def test_units_tool_refuses_mismatched_dimensions():
  assert call(value=1, from_unit="kN", to_unit="m").startswith("error: dimensions differ")


def test_units_tool_names_ambiguous_units():
  assert "lbm or lbf" in call(value=1, from_unit="lb", to_unit="kg")


def test_units_tool_is_offered_and_prompted():
  assert "units" in [t["function"]["name"] for t in serve.TOOLS]
  assert "units tool" in serve.SYSTEM
