import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import runs_db  # noqa: E402


def make_run(tmp_path, name, scores):
    d = tmp_path / name
    d.mkdir()
    tasks = [{"id": f"t{i}", "score": s, "kind": "ok", "seconds": 60,
              "tokens": {"input": 1_000_000, "cache": 200_000, "output": 10_000}}
             for i, s in enumerate(scores)]
    (d / "results.json").write_text(json.dumps({
        "submission": "h", "model": "google-cloud/gemma-4-26b", "judge_model": "j",
        "date": "2026-12-15T00:00:00Z", "score": sum(scores) / len(scores),
        "complete": True, "tasks": tasks}))
    return d


def test_add_stores_run_and_tasks(tmp_path):
    con = runs_db.connect(tmp_path / "r.db")
    runs_db.add(con, make_run(tmp_path, "a", [0.5, 0.25]))
    assert con.execute("SELECT COUNT(*) FROM runs").fetchone() == (1,)
    assert con.execute("SELECT SUM(score) FROM tasks").fetchone() == (0.75,)


def test_readding_a_run_replaces_it(tmp_path):
    con = runs_db.connect(tmp_path / "r.db")
    d = make_run(tmp_path, "a", [0.5, 0.25])
    runs_db.add(con, d)
    runs_db.add(con, d)
    assert con.execute("SELECT COUNT(*) FROM tasks").fetchone() == (2,)


def test_bad_run_leaves_database_unchanged(tmp_path):
    con = runs_db.connect(tmp_path / "r.db")
    d = make_run(tmp_path, "a", [0.5])
    runs_db.add(con, d)
    r = json.loads((d / "results.json").read_text())
    r["tasks"].append({"id": "t0", "score": 1, "kind": "ok"})  # duplicate task id
    (d / "results.json").write_text(json.dumps(r))
    try:
        runs_db.add(con, d)
    except Exception:
        pass
    assert con.execute("SELECT score FROM tasks").fetchall() == [(0.5,)]


def test_cost_bills_cached_tokens_at_cached_rate():
    # 0.8M uncached * 0.15 + 0.2M cached * 0.015 + 0.01M out * 0.60
    assert abs(runs_db.cost("google-cloud/gemma-4-26b", 1_000_000, 200_000, 10_000) - 0.129) < 1e-9


def test_cost_unknown_model_is_none():
    assert runs_db.cost("google-cloud/other", 1, 0, 1) is None
