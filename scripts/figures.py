"""Draws the writeup's figures into docs/figures from docs/figures/scores.csv (needs matplotlib)."""

import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "figures")
INK, MUTED, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE = "#257de0", "#f47230"
GEMINI, GEMMA = "gemini-4-neon", "gemma-4-26b"
plt.rcParams.update({
    "font.family": ["Segoe UI", "Arial", "DejaVu Sans"], "font.size": 10, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True})


def load():
  """Returns {(model, harness): {task: (score or None, cost)}}."""
  runs = {}
  with open(os.path.join(OUT, "scores.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
      score = float(r["score"]) if r["graded"] == "1" else None
      runs.setdefault((r["model"], r["harness"]), {})[r["task"]] = (score, float(r["cost_usd"]))
  return runs


def mean(values):
  values = list(values)
  return sum(values) / len(values)


def heading(fig, title, subtitle):
  fig.text(0.02, 0.975, title, fontsize=13.5, fontweight="bold", va="top")
  fig.text(0.02, 0.975 - 0.34 / fig.get_figheight(), subtitle, fontsize=9.5, color=MUTED, va="top",
           linespacing=1.4)


def save(fig, name):
  fig.savefig(os.path.join(OUT, name), dpi=180, facecolor="white")
  plt.close(fig)


def architecture():
  fig = plt.figure(figsize=(8.6, 6.1))
  ax = fig.add_axes([0.02, 0.01, 0.96, 0.86])
  ax.set(xlim=(0, 100), ylim=(0, 62))
  ax.axis("off")

  def box(x, y, w, h, title, body, ours):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                facecolor="#e8f2fe" if ours else "#f5f5f5",
                                edgecolor=BLUE if ours else AXIS, linewidth=1.3, clip_on=False))
    ax.text(x + 1.5, y + h - 1.5, title, fontsize=10.5, fontweight="bold", va="top")
    ax.text(x + 1.5, y + h - 5, body, fontsize=9.5, color="#444444", va="top", linespacing=1.4)

  def arrow(a, b, label="", at=None, ha="left", style="-|>"):
    ax.annotate("", b, a, arrowprops={"arrowstyle": style, "color": MUTED, "lw": 1.3,
                                      "shrinkA": 0, "shrinkB": 0})
    if label:
      ax.text(*at, label, fontsize=9.5, color=MUTED, ha=ha, va="center", linespacing=1.3)

  box(4, 50, 40, 11.5, "Review turn", "Model gets the findings, re-reads the\ntask, recomputes key numbers", True)
  box(56, 50, 40, 11.5, "Deliverable check", "Plain code opens every file: missing,\nempty, placeholder, duplicate", True)
  box(0, 33, 17, 11, "Task", "Instructions,\nproject files", False)
  box(30, 33, 40, 11, "Agent loop", "Model picks an action, sees the result,\nrepeats; a third identical call is refused", False)
  box(83, 33, 17, 11, "Graded", "Files and a\nsummary", False)
  box(4, 16.5, 40, 10.5, "Sample's tools", "bash, read, write, edit,\nand the task's own tools", False)
  box(56, 16.5, 40, 10.5, "Added tools", "View drawings, with zoom\nConvert units, refusing mismatches", True)
  arrow((17, 38.5), (30, 38.5))
  arrow((70, 38.5), (83, 38.5), "after\nreview", (76.5, 42), "center")
  arrow((63, 44), (63, 50), "done, or 80% of budget", (64.2, 47))
  arrow((56, 55.5), (44, 55.5), "findings", (50, 57.2), "center")
  arrow((37, 50), (37, 44), "fix the files", (35.8, 47), "right")
  arrow((37, 33), (37, 27), style="<|-|>")
  arrow((63, 33), (63, 27), style="<|-|>")

  # the budget as a timeline: what the harness does at each share of it
  ax.text(0, 13.2, "Budget per task: 20 minutes or 3M full-price input tokens, whichever is used first",
          fontsize=10.5, fontweight="bold", va="center")
  ax.plot([0, 100], [9.5, 9.5], color=BLUE, lw=5, solid_capstyle="butt")
  for x, share, text, ha in ((0, "0%", "agent is told\nthis limit", "left"),
                             (40, "40%", "nothing saved yet?\nask for a full draft", "center"),
                             (80, "80%", "check and review\nstart early", "center"), (100, "100%", "stop", "right")):
    ax.plot([x, x], [8, 11], color=INK, lw=1.5, clip_on=False)
    ax.text(x, 6.8, share, fontsize=10, fontweight="bold", ha=ha, va="top")
    ax.text(x, 4, text, fontsize=9.5, color="#444444", ha=ha, va="top", linespacing=1.3)
  heading(fig, "The harness checks the files, not the model's claim that they are done",
          "Blue: added by ple-proofload. Gray: Google's sample harness (the repeat limit is ours).")
  save(fig, "architecture.png")


def per_task(runs):
  gemini, gemma = runs[GEMINI, "final"], runs[GEMMA, "final"]
  order = sorted(gemini, key=lambda t: (gemini[t][0], gemma[t][0] or 0, t))
  fig = plt.figure(figsize=(8.4, 9.2))
  ax = fig.add_axes([0.36, 0.06, 0.6, 0.82])
  for y, task in enumerate(order):
    a, b = gemini[task][0], gemma[task][0]
    if b is not None:
      ax.plot([b, a], [y, y], color=AXIS, lw=1.5, zorder=1)
      # equal scores: the larger orange dot shows as a ring around the blue one
      ax.scatter(b, y, s=110 if a == b else 50, color=ORANGE, zorder=2, edgecolor="white", lw=1, clip_on=False)
    else:
      ax.text(0, y, "Gemma not graded", fontsize=8.5, color=MUTED, va="center")
    ax.scatter(a, y, s=50, color=BLUE, zorder=3, edgecolor="white", lw=1, clip_on=False)
  zeros = sum(gemini[t][0] == 0 for t in order)
  ax.plot([0.06, 0.06], [-0.25, zeros - 0.75], color=MUTED, lw=1)
  ax.text(0.085, (zeros - 1) / 2, f"Gemini scored 0 on {zeros} tasks.\nAll {zeros} were cut off by our time\n"
          "or token budget, as were 16 of the other 20.", va="center", fontsize=9.5, linespacing=1.4, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
  ax.set_yticks(range(len(order)), order, color=INK, fontsize=9)
  ax.set(xlim=(-0.02, 1.02), ylim=(-0.7, len(order) - 0.3), xlabel="Score")
  ax.grid(axis="x", color=GRID, lw=0.8)
  ax.tick_params(length=0)
  ax.spines["left"].set_visible(False)
  means = [mean(s for s, _ in run.values() if s is not None) for run in (gemini, gemma)]
  ax.legend(handles=[Line2D([], [], marker="o", ls="", color=c, ms=7, label=f"{n}  (mean {m:.3f})")
                     for c, n, m in ((BLUE, "Gemini 4 Neon", means[0]), (ORANGE, "Gemma 4 26B", means[1]))],
            loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=2, frameon=False, handletextpad=0.2)
  lost = zeros / sum(1 - gemini[t][0] for t in order)
  heading(fig, f"The {zeros} tasks where Gemini scored zero are {lost:.0%} of all the score it lost",
          "Score per development task, same harness, one run each, before the fixes. Local judge.")
  save(fig, "per-task-scores.png")


def score_vs_cost(runs):
  fig = plt.figure(figsize=(8.4, 5.4))
  ax = fig.add_axes([0.08, 0.11, 0.89, 0.7])
  series = [((GEMMA, "no budget"), ORANGE, "white", "Gemma, no budget", (0.46, 0.41), "left"),
            ((GEMMA, "final"), ORANGE, ORANGE, "Gemma, final harness", (0.12, 0.43), "left"),
            ((GEMINI, "final"), BLUE, BLUE, "Gemini, final harness", (1.95, 0.62), "right")]
  averages = []
  for key, color, fill, name, label, ha in series:
    points = [(c, s) for s, c in runs[key].values() if s is not None]
    ax.scatter(*zip(*points), s=26, facecolor=fill, edgecolor=color, alpha=0.45, lw=1, zorder=2, clip_on=False)
    x, y = mean(c for c, _ in points), mean(s for _, s in points)
    averages.append((x, y))
    ax.annotate(f"{name}\n{y:.3f} at ${x:.2f} per task", (x, y), label, ha=ha, va="center", fontsize=10,
                linespacing=1.35, zorder=3,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 2},
                arrowprops={"arrowstyle": "-", "color": MUTED, "lw": 0.9, "shrinkB": 8})
    ax.scatter(x, y, s=170, marker="D", facecolor=fill, edgecolor=color if fill == "white" else "white",
               lw=2, zorder=4)
  ticks = [0.05, 0.1, 0.25, 0.5, 1, 2.5, 5]
  ax.set_xscale("log")
  ax.set_xticks(ticks, [f"${t:g}" if t >= 1 else f"${t:.2f}" for t in ticks])
  ax.minorticks_off()
  ax.set(xlim=(0.035, 9.5), ylim=(-0.03, 1.04), xlabel="Estimated model cost per task (log scale)", ylabel="Score")
  ax.grid(color=GRID, lw=0.8)
  ax.tick_params(length=0)
  (_, _), (gemma_cost, gemma_score), (gemini_cost, gemini_score) = averages
  heading(fig, f"Gemini costs {gemini_cost / gemma_cost:.0f} times as much per task as Gemma and scores "
          f"{gemini_score / gemma_score:.0f} times as high",
          "Small circles: one task each. Diamonds: run averages over graded tasks. Local judge, one run each,\n"
          "before the fixes in section 1.")
  save(fig, "score-vs-cost.png")


if __name__ == "__main__":
  data = load()
  architecture()
  per_task(data)
  score_vs_cost(data)
