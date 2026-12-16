# ple-proofload

Agent harness for Google's Physical-Engineering's Last Exam hackathon on Kaggle.

The idea: an engineering agent that checks its work the way software is tested. See
[docs/design.md](docs/design.md).

**Status:** harness started from the official `custom-openai` sample, on Gemma 4 26B. Our changes come next.

## Layout

| Path | What |
|---|---|
| `submission.yaml` | Entry settings: name, model, how to install and start the harness |
| `serve.py`, `taskbridge.py` | The harness: a WebSocket server that drives the model through each task |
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

## Credits and licenses

`serve.py`, `taskbridge.py`, `requirements.txt` and `submission.yaml` started as Google's
`custom-openai` sample from [google-research/ple](https://github.com/google-research/ple)
(Apache License 2.0); their copyright headers are kept, and our changes are in this repo's
history. Everything else is ours, under the MIT license in `LICENSE`.
