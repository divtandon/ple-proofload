import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import triage  # noqa: E402

GREP = 'harness: bash {"command": "grep -r 131 ."}'
LOG = "\n".join([
    "Harbor session x",
    GREP,
    GREP,
    GREP,
    'harness: read_file {"path": "a/b.PDF"}',
    "harness: review turn: asked the model to check its work",
    "harness: repeat guard: bash x3",
])


def test_count_log():
    c = triage.count_log(LOG)
    assert (c["calls"], c["pdf_reads"], c["review"], c["guard"], c["errors"], c["max_repeat"]) == (4, 1, 1, 1, 0, 3)


def test_count_log_reads_pdf_typed_as_shell_command():
    c = triage.count_log('harness: bash {"command": "read_file ./Val/memo.pdf"}')
    assert c["pdf_reads"] == 1


def test_count_log_errors():
    assert triage.count_log("harness: harness error after its summary: 400")["errors"] == 1


BASE = {"kind": "ok", "log": True, "errors": 0, "guard": 0, "max_repeat": 1, "review": 1, "score": 0.2}


def row(**changes):
    return {**BASE, **changes}


def test_label_rules():
    cases = [
        (row(kind="grader failed", log=False, errors=3), "unmeasured"),
        (row(log=False), "no log"),
        (row(errors=1, max_repeat=574), "loop"),  # the loop caused the error (run 5)
        (row(errors=1), "harness error"),
        (row(guard=1, review=0), "loop"),
        (row(max_repeat=10), "loop"),
        (row(max_repeat=9), "ok"),
        (row(review=0, score=0), "no review"),
        (row(score=0), "zero"),
        (row(score=0.1379), "low"),
        (row(score=0.138), "ok"),
    ]
    for r, want in cases:
        assert triage.label(r) == want, r


def test_triage_reads_run_folder(tmp_path):
    trial = "attempt1/jobs/dev/memo__A"
    (tmp_path / trial / "agent").mkdir(parents=True)
    (tmp_path / trial / "agent" / "ple-proofload.txt").write_text(LOG)
    results = {"tasks": [
        {"id": "memo", "score": 0.0, "kind": "ok", "trial": trial},
        {"id": "gone", "score": 0.0, "kind": "ok", "trial": "attempt1/jobs/dev/gone__B"},
    ]}
    (tmp_path / "results.json").write_text(json.dumps(results))
    rows = {r["id"]: r for r in triage.triage(str(tmp_path))}
    assert rows["memo"]["label"] == "loop" and rows["memo"]["calls"] == 4
    assert rows["gone"]["label"] == "no log"
