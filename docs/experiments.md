# Experiments

Each row is one run. Judge for local runs: Gemma 4 26B (the official judge is Claude Opus 5.5), so judged scores are approximate.

| # | Date | Harness | Model | Tasks | Mean score | Input tokens | Output tokens | Notes |
|---|---|---|---|---|---|---|---|---|
| 0 | 2026-12-15 | official `minimal` sample, unchanged | gemma-4-26b | 2 | 0.039 (0.078, 0.000) | 2.92M | 18.7k | Both wrote deliverables; one task used 2.7M input tokens in 10 min |

## Observations

- Run 0, 0-score task: 7 of 61 commands failed. The model typed its `read_file` tool as a shell
  command and used `grep` on PDF files. PDFs were referenced 29 times. Reading PDFs reliably is a
  first candidate fix.
- Run 0: input tokens grow with every turn because the full history is re-sent; 2.7M input for
  15k output on one task. The `custom-openai` sample compacts history at 90k tokens.
