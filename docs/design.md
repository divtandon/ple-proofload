# Design

Status: approved, 2026-12-14.

## Intent
An agent harness for Physical-Engineering's Last Exam that scores well for its cost, plus a small
distributed job runner for the 29-task development runs. Also a learning project: the author must be
able to explain every part.

## Goals
- A valid submission by 2027-01-04: harness, dev artifacts, writeup.
- On the Stage 2 score-vs-cost frontier (at least 0.138 mean score).
- Every added feature measured: score and cost, before and after.

## Non-goals and anti-goals
- No multi-agent system: more model calls cost more.
- No code that detects or special-cases a task.
- No paid spending. No runner work that delays the submission.

## Constraints
2 CPUs, 4 GB and 6 hours per task; no network except the model. Model key covers only the declared
model. Development on a 24-core laptop with 24 GB for WSL and a $300 trial credit.

## Approaches
| Option | Trade-off |
|---|---|
| A. Algorithm tools and reliability | Lowest risk, helps score; no distributed systems |
| **B. A plus a distributed job runner (chosen)** | Adds distributed systems; 3-4 more days, some credit |
| C. Distributed multi-agent harness | Higher cost per task, hurts ranking |

## Harness
- Starts from the official `custom-openai` sample (decided 2026-12-15, docs/experiments.md runs 0-2).
  Model: Gemini 4 Neon (Gemma 4 26B until 2026-12-18; see Model choice).
- Loop: read the task, call tools, check the deliverables exist and parse, finish.
- Reliability: retry 429, 5xx and dropped streams with backoff; never retry an unchanged 400; stop
  before the time limit with deliverables written.
- Tools, added only if the baseline failures call for them: document reading, unit conversion,
  A* routing, clash detection, self-check.

## Model choice

- **Gemini 4 Neon is the submitted model (2026-12-18).** On the 29 dev tasks it scores 0.521
  against 0.055 for Gemma 4 26B with the same harness (docs/experiments.md, run 9).
- Gemini needs a paid billing account: on the trial every Gemini model returned 403. After the
  account was upgraded only gemini-4-neon answered; argon, hydrogen and 3.1-pro still returned 403.
  The trial credit still pays first.
- **What does answer on the trial:** Gemma 4 26B, gpt-oss 120B and GLM-5.2. Llama 4 Maverick
  returned 404. Trial credit covers them: $9.53 used through Dec 17, $0 paid.
- **Gemma 4 26B was the development model:** cheap and fast, used for every run up to run 8.
- **Being tested:** gpt-oss 120B on the same 8 tasks with the same harness code (76890c3) as the
  Gemma run v5-budget. The entry uses whichever wins on score and cost; results go in
  experiments.md.

## Verification ideas (each kept only if it improves score or cost)
| Idea | Source | Targets |
|---|---|---|
| Write a code table as a decision table; test the edges of each band | decision tables, boundary values | Wrong code clause |
| Dimension vectors: a formula is valid only if both sides match | nullspace | Unit errors |
| Coordinate transforms between drawing grids | linear transformations | Misread callouts |
| Belief that a deliverable is correct, updated by each check | exact inference | Stopping early or late |
| Check, fix or submit by expected value per cost | MDPs, final (expectimax) | Score vs cost |
| A* routing, 3D clash detection | graph search, linear algebra | Routing tasks |
| SQLite store of runs and failures | relational databases | Failure analysis |
| CI on every push | continuous integration | Reproducibility |

## Job runner (not part of the submitted agent's logic)
- Coordinator: SQLite queue of task IDs, pinned to one harness commit and model.
- Workers pull a job over HTTP, run `eval/run.py --tasks <id>`, send heartbeats, return the run folder.
- A missed heartbeat puts the job back; a result is accepted once, from the worker holding the lease.
- State survives a coordinator restart. Failure tests use fake workers and cost nothing.
- Second worker is a cloud VM reached over an SSH tunnel; no ports opened on the laptop.
- Unchecked: the trial's VM quota. If too small, the runner runs on local workers only.

## Who writes what
The author writes unit conversion, A* routing and the job reassignment logic, with review.

## Decided later
Exact tools, judge and second model (from what the trial and free tiers allow).
