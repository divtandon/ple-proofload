"""Store eval/run.py results in SQLite so runs can be compared with SQL.

Usage:
  python scripts/runs_db.py add RUN_DIR [RUN_DIR ...]
  python scripts/runs_db.py report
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


# USD per 1M tokens: (input, cached input, output).
# shortcut: third-party prices, not Google's page; replace with billing-report figures once available.
PRICES = {"google-cloud/gemma-4-26b": (0.15, 0.015, 0.60)}

REPORT = """
SELECT r.submission, r.model, r.date, COUNT(*), AVG(t.score),
       SUM(t.input_tokens), SUM(t.cached_tokens), SUM(t.output_tokens), SUM(t.seconds)
FROM runs r JOIN tasks t USING (run_dir)
GROUP BY r.run_dir ORDER BY r.date
"""


def cost(model, inp, cached, out):
    """Estimated USD; cached tokens are part of input and billed at the cached rate."""
    p = PRICES.get(model)
    if p is None or inp is None:
        return None
    cached = cached or 0
    return ((inp - cached) * p[0] + cached * p[1] + (out or 0) * p[2]) / 1e6


def report(con):
    rows = []
    for sub, model, date, n, score, inp, cached, out, secs in con.execute(REPORT):
        c = cost(model, inp, cached, out)
        rows.append((sub, model.split("/")[-1], date[:10], n, f"{score:.3f}",
                     f"{(inp or 0)/1e6:.2f}M", f"{(out or 0)/1e3:.1f}k",
                     "?" if c is None else f"${c:.2f}", f"{(secs or 0)/60:.0f}m"))
    head = ("harness", "model", "date", "tasks", "score", "in", "out", "cost", "time")
    widths = [max(len(str(x)) for x in col) for col in zip(head, *rows)]
    for row in (head, *rows):
        print("  ".join(str(x).ljust(w) for x, w in zip(row, widths)))


def main(argv):
    if len(argv) >= 2 and argv[0] == "add":
        con = connect()
        for d in argv[1:]:
            add(con, d)
            print(f"added {d}")
        return 0
    if argv == ["report"]:
        report(connect())
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
