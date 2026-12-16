"""Store eval/run.py results in SQLite so runs can be compared with SQL.

Usage:
  python scripts/runs_db.py add RUN_DIR [RUN_DIR ...]
"""
import json
import sqlite3
import sys
from pathlib import Path

DB = Path("runs.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
  run_dir TEXT PRIMARY KEY, submission TEXT, model TEXT, judge TEXT,
  date TEXT, score REAL, complete INTEGER);
CREATE TABLE IF NOT EXISTS tasks (
  run_dir TEXT REFERENCES runs(run_dir) ON DELETE CASCADE, task TEXT,
  score REAL, kind TEXT, seconds INTEGER,
  input_tokens INTEGER, cached_tokens INTEGER, output_tokens INTEGER,
  PRIMARY KEY (run_dir, task));
"""


def connect(db=DB):
    con = sqlite3.connect(db)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    return con


def add(con, run_dir):
    """Import one run folder; re-importing the same folder replaces it."""
    run_dir = Path(run_dir).resolve()
    r = json.loads((run_dir / "results.json").read_text())
    with con:  # one transaction: a run is stored whole or not at all
        con.execute("DELETE FROM runs WHERE run_dir = ?", (str(run_dir),))
        con.execute("INSERT INTO runs VALUES (?,?,?,?,?,?,?)",
                    (str(run_dir), r["submission"], r["model"], r.get("judge_model"),
                     r["date"], r["score"], int(r["complete"])))
        for t in r["tasks"]:
            tok = t.get("tokens") or {}
            con.execute("INSERT INTO tasks VALUES (?,?,?,?,?,?,?,?)",
                        (str(run_dir), t["id"], t["score"], t["kind"], t.get("seconds"),
                         tok.get("input"), tok.get("cache"), tok.get("output")))


def main(argv):
    if len(argv) >= 2 and argv[0] == "add":
        con = connect()
        for d in argv[1:]:
            add(con, d)
            print(f"added {d}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
