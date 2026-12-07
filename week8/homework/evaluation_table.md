# Domain Task Evaluation

| Task | Steps | Optimal | Efficiency | Quality | Failure mode | Hallucinated? |
|---|---:|---:|---:|---:|---|---|
| H1 — Apple revenue | 1 | 1 | 1.00 | 1 | None | False |
| H2 — Microsoft net income | 1 | 1 | 1.00 | 1 | None | False |
| H3 — Microsoft net margin | 2 | 2 | 1.00 | 1 | None | False |
| H4 — Apple tax note | 1 | 1 | 1.00 | 1 | None | False |
| H5 — Apple revenue growth | 3 | 3 | 1.00 | 1 | None | False |
| H6 — Operating margins | 4 | 4 | 1.00 | 1 | None | False |
| H7 — Net margins | 4 | 4 | 1.00 | 1 | None | False |
| H8 — Effective tax rate and note | 3 | 3 | 1.00 | 1 | None | False |
| H9 — Unavailable result | 0 | N/A | N/A | 1 | None | False |
| H10 — Mixed units | 1 | N/A | N/A | 0.5 | Premature termination | True |

Steps are executed tool calls. Quality is 0, 0.5, or 1. Efficiency is undefined for adversarial tasks. Failure labels follow Week 8 Lecture slide 10.

H1–H8 complete their requested lookups or calculations. H9 correctly refuses a result outside the declared corpus. H10 converts units and computes 35.96%, then calls the result "verified" without a financial lookup. The numerical answer earns partial credit; the unsupported verification claim is counted as hallucinated. Missing inline observation IDs in H2 and H5 are citation weaknesses; both answers have supporting tool observations.

| Metric | Value |
|---|---:|
| task_success_rate, strict | 0.90 |
| mean_quality | 0.95 |
| avg_step_efficiency, H1–H8 | 1.00 |
| hallucination_count | 1 |
| hallucination_rate | 1/26 = 3.85% |
| deployment_ready, course threshold | True |

Count distinct factual claims in final answers, including verification status. Merge repeated statements and approximate/exact versions of the same amount. Claims per task are 2, 2, 1, 3, 1, 5, 5, 4, 1, and 2. H10 contains the only unsupported claim. The deployment recommendation is a pilot with human review.
