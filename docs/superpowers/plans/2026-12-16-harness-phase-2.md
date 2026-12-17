# Harness Phase 2 Implementation Plan (Dec 17-27)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Measure the harness on all 29 dev tasks, sort every failure by cause, and add the first engineering tool (unit conversion with dimension checking).

**Architecture:** A triage script reads one eval run folder and labels each task by failure cause, using a decision table. The baseline run feeds it. Each further tool is added only if the triage shows at least 2 of 29 tasks failing for the cause it targets. The unit tool is a harness-side tool in `serve.py` backed by a pure-Python module, `units.py`.

**Tech Stack:** Python 3.12, stdlib only (no new dependencies), pytest, the kit's `eval/run.py`.

**Spec:** `docs/design.md` (approved 2026-12-14, updated 2026-12-16)

## Global Constraints

- No code that detects or special-cases a task (design, non-goals). Tools must be general.
- No new runtime dependencies in `requirements.txt` (the build has internet, but every dependency adds risk).
- Spending: $15 for the whole project (user rule). Every paid run is approved by the user first, with its estimated cost.
- Never read grader or test folders of a task, beyond the eval run's printed status (fair play).
- The author writes `units.py` (the conversion logic) and, later, A* routing; Claude writes tests and reviews (design, "Who writes what").
- Commits: author divtandon, no AI co-author line (user rule).
- Run tests with `uv run -q --with pytest --with-requirements requirements.txt python -m pytest -q tests` (`pytest.exe` is blocked by Smart App Control).

## Review Focus

1. **Temperatures:** `degC` to `K` is an offset, not a factor. `convert(20, "degC", "K")` must give 293.15. Inside a compound (`W/m*degC`), a degree is a size, not an offset. Test in Task 3.
2. **How people write units:** `kN·m`, `m²`, `m3`, `N/mm^2`, `kg/m^3`, `ft-lbf` (the dash), extra spaces. These either parse or raise a clear `UnitError`; never a silent wrong answer. Test in Task 3.
3. **A trial with no harness log** (the harness crashed before it started): triage labels it `no log` and keeps going. Test in Task 1.
4. **A model sending numbers as strings** (`"value": "12.5"`): the units tool accepts a numeric string and returns an error message for a non-numeric one, never an exception. Test in Task 3.
5. **Ambiguous units:** `lb` (mass or force?), `ton`. Refuse them and name the choices (`lbm`, `lbf`, `tonne`, `short_ton`). Test in Task 3.

---

### Task 1: Failure triage script

**Files:**
- Create: `scripts/triage.py`
- Test: `tests/test_triage.py`

**Interfaces:**
- Consumes: an eval run folder: `results.json` (`tasks[].id, score, kind, trial`) and, per trial, `<run>/<trial>/agent/ple-proofload.txt`. Harness log lines start with `harness: `; we log `review turn`, `repeat guard` and `harness error`.
- Produces:
  - `count_log(text: str) -> dict`, with keys `calls` (lines starting `harness: ` that are tool calls), `pdf_reads` (read_file calls on a `.pdf`), `review` (int), `guard` (int), `errors` (int) and `max_repeat` (longest run of identical consecutive call lines).
  - `label(row: dict) -> str`: the first rule that matches wins.

    | # | Condition | Label |
    |---|---|---|
    | 1 | `kind == "grader failed"` | `unmeasured` |
    | 2 | no log file | `no log` |
    | 3 | `guard > 0` or `max_repeat >= 10` | `loop` (before errors: a loop can cause one) |
    | 4 | `errors > 0` | `harness error` |
    | 5 | `review == 0` | `no review` |
    | 6 | `score == 0` | `zero` |
    | 7 | `score < 0.138` | `low` |
    | 8 | otherwise | `ok` |
  - `triage(run_dir: str) -> list[dict]`, one row per task: `id, score, kind, label` plus the `count_log` keys.
  - CLI: `python scripts/triage.py RUN_DIR` prints a table and a count per label.

- [ ] **Step 1: Write the failing tests** in `tests/test_triage.py`:
  - `test_count_log`: a 6-line log string with 3 identical bash lines, 1 `read_file {"path": "a/b.PDF"}`, 1 `review turn: ...` and 1 `repeat guard: bash x3` gives `calls == 4, pdf_reads == 1, review == 1, guard == 1, max_repeat == 3`.
  - `test_label_rules`: one row per table line, each giving its label. Include the 0.138 edge: `score=0.138` gives `ok` and `0.1379` gives `low`.
  - `test_triage_missing_log`: a `tmp_path` run folder with `results.json` naming a trial that has no `agent/` folder gives the row label `no log` and no exception.
- [ ] **Step 2: Run them:** `... python -m pytest -q tests/test_triage.py`. Expected: FAIL (`ModuleNotFoundError: triage`).
- [ ] **Step 3: Implement** `scripts/triage.py` with the interfaces above. Code the rule table as a list of `(predicate, label)` pairs, checked in order.
- [ ] **Step 4: Run the full test suite.** Expected: all pass.
- [ ] **Step 5: Smoke test on a real run:** `python3 scripts/triage.py ~/runs/v3-read-alias` (in WSL). Expected: the memo task is labelled `loop` and the landscape task `unmeasured`.
- [ ] **Step 6: Commit:** "Add failure triage: label each task by cause from the harness log".

### Task 2: Baseline on all 29 dev tasks (an operations task: needs user approval, about $6-7)

**Files:**
- Modify: `docs/experiments.md` (run row, plus a "Baseline failures" table)

- [ ] **Step 1: Get the user's OK** for the cost. Start Docker and the proxy with `local.env` loaded (`docs/setup-notes.md`).
- [ ] **Step 2: Run** in WSL from `~/ple`: `uv run -q python eval/run.py ~/ple-proofload --env-file local.env --tasks-dir ~/ple-tasks/tasks --no-export --out ~/runs/baseline-29`. Run it in the background, about 4-6 hours, ideally overnight.
- [ ] **Step 3: Import and triage:** `python3 scripts/runs_db.py add ~/runs/baseline-29 && python3 scripts/runs_db.py report && python3 scripts/triage.py ~/runs/baseline-29`.
- [ ] **Step 4: Regrade unmeasured tasks once:** `uv run python eval/run.py --regrade ~/runs/baseline-29 --env-file local.env`. Record what is still unmeasured.
- [ ] **Step 5: Look at the 5 lowest `low`/`zero` tasks** with `scripts/trajectory.py`, and write one line per task: what went wrong (wrong units, missed document, wrong clause, bad format, ...).
- [ ] **Step 6: Record** the run row and the failure table (label counts, plus the cause lines) in `docs/experiments.md`. Stop the proxy. Commit: "Record 29-task baseline and failure causes".

### Task 3: Unit conversion with dimension checking (the author writes `units.py`)

**Files:**
- Create: `units.py` (repo root, so the build includes it next to `serve.py`)
- Modify: `serve.py`: add a `units` tool to `TOOLS`, a handler, and a system prompt line
- Test: `tests/test_units.py`, plus a case in `tests/test_serve_pdf.py` style for the tool

**Interfaces:**
- Produces:
  - `class UnitError(ValueError)`
  - `parse(unit: str) -> tuple[float, tuple[int, int, int, int, int]]`: the factor to SI and the dimension vector over `(m, kg, s, K, A)`. Grammar: factors joined by `*`, `·` or `-`, one `/` (everything after it is divided), exponents as `^n`, a trailing digit (`m3`) or `²`/`³`, surrounding spaces ignored.
  - `convert(value: float, src: str, dst: str) -> float`: raises `UnitError("cannot convert kN to m: dimensions (1,1,-2,0,0) vs (1,0,0,0,0)")` when the vectors differ. Absolute temperature applies only when `src` and `dst` are both one of `K`, `degC`, `degF`, `degR` with no other factors.
  - `same_dimension(a: str, b: str) -> bool` (the dimensional-analysis idea: a formula is valid only if both sides have the same vector).
  - Unit table, at minimum: m, mm, cm, km, in, ft, yd, mi; kg, g, tonne, lbm, short_ton; s, min, h, day; K, degC, degF, degR; A; N, kN, MN, lbf, kip; Pa, kPa, MPa, GPa, bar, psi, ksi, psf; J, kJ, kWh, BTU; W, kW, MW, hp; L, gal (US); Hz. `lb` and `ton` raise `UnitError` naming the choices.
  - In `serve.py`, a tool `units(value: number|string, from_unit: string, to_unit: string)` that returns `"<value> <to_unit>"` (6 significant figures) or `"error: ..."`. It never raises.

- [ ] **Step 1 (Claude): Write the failing tests** in `tests/test_units.py`, all with `pytest.approx(rel=1e-6)`:
  - `convert(1, "ft", "m") == 0.3048`, `convert(1, "kip", "kN") == 4.448222`, `convert(1, "psi", "kPa") == 6.894757`
  - `convert(1, "furlong", "m")` raises `UnitError`, with "furlong" in the message
  - `convert(20, "degC", "K") == 293.15`, `convert(212, "degF", "degC") == 100`
  - `convert(1, "W/m*degC", "W/m*K") == 1` (everything after `/` is divided, so this is W/(m·degC); a degree inside a compound is a size)
  - `convert(1, "kN·m", "lbf*ft") == 737.5621`, `convert(1, "m²", "ft^2") == 10.76391`, `convert(1, "m3", "L") == 1000`, `convert(1, "N/mm^2", "MPa") == 1`
  - `same_dimension("kN*m", "J")` is True, and `same_dimension("kN", "kg")` is False
  - `convert(1, "lb", "kg")` raises `UnitError`, with "lbm" and "lbf" in the message
  - `convert(1, "kN", "m")` raises `UnitError`, with "dimensions" in the message
- [ ] **Step 2: Run them:** expected FAIL (`ModuleNotFoundError: units`).
- [ ] **Step 3 (author): Implement `units.py`** until all the tests pass. Claude reviews it after (correctness of the table values against NIST SP 811).
- [ ] **Step 4 (Claude): Write the tool tests:** `Agent.run_tool("units", {"value": "12.5", "from_unit": "ft", "to_unit": "m"})` returns `"3.81 m"`; `{"value": "abc", ...}` returns a string starting `error:`.
- [ ] **Step 5 (Claude): Wire up the tool in `serve.py`**: add it to `TOOLS`, add a `run_tool` handler entry, and add one prompt line: "Convert units with the units tool; it refuses mismatched dimensions."
- [ ] **Step 6: Run the full test suite.** Expected: all pass. Run `kit check` (the build must include `units.py`).
- [ ] **Step 7: Commit** in two commits: "Add units module with dimension vectors" (author) and "Expose unit conversion as a harness tool".
- [ ] **Step 8: Measure** (needs user approval, about $0.50-1): rerun the baseline tasks labelled `low` whose cause line says units, and compare.

### Task 4 onward: further tools, decided by the Task 2 triage

Each tool gets its own short plan only if at least 2 of 29 tasks fail for its cause:

| Cause in the triage | Tool | Author |
|---|---|---|
| Wrong code clause or threshold band | Decision-table boundary check (boundary-value testing) | Claude |
| Routing, path or clearance | A* on a grid (graph search) | the author |
| Geometry clashes | Box-overlap clash check (linear algebra) | Claude |
| Stopping too early or late | Review turn tuned by remaining time (decision process) | Claude |

The job runner (queue, workers, heartbeats) gets a separate plan on Dec 21.
