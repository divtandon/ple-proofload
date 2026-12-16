# ple-proofload

Agent harness for Google's Physical-Engineering's Last Exam hackathon on Kaggle.

The idea: an engineering agent that checks its work the way software is tested. See
[docs/design.md](docs/design.md).

**Status:** measuring official samples on Gemma 4 26B. No harness of our own yet.

## Layout

| Path | What |
|---|---|
| `docs/design.md` | Design and the reasons behind it |
| `docs/plan.md` | Day-by-day schedule |
| `docs/experiments.md` | Every run: score, tokens, notes |
| `docs/setup-notes.md` | Problems running the kit locally, and fixes |
| `scripts/runs_db.py` | Stores eval results in SQLite and prints a score and cost report |
| `tests/` | Tests, run in CI on every push |

## Comparing runs

```
python scripts/runs_db.py add ~/ple/runs/<run>   # once per run
python scripts/runs_db.py report
```
