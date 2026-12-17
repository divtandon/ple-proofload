"""Label each task of an eval run by failure cause, from results.json and the harness log.

Usage: python scripts/triage.py RUN_DIR
"""
import collections
import json
import re
import sys
from pathlib import Path

CALL = re.compile(r"^harness: \w+ \{")
PDF_READ = re.compile(r"read_file[^\n]*\.pdf", re.I)
STAGE2_MIN = 0.138  # Stage 2 needs at least this mean score

# Decision table: the first rule that matches gives the label.
RULES = [
    (lambda r: r["kind"] == "grader failed", "unmeasured"),
    (lambda r: not r["log"], "no log"),
    (lambda r: r["guard"] > 0 or r["max_repeat"] >= 10, "loop"),  # before errors: a loop can cause one
    (lambda r: r["errors"] > 0, "harness error"),
    (lambda r: r["review"] == 0, "no review"),
    (lambda r: r["score"] == 0, "zero"),
    (lambda r: r["score"] < STAGE2_MIN, "low"),
    (lambda r: True, "ok"),
]


def count_log(text):
    lines = text.splitlines()
    calls = [line for line in lines if CALL.match(line)]
    longest = run = 0
    for i, line in enumerate(calls):
        run = run + 1 if i and line == calls[i - 1] else 1
        longest = max(longest, run)
    return {
        "calls": len(calls),
        "pdf_reads": sum(bool(PDF_READ.search(c)) for c in calls),
        "review": sum(line.startswith("harness: review turn") for line in lines),
        "guard": sum(line.startswith("harness: repeat guard") for line in lines),
        "errors": sum(line.startswith("harness: harness error") for line in lines),
        "max_repeat": longest,
    }


def label(row):
    return next(name for rule, name in RULES if rule(row))


def triage(run_dir):
    run = Path(run_dir)
    rows = []
    for t in json.loads((run / "results.json").read_text())["tasks"]:
        log = run / t["trial"] / "agent" / "ple-proofload.txt"
        counts = count_log(log.read_text(errors="replace")) if log.is_file() else count_log("")
        r = {"id": t["id"], "score": t["score"] or 0.0, "kind": t["kind"], "log": log.is_file(), **counts}
        r["label"] = label(r)
        rows.append(r)
    return rows


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    rows = triage(argv[0])
    cols = ["id", "label", "score", "calls", "pdf_reads", "review", "guard", "errors", "max_repeat"]
    print("  ".join(f"{c:<32}" if c == "id" else c for c in cols))
    for r in sorted(rows, key=lambda r: r["score"]):
        print("  ".join(f"{r[c]:<32}" if c == "id" else f"{r[c]:.3f}" if c == "score" else str(r[c]) for c in cols))
    print(dict(collections.Counter(r["label"] for r in rows).most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
