# Experiments

Each row is one run. Judge for local runs: Gemma 4 26B (the official judge is Claude Opus 5.5), so judged scores are approximate.

| # | Date | Harness | Model | Tasks | Mean score | Input tokens | Output tokens | Notes |
|---|---|---|---|---|---|---|---|---|
| 0 | 2026-12-15 | official `minimal` sample, unchanged | gemma-4-26b | 2 | 0.039 (0.078, 0.000) | 2.92M | 18.7k | Both wrote deliverables; one task used 2.7M input tokens in 10 min |
| 1 | 2026-12-15 | official `custom-openai` sample, unchanged | gemma-4-26b | 3 | 0.054 (–, 0.135, 0.026) | 2.26M | 56.3k | Landscape task not graded (local judge failed); third task is the office task `solar-supplemental-review` |
| 2 | 2026-12-15 | official `plan-verify` sample, unchanged | gemma-4-26b | 2 | 0.099 (0.078, 0.120) | 2.32M | 48.3k | Only sample that scored on both tasks |
| 3 | 2026-12-16 | ple-proofload v1: custom-openai + PDF text in `read_file` + one review turn | gemma-4-26b | 3 | 0.114 (–, 0.212, 0.130) | 4.20M | 43.1k | Same tasks as run 1; landscape again not graded by the local judge |
| 4 | 2026-12-16 | v1 + prompt line: read PDFs with `read_file` | gemma-4-26b | 3 | 0.127 (–, 0.341, 0.039) | 3.71M | 72.2k | Review turn fired on all 3 tasks; PDF tool still unused |
| 5 | 2026-12-16 | v3: + `read_file <path>` typed in bash runs the real tool | gemma-4-26b | 3 | 0.009 (–, 0.000, 0.026) | 3.35M | 55.8k | Memo task looped (same grep 574 times) and scored 0 |
| 6 | 2026-12-16 | v4: + repeat guard (3rd identical call in a row not run) | gemma-4-26b | 3 | 0.089 (–, 0.202, 0.065) | 5.40M | 32.4k | Clean run: no loops, review turn on all 3, PDFs read on 2 tasks |
| 7 | 2026-12-17 | v4 (462c6e6), full dev set | gemma-4-26b | 29 | 0.060 (27 graded after regrading; 0.056 with ungraded tasks as 0) | 70.86M | 1.36M | Baseline. About $10.76 at the assumed price; 13.4 h wall time |
| 8 | 2026-12-17 | v5 (a205475): + 20 min / 3M-token budget, loop stop | gemma-4-26b | 8 | 0.080 | 13.17M | 155.6k | Same 8 tasks as run 7: score 0.086 -> 0.080 (noise), tokens -72%, time 550 -> 148 min |

## Observations

- Run 0, 0-score task: 7 of 61 commands failed. The model typed its `read_file` tool as a shell
  command and used `grep` on PDF files. PDFs were referenced 29 times. Reading PDFs reliably is a
  first candidate fix.
- Run 0: input tokens grow with every turn because the full history is re-sent; 2.7M input for
  15k output on one task. The `custom-openai` sample compacts history at 90k tokens.

- Runs 0-2, same two tasks (landscape-sheet-revision, fire-test-validation-memo):
  minimal 0.078 / 0.000, custom-openai not graded / 0.135, plan-verify 0.078 / 0.120.
  The memo task goes from 0 to about 0.13 with either richer sample. Cost per run was
  about $0.35-0.38 at the assumed Gemma price.
- Run 1: custom-openai spent 944k input tokens on the office task but scored only 0.026, so
  using the office tools well is a large open gap.
- Run 1: on the landscape task custom-openai finished in 139 s (44 shell calls, 3 failed), but
  the local Gemma judge returned no criteria three times and again on `--regrade`. The score is
  unknown, not zero.
- Decision: base on `custom-openai` (MCP support, history compaction, retries,
  finish margin) and borrow plan-verify's check-before-finish step as the first self-check.
- Run 3 vs run 1 (same 3 tasks, one run each, so noisy): memo 0.135 -> 0.212, office task
  0.026 -> 0.130. Input tokens nearly doubled (2.26M -> 4.20M; about $0.59 at the assumed price).
- Run 3: the PDF change never fired. The agent called `read_file` only 5 times, never on a PDF;
  it reads files through bash. The gain is the review turn or run-to-run noise. The review turn
  was not logged, so v1.1 logs it. To make PDF reading count, the prompt must point the agent at
  `read_file` for PDFs.
- Run 4: the review turn fired on all 3 tasks. The PDF prompt did not work: Gemma typed
  `read_file <path>` as a bash command (failed), then ran `cat` on the PDF. Fix in v3: the harness
  runs a bash command of exactly `read_file <path>` as the real tool.
- Runs 3 vs 4 show the noise: memo 0.212 -> 0.341, office task 0.130 -> 0.039, with no change
  that touched either. Single runs cannot separate changes smaller than about 0.1 per task.
- Run 5: the alias works: the memo task read 2 PDFs through the real `read_file`. But the memo
  task looped: the identical command `grep -r "131" . ...` ran 574 times in a row (614 tool calls
  in total, against about 50 before). History was compacted once ("replaced 64 messages with
  notes"), then the run ended with a 400 error from the model server after its summary, and no
  review turn. Next fix: a repeat guard. When the same tool call comes 3 times in a row, the harness
  returns a note asking for a different approach instead of running it again (added in 17608e6).
- Run 5 cost about $0.45, no more than other runs: compaction kept the prompt short while it
  looped. The cost of the loop was the task: memo fell from 0.21-0.34 to 0. Estimated spend
  for all runs so far: about $2.70 at the assumed Gemma price.
- Run 6: a clean run. Tool calls 30-79 per task, review turn on all 3, PDFs read through
  `read_file` on 2 tasks (6 reads), no harness errors. The repeat guard never triggered, so this
  run does not test it; the unit test does. Memo 0.202 is within the 0.21-0.34 seen in runs 3-4.
  Input tokens were the highest yet (5.40M, about $0.73), mostly the office task.
- Across runs 3-6 the harness is stable but noisy. Next: use the
  full 29-task baseline rather than these 3 tasks to judge changes.

## Baseline failures (run 7, 29 tasks)

Triage labels: zero 10, loop 8, low 5, ok 4, no log 1, unmeasured 1.

| Cause | Tasks | What happened |
|---|---|---|
| Finished, scored 0 | data-hall-mep-routing, data-hall-mep-routing-offset, data-center-site-model, mv-conveyance-study, data-hall-device-takeoff, heat-rejection-life-cycle-cost, cooling-water-flush-plan, wind-diaphragm-shear, seismic-diaphragm-shear, roof-deck-design | Agent said "done" but the grader found nothing it could credit. device-takeoff: the harness could not show Gemma the PNG drawings. The others need a deliverable check. |
| Repeat loop | division-26-specifications (guard fired 1152 times), solar-witness-test-package (1081), eor-review-corrections (336), foundation-strategy (52), emergency-spillway-check, backfeed-energization-reply | The guard refuses the repeat but the model asks again; it does not break the loop. |
| No time limit | emergency-spillway-check (118 min, stopped), backfeed-energization-reply (45 min, stopped), solar-witness-test-package (4.4 h, stopped) | The kit allows 6 h per task; our harness has no budget of its own. Stopped by hand. |
| Not graded | pre-application-capacity-response (image build failed), landscape-sheet-revision, permission-to-operate-memo (local grader failed) | Not our harness. |

- Mean 0.056 equals the untouched sample's 0.054 on 3 tasks: no gain shown yet on the full set.
- Cost was about 10x the 3-task estimate: a few long, looping tasks used most of the tokens.
- Next, in order: (1) a time and token budget per task, (2) end the run when the guard fires
  repeatedly, (3) check the deliverable exists before finishing. Each is gated on this run's
  evidence (at least 2 tasks).

## Why "finished" tasks score 0 (run 7)

Inspected only our own output files and each task's instructions (no grader files).
9 of the 10 zero-score tasks wrote their deliverable, but the content is hollow:

| Task | What we delivered |
|---|---|
| wind-diaphragm-shear | All 5 files present, but each of 9 worksheets has one data row, `calculations.pdf` is 1.4 KB, and `design_basis.md` says "This is a dummy design basis." |
| mv-conveyance-study | Workbook partly filled; the report says only "Initial version." |
| heat-rejection-life-cycle-cost | Three DXF drawings are 0 bytes; three calculation workbooks are byte-identical copies. |
| cooling-water-flush-plan | Real content, but `acceptance_matrix.csv` rows have 8 values under a 10-column header. |
| roof-deck-design | No deliverable. |

- The task tells the agent to write an early complete version and improve it. Gemma writes the
  placeholder, then never replaces it, and the review turn does not catch it: the model says it
  checked without opening the files.
- Next fix: a deliverable check run by the harness, not the model, before the review turn. It
  lists files written during the task and flags empty files, placeholder text, identical copies,
  near-empty tables and CSV rows that don't match their header. The findings go into the review
  prompt. It's generic (no task names) and passes the 2-task gate (4 tasks).

## Budget test (run 8 vs the same 8 tasks in run 7)

| | Run 7 (no budget) | Run 8 (budget) |
|---|---|---|
| Mean score | 0.086 | 0.080 |
| Input tokens | 47.0M | 13.2M (-72%) |
| Time | 550 min | 148 min (-73%) |
| Estimated cost | ~$7 | ~$1.95 |

- The score held within noise while cost fell by almost three quarters: a better point on the
  score-vs-cost frontier.
- emergency-spillway-check went 0 -> 0.216: stopping on time made the agent hand in its summary
  and files instead of looping until killed.
- solar-witness-test-package went 0.284 -> 0: in run 7 it scored only after 4.4 hours. The
  budget costs this task; at 20 minutes it does not finish.
- 4 tasks ended at the budget with no review turn ("no review"): the budget path skips it.
  The review is where the deliverable check (889333e) runs, so a budget stop should leave time
  for it. Next fix.

## gpt-oss 120B: tool calls written as text

- First gpt-oss run (a205475): every task ended after 0-4 requests with nothing delivered.
- Not the reasoning effort: the harness already sends `high` to gpt-oss (Vertex accepts
  none/low/medium/high and rejects `max`, which only Gemma-style defaults use).
- Cause, found by driving the harness's own request code against the proxy: gpt-oss on Vertex
  sometimes returns a tool call as raw harmony text in the reply, e.g.
  `<|channel|>commentary<|message|>{"path": "task.md"}`, often without naming the tool. The
  harness took it for a final answer and stopped.
- Fix (e4cbffa): recognize such text and run it as the tool call; without a name, use the only
  tool whose parameters fit the arguments. Generic, tested, and logged when it fires. After the
  fix gpt-oss passes the kit check's smoke and MCP stages.

## Run 9: all 29 dev tasks, Gemini 4 Neon vs Gemma 4 26B (2026-12-17/18)

Same harness for both (commit 52a57aa): time and token budget, review turn with deliverable
findings, units tool, repeat-stop counted per turn, empty replies retried up to 8 times.
Four tasks at a time (`--trials 4`). Judge: gemma-4-26b-judge.

| Task | Gemini 4 Neon | Gemma 4 26B |
|---|---|---|
| backfeed-energization-reply | 0.951 | 0.131 |
| cooling-water-flush-plan | 0.000 | 0.000 |
| data-center-site-model | 1.000 | 0.000 |
| data-hall-device-takeoff | 0.000 | 0.000 |
| data-hall-mep-routing | 0.000 | 0.000 |
| data-hall-mep-routing-offset | 0.000 | 0.000 |
| division-26-specifications | 0.000 | 0.000 |
| emergency-spillway-check | 0.730 | 0.162 |
| engineers-estimate-check | 0.565 | 0.000 |
| eor-review-corrections | 0.200 | 0.000 |
| fill-compaction-acceptance | 1.000 | 0.000 |
| fire-solve-convergence | 1.000 | 0.101 |
| fire-test-validation-memo | 0.962 | 0.188 |
| footing-settlement-verification | 1.000 | 0.194 |
| foundation-strategy | 0.000 | 0.000 |
| frame-extension-method | 0.387 | 0.200 |
| heat-rejection-life-cycle-cost | 0.000 | 0.000 |
| landscape-sheet-revision | 1.000 | not graded |
| les-mesh-resolution | 1.000 | 0.110 |
| lv-cable-sizing | 0.000 | 0.000 |
| mv-conveyance-study | 0.136 | 0.000 |
| permission-to-operate-memo | 0.841 | 0.341 |
| pre-application-capacity-response | 1.000 | 0.000 |
| roof-deck-design | 0.143 | 0.000 |
| seismic-diaphragm-shear | 0.235 | 0.000 |
| shoring-design-verification | 1.000 | 0.066 |
| solar-supplemental-review | 1.000 | 0.052 |
| solar-witness-test-package | 0.955 | 0.000 |
| wind-diaphragm-shear | 0.000 | 0.000 |
| **Mean** | **0.521** | **0.055** (28 graded) |

| Tokens (M) | Input | of which cached | Output |
|---|---|---|---|
| Gemini 4 Neon | 80.0 | 46.9 | 2.54 |
| Gemma 4 26B | 42.4 | 4.2 | 0.64 |

- Gemini scores 1.0 on 9 tasks; 9 tasks score 0 for both models. All 9 of Gemini's zeros were
  stopped by the time or token budget, and at least 8 of them had written no deliverable. The 4
  tasks that finished before a limit all scored 1.0.
- The deliverable check reported "0 findings" on those 8 tasks because it only inspects files that
  exist. A missing deliverable should be its first finding.
- Estimated Gemini cost about $145 at $3 / $0.15 cached / $15 per 1M tokens.
- The gain is the model's: both columns use the same harness. There is no run of Gemini on the
  unmodified sample harness, so our changes' effect on Gemini is not measured.
- Harness activity on Gemini: the budget was reached or triggered an early review on 25 of 29
  tasks, the deliverable check reported problems on 2, the loop guard never fired, and the units
  tool was used on 4. On Gemma the check reported problems on 12 tasks and the guard fired on 10.
  A larger budget may raise Gemini's score; this is untested.
- gpt-oss 120B (8 tasks, retry fix applied) scored 0 on 7 tasks and 0.131 on one. Replies often
  arrived with neither text nor a tool call: 4 of 5 direct requests with one task's prompt. The
  two logs inspected both ended after 2 tool calls.
- Fixes found in run 8 and applied here: the repeat stop counted every copy of a call in one
  reply, so one turn with 172 copies ended a task that had scored 0.19 (7881137); gpt-oss empty
  replies ended a run after 3 tries (52a57aa).

## After run 9: fixes (not measured)

These are on the `budget-fixes` branch. The submitted entry is the version run 9 measured.

| Problem seen in run 9 | Change |
|---|---|
| The agent was told it had 6 hours while the harness stopped it at 20 minutes | Show the harness's own limit |
| Five of the nine zeros ran out of time, not tokens | Raise the time limit from 20 to 45 minutes |
| Cached tokens counted at full weight | Count them as a tenth |
| Nothing saved when the budget ran out | Ask for a first version at 40% of the budget if no file exists |
| "0 findings" when no deliverable existed | Report the missing deliverable |
| Key drawings exist only as images in three of the nine zero-score tasks, and the harness could not show one to the model | `view_image` tool for images and PDF pages, with zoom |

Checked with one direct request each: Gemini 4 Neon reads a labelled test drawing sent this way; Gemma 4
26B refused it as grayscale, so Gemma runs fall back to text.
