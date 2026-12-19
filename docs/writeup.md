# ple-proofload: test the deliverable, not the claim

**Repository:** https://github.com/divtandon/ple-proofload · **Commit:** the one named in our Kaggle writeup

**Headline.** With one harness, Gemini 4 Neon scores **0.521** on the 29 development tasks and
Gemma 4 26B scores **0.055**. The two fail in opposite ways. Gemma hands in hollow files and calls
them verified. Gemini does the engineering, then runs out of budget before saving it: all 9 of its
zero scores were cut off by our own limits, and all 4 tasks it finished unaided scored 1.0.
We submit the exact harness version that produced these scores.

*Scores come from the local judge `gemma-4-26b-judge`, not the official one, with one run per
configuration. Treat them as approximate.*

## 1. Insight and failure analysis

We started from Google's `custom-openai` sample, ran all 29 tasks, read the logs, and changed the
harness only where at least two tasks showed the same failure.

**Weak model: hollow work reported as finished.** In the 29-task Gemma baseline, 10 tasks finished
and scored zero. Nine had written files, but those we opened were mostly hollow: a design basis reading
"This is a dummy design basis", three 0-byte drawings, three identical workbooks. Asking the model
to check its work did not help, because it reported checking without opening the files.

**Weak model: loops.** One task repeated a refused command 1,152 times. Refusing the repeat did
not end the loop; ending the run did.

**Strong model: correct work never saved.** Gemini's zeros look different:

| Gemini outcome (29 tasks) | Tasks | Mean score |
|---|---|---|
| Finished before any limit | 4 | 1.000 |
| Stopped by our time or token budget | 25 | 0.444 |
| of which scored zero | 9 | 0 |

In at least 8 of the 9 zeros, the final message says the deliverable was never written. On a cable
sizing task the agent had solved the whole optimization in `/tmp` and ran out before packaging it.
On a heat-rejection task it used 3M tokens in under 8 minutes of reading. Easier tasks are also
likelier to finish early, so the table shows an association, not the full effect of the budget.

**Four mistakes of ours.**

- The agent was told the kit's 6-hour limit, not our own 20 minutes, in its instructions and after every
  tool call. It had no reason to save early.
- The budget counts cached tokens at full weight, although they cost a twentieth of the price. More
  than half of Gemini's input was cached, so the limit arrived well before the money was spent.
- The deliverable check looks for defects in files that exist. When no file existed it reported
  "0 findings", which is the wrong message at the worst moment.

- The harness could not show the model an image. Three of the nine zeros give key content only as
  drawings, so Gemini spent its budget decoding pixels with code, though it can read drawings.

We wrote fixes for all four, plus a request for a first saved version at 40% of the budget. They are
on the `budget-fixes` branch and pass their unit tests, but we stopped paid evaluation runs before
measuring them. The entry therefore stays on the version we did measure.

We tuned the budget on Gemma, where it cut tokens by 72% with no measurable loss. It did not
transfer to a model that reads more before it writes.

## 2. How the harness works

![Architecture: the agent loop, the deliverable check and review turn that inspect its files, and a budget timeline with actions at 80 and 100 percent](figures/architecture.png)

*Figure 1. The submitted harness.*

- **Deliverable check.** Plain code opens every file the agent wrote and flags empty files,
  placeholder text, duplicates, near-empty worksheets and malformed CSV rows, including inside zip
  files.
- **Review turn.** Before finishing, or at 80% of the budget, the agent gets those findings and
  must re-read the requirements and fix the files.
- **Units tool.** Each unit is a vector over length, mass, time, temperature and current. A
  conversion is refused unless the vectors match.
- **Guards.** 20 minutes and 3M input tokens per task; a third identical call is refused, and
  repeated refusals end the run.
- **Provider repairs.** Tool calls returned as plain text are recovered and empty replies retried.

Nothing in the harness detects or special-cases a task. It has 79 unit tests.

## 3. Engineering reasoning: one task, start to finish

**The task.** Act as a geotechnical reviewer. Verify one register item: do the Block C spread
footings meet the settlement limits, given the clay beneath them? Issue a memo on the firm's
template. Gemini scored 1.0 and Gemma 0.19.

| A licensed engineer would | What Gemini did |
|---|---|
| Find what is being asked, and by whom | Read the directive email, the register and the memo template |
| Gather the governing documents | Read the soil report, boring logs, lab consolidation data, specification, drawings and design basis |
| Open the calculation and look for what is missing | Found the consolidation sheet blank, with the note "Not computed" |
| Recompute independently | Calculated 5.12 in of consolidation with the two-part formula and 5.42 in with the simpler one |
| Compare with the limit | About 6.0 in total against a 1.0 in limit |
| Test the assumptions | Repeated it for sustained load only: the limit is still exceeded |
| State the consequence | Marked the item not verified and recommended withholding the next concrete pour, citing the clause |

**Both models found the missing calculation, and both got 5.12 in.** The difference was what came
next. Gemini tested whether its conclusion survived other assumptions and tied it to a decision
due in two days. Gemma's summary reported the number and asked for a revised calculation.

**Where the harness mattered.** When the early review fired at 80% of the budget, Gemini had
finished its analysis but had not written the memo. Its next action was the script that generated
it, and the budget ended the run a few steps later. Without that prompt, this could have been a
tenth zero.

**Where it falls short of an engineer.** A reviewer drafts early and revises. The agent treats
writing as the last step, which is exactly what makes a budget dangerous.

## 4. Cross-model results

![Score on each of the 29 development tasks for Gemini 4 Neon and Gemma 4 26B](figures/per-task-scores.png)

*Figure 2. The nine tasks where Gemini scored zero account for 65% of the score it lost.*

| Model, same harness | Tasks | Mean | Check found problems | Loop guard fired | Stopped by budget |
|---|---|---|---|---|---|
| Gemini 4 Neon | 29 | **0.521** | 2 | 0 | 25 |
| Gemma 4 26B | 29 (28 graded) | 0.055 | 12 | 10 | 7 |
| gpt-oss 120B | 8 | 0.016 | – | – | – |

- **The check and loop guard work mostly for the weaker model.** They catch its failures, but did
  not lift its mean: 0.060 before, 0.055 after (graded tasks only). Detecting a hollow file does not give the model
  the ability to fill it.
- **The early review matters most for the stronger model,** which has real work to save.
- **gpt-oss exposed a serving problem.** Replies often arrived with neither text nor a tool call
  (4 of 5 direct requests with one task's prompt), so most tasks ended within a few steps.

**What we did not measure.** We never ran the unmodified sample on Gemini, so these results compare
models under one harness. They do not show how much of Gemini's 0.521 the harness adds.

## 5. Efficiency and scaling

![Score against estimated model cost per task, on a log scale, for two Gemma runs and one Gemini run](figures/score-vs-cost.png)

*Figure 3. Nearly halving Gemma's cost per task left its mean within noise. Gemini costs about 24
times as much per task and scores about 9 times as high.*

| Run | Tasks | Mean | Input tokens | Estimated cost |
|---|---|---|---|---|
| Gemma, no budget | 29 (27 graded) | 0.060 | 70.9M | $10.76 |
| Gemma, final harness | 29 (28 graded) | 0.055 | 42.4M | $6.17 |
| Gemini, final harness | 29 | 0.521 | 80.0M | $144 |

- **Gemma has plateaued.** Cutting its tokens by 40% left the score within noise, so more compute is
  not what it lacks.
- **Gemini has not.** 25 of 29 tasks ended at a limit, and those tasks hold all of the lost score.
- **Where we expect the headroom:** getting correct work saved before a limit, then raising the limit.

## 6. Limits

- One run per configuration. On repeated runs a single task moved by more than 0.1.
- The fixes for our four mistakes are untested at scale, so the entry does not include them.
- The local judge failed on one Gemma task, which we report as ungraded rather than zero.
- The harness was developed with an AI coding assistant.

## 7. Reproducing

`artifacts/` holds the files from the 29-task Gemini run, exported by the official kit. `docs/experiments.md` logs every run, including the failed
ones, with the commit that introduced each fix.
