# ple-proofload: an engineering agent that checks its work the way software is tested

*Draft. Numbers marked [FINAL] come from the final 29-task run. Target: under 2,000 words.*

## 1. The problem

Engineering firms hand an agent what they hand a new engineer: a folder of PDFs, drawings,
spreadsheets and standards, and a list of deliverables. We ran the official sample harness and our
own on all 29 dev tasks and read every log. The agent rarely failed because it couldn't do the
engineering. It failed the way an unsupervised junior employee fails:

| Failure (our 29-task baseline) | Tasks | What a manager would see |
|---|---|---|
| Hands in placeholder files and reports "done, verified" | 9 of the 10 zero scores | A report reading "This is a dummy design basis." |
| Repeats the same action until stopped | 8 | One task refused the same command 1,152 times |
| Runs for hours on one task | 3 | 13.4 hours and 70.9M tokens for one pass of 29 tasks |
| Can't read the documents it was given | most | PDFs read with `grep`; drawings it can't see |

Mean score was 0.056, the same as the untouched sample. Prompt tweaks alone didn't move it: three
3-task runs of the same code scored 0.21, 0.34 and 0.20 on one task. So every change below is
judged on measured runs, and kept only if the evidence holds.

## 2. The idea: test the work, not the model

Software teams don't trust a developer's "it works"; they run tests. ple-proofload applies the
same rule to engineering deliverables. The harness, not the model, checks what was produced:

- **Deliverable check.** Before the agent may finish, the harness opens every file the agent
  wrote and flags empty files, placeholder text, byte-identical copies, worksheets with at most
  one data row, and CSV rows that don't match their header. Zip deliverables are opened and
  checked member by member. Findings go back to the model as a concrete list. On the baseline's
  real outputs it flagged all 4 hollow submissions we inspected and raised no false alarms on the
  4 that scored.
- **Review turn.** One extra turn before finishing: re-read the requirements, open each
  deliverable from disk, recompute key numbers and units. When a task is near its budget, the
  review comes early (at 80%), so there is still time to act on it.
- **Dimension-checked units.** A `units` tool converts values and refuses mismatched dimensions
  (kN to m fails loudly). Each unit is a vector over (m, kg, s, K, A); a conversion is legal only
  when the vectors match, the linear-algebra view of dimensional analysis.
- **Budgets as a contract.** Each task gets 20 minutes and 3M prompt tokens; near the end the
  agent must hand in a summary. A repeat guard refuses a third identical call, and the run ends
  after 10 refusals.
- **Reading what it's given.** `read_file` returns a PDF's text, and a bash command that is only
  `read_file <path>` runs the real tool, because Gemma kept typing tools as shell commands.

## 3. Architecture

[FIGURE 1: architecture diagram. Task container (documents, deliverables) <- tools <- agent loop
(model via proxy) -> budget/loop guards -> deliverable check -> review turn -> summary. Beside it:
the job runner (coordinator + SQLite queue + workers) and the evaluation loop (runs.db,
triage).]

The harness starts from Google's `custom-openai` sample (Apache 2.0), kept unchanged in its first
commit so every change of ours is visible in history. Our additions are small and each one is
tested: 77 unit tests, run in CI on every push.

## 4. Evidence

| Version | Tasks | Mean | Input tokens | Time | Est. cost |
|---|---|---|---|---|---|
| Sample (custom-openai) | 3 | 0.054 | – | – | – |
| Baseline (PDF reading, review, repeat guard) | 29 | 0.056 | 70.9M | 13.4 h | ~$10.8 |
| + budgets and loop stop, same 8 tasks | 8 | 0.080 (0.086 before) | 13.2M (−72%) | 2.5 h (−73%) | ~$1.95 |
| + deliverable check, early review, units [FINAL] | 29 | [FINAL] | [FINAL] | [FINAL] | [FINAL] |

[FIGURE 2: score vs cost, one point per version and model.]

What the budget did, task by task: emergency-spillway-check went from 0 (looping for 118 minutes)
to 0.216 in 20 minutes, because stopping on time made the agent hand in its work. One task lost:
solar-witness-test-package scored 0.284 only after 4.4 hours and scores 0 at 20 minutes. That is
the trade we chose: Stage 2 ranks score against cost, and a 4-hour task is not a good point on
that frontier.

[FIGURE 3: failure breakdown, baseline vs final, by triage label.]

## 5. Model choice

We tested the models our account can reach on the same 8 tasks with the same code: Gemma 4 26B
and gpt-oss 120B. Gemini returns "requires an eligible paid billing account" on the trial account.
[FINAL: comparison table and the pick.]

gpt-oss first scored nothing at all. Driving the harness's own request code against the model
showed why: on this endpoint gpt-oss sometimes writes a tool call as raw text
(`<|channel|>commentary<|message|>{"path": "task.md"}`), often without naming the tool, and the
harness took it for a final answer. The harness now recognises such text and runs it, inferring
the tool from its arguments when the name is missing. It's a fix for the model's serving quirk,
not for any task.

## 6. Engineering the evaluation itself

- **Triage.** A script labels every task from its log (loop, zero, low, ok, not graded), so 29
  logs are read in seconds and every fix targets a counted failure. A fix needs evidence from at
  least 2 tasks.
- **Job runner.** A coordinator with a SQLite queue hands tasks to workers. A worker holds a lease
  and must send heartbeats; a silent worker's job goes back in the queue, and a result is
  accepted once, only from the worker holding the lease. State survives a coordinator restart.
  Tested with fake workers at no cost; not yet used for a full real evaluation, which we ran
  one task at a time.
- **runs.db.** Every run's per-task scores, tokens and times go into SQLite, so comparisons are
  queries, not spreadsheets.

## 7. What didn't work, and limits

- A prompt line alone ("read PDFs with read_file") did nothing: the model typed the tool into the
  shell. Fixed in the harness instead.
- The repeat guard alone refused repeats but didn't end loops; ending the run after 10 refusals
  did.
- Drawings: two routing tasks give their geometry only as PNG sheets. A text-only model can't
  read them, so a route planner can't help there. With a vision model, an A* router over the
  plenum grid is the next step.
- Our local judge is a stand-in for the official one and fails on two tasks; those are reported
  as unmeasured, not as zero.

## 8. Reproducing

`kit check` passes on the entry. `eval/run.py` produced the `artifacts/` in the repo. Every
number above comes from `runs.db` in the commit named next to it, and `docs/experiments.md`
logs each run, including the ones that failed.
