# Design

## Goal

An agent harness that produces engineering deliverables a reviewer can accept, at a reasonable
cost per task. Language models often report work as finished and verified when it is not, so the
harness checks the files itself instead of trusting the report.

## Constraints

- Each task runs with 2 CPUs, 4 GB of memory and a 6-hour limit.
- No network access except to the declared model.
- No code that detects or special-cases a task.
- A feature is added only when at least 2 tasks show the failure it addresses.

## Approaches considered

| Option | Trade-off |
|---|---|
| **Single agent with verification tools (chosen)** | One model conversation per task; checks are cheap, deterministic code |
| Multi-agent system | More model calls and a higher cost per task |
| Prompt changes only | Cheapest, but prompt lines alone did not change behavior (experiments, run 4) |

## Harness

- **Base:** the official `custom-openai` sample, chosen for its tool-server support, history
  compaction and retries.
- **Reading:** `read_file` returns the text of PDFs. `view_image` shows the model an image or a PDF
  page and can zoom into a region. Older images are dropped to save context, and a model without
  vision continues on text alone.
- **Budgets:** 45 minutes and 3M full-price input tokens per task; a cached token counts as a
  tenth. The agent sees this time limit, not the kit's. At 40% it is asked to save a first version
  if nothing is saved; at 80% the review turn runs early, so there is time to act on it.
- **Loop guard:** a third identical call in a row is refused; after 10 turns with refusals the run
  ends with a summary.
- **Deliverable check and review turn:** see the README.
- **Provider quirks:** tool calls returned as plain text are recovered, and empty replies are
  retried.

## Concepts behind the verification

| Concept | Application | Status |
|---|---|---|
| Dimensional analysis: units as vectors, a conversion is valid only when the vectors match | `units.py` refuses mismatched units | Built |
| Software testing: check the output, not the claim | `deliverable_check.py` and the review turn | Built |
| Leases and heartbeats from distributed systems | `runner/` reassigns a job when its worker goes silent | Built, tested with simulated workers |
| Relational storage of results | `scripts/runs_db.py` stores scores, tokens and times | Built |
| Continuous integration | Tests run on every push | Built |
| Computer vision: look at a sheet, then zoom into a region | `view.py` renders images and PDF pages for the model | Built, not yet measured |
| Checkpointing: save progress before a failure | A first version is requested at 40% of the budget | Built, not yet measured |

**Left out on purpose.** Route finding, clash detection, drawing-grid transforms and code-table
lookups are not harness tools. The model can write that code in the task container, and a built-in
solver would serve only a few tasks, which the constraints above rule out. What the routing tasks
lacked was a way to see their drawings.

## Model choice

- **Gemini 4 Neon is the submitted model.** With the same harness it scored 0.521 on the 29
  development tasks against 0.055 for Gemma 4 26B (experiments, run 9).
- **Gemma 4 26B** was used for development because it is cheap.
- **gpt-oss 120B** was tested on 8 tasks. Most runs ended early because replies arrived empty.
- Gemini requires a paid Google Cloud billing account. The other Gemini 4 models became
  available after run 9 and have not been evaluated.

## Evaluation job runner

Development tooling, not part of the submitted agent.

- The coordinator keeps a SQLite queue of task IDs and serves it over HTTP.
- A worker leases a job, runs it, sends heartbeats and reports the result.
- A missed heartbeat returns the job to the queue. A result is accepted once, and only from the
  worker holding the lease.
- The queue survives a coordinator restart.
- It has not been used for a full evaluation; those ran through the kit's own parallel option.
