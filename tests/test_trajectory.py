import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import trajectory  # noqa: E402


def step(cmd, code):
    return {"source": "agent", "message": "",
            "tool_calls": [{"function_name": "exec", "arguments": {"command": cmd}}],
            "observation": {"results": [{"content": f"exit_code={code}\nout"}]}}


TRAJ = {"steps": [{"source": "user", "message": "task"},
                  step("pdftotext spec.pdf -", 0),
                  step("cat plan.xlsx", 1),
                  {"source": "agent", "message": "done, memo written"}],
        "final_metrics": {"total_prompt_tokens": 10, "total_completion_tokens": 2}}


def test_counts_tools_failures_and_file_types():
    s = trajectory.summarize(TRAJ)
    assert s["steps"] == 3
    assert s["tools"] == {"exec": 2}
    assert s["failed_commands"] == 1
    assert s["first_failures"] == ["cat plan.xlsx"]
    assert s["file_types"] == {"pdf": 1, "xlsx": 1}
    assert s["final_message_chars"] == len("done, memo written")


def test_empty_trajectory():
    s = trajectory.summarize({})
    assert s["steps"] == 0 and s["failed_commands"] == 0
