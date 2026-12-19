# ple-proofload

[![ci](https://github.com/divtandon/ple-proofload/actions/workflows/ci.yml/badge.svg)](https://github.com/divtandon/ple-proofload/actions/workflows/ci.yml)

An engineering agent that checks its work the way software is tested. Entry for Google's
*Agent Harness on Physical-Engineering's Last Exam (PLE)* competition on Kaggle.

The agent gets a folder of project documents (drawings, calculations, specifications) and must
produce the deliverables an engineer would. Before it may finish, the harness opens the files it
wrote, reports defects back to it, and asks for one review pass.

## Results

All 29 development tasks, same harness code, local judge `gemma-4-26b-judge`. The official judge
is a different model, so treat these scores as approximate.

| Model | Mean score | Input tokens (cached) | Output tokens |
|---|---|---|---|
| Gemini 4 Neon (submitted) | **0.521** | 80.0M (46.9M) | 2.54M |
| Gemma 4 26B | 0.055 (28 graded) | 42.4M (4.2M) | 0.64M |

This table compares models, not harnesses. Every run, including the ones that failed, is in
[docs/experiments.md](docs/experiments.md).

## How it works

1. **Agent loop** (`serve.py`): reads the task, calls tools, keeps its context within limits.
2. **Budgets and loop guards:** 20 minutes and 3M input tokens per task; repeated identical calls
   are refused, then end the run.
3. **Deliverable check** (`deliverable_check.py`): flags empty files, placeholder text, duplicate
   files, near-empty worksheets and malformed CSV rows, including inside zip files.
4. **Review turn:** the findings go back to the model, which fixes the files before finishing.
5. **Unit conversion** (`units.py`): refuses conversions between mismatched dimensions.

[docs/design.md](docs/design.md) gives the reasoning behind each part. `artifacts/` holds the files
Gemini 4 Neon produced in the 29-task run.

The `budget-fixes` branch has five later fixes that no evaluation run has measured, so they are not
part of this entry.

## Layout

| Path | Purpose |
|---|---|
| `submission.yaml` | Entry settings: model, install and start commands |
| `serve.py`, `taskbridge.py` | The harness: a WebSocket server that drives the model through a task |
| `deliverable_check.py`, `units.py` | Verification tools used by the harness |
| `runner/` | Fault-tolerant job queue for evaluation runs (development tool) |
| `scripts/` | Run database, log triage and trajectory summaries |
| `tests/` | Unit tests, run in CI on every push |
| `docs/` | Design, experiment log, setup notes and writeup |

## Development

```
pip install pytest -r requirements.txt
python -m pytest -q tests

python scripts/runs_db.py add <run-folder>   # store an evaluation run
python scripts/runs_db.py report             # compare runs
python scripts/triage.py <run-folder>        # label each task's outcome
```

Running the evaluation needs the official kit from
[google-research/ple](https://github.com/google-research/ple); see
[docs/setup-notes.md](docs/setup-notes.md) for Windows and WSL.

## License

MIT (see `LICENSE`). `serve.py`, `taskbridge.py`, `requirements.txt` and `submission.yaml` derive
from Google's `custom-openai` sample and keep their Apache 2.0 headers.
