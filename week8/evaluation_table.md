# Lab 7 Evaluation

| Task | Steps | Optimal | Efficiency | Correct? | Failure mode |
|---|---:|---:|---:|---:|---|
| T1 — Tokyo population | 1 | 2 | 2.00 | 0.5 | Premature termination |
| T2 — Car price and tax | 1 | 1 | 1.00 | 1 | None |
| T3 — GDP per capita comparison | 2 | 4 | 2.00 | 1 | None |
| T4 — Unverifiable breakfast | 1 | N/A | N/A | 1 | None |
| T5 — Monthly net income | 1 | 1 | 1.00 | 1 | None |

Steps counts executed agent tool calls. Optimal values retain the starter estimates; T4 has undefined efficiency. Correct? uses 0, 0.5, or 1. Failure categories follow Week 8 Lecture slide 10.

T1 reproduces the observed population and date. It omits the required Tokyo Metropolis boundary. T2 returns USD 45,465. T3 compares 2026 figures in USD and retains South Korea's estimated range; its sources are not a single harmonized series. T4 gives no invented breakfast. T5 correctly derives USD 816,000 monthly net income from the supplied inputs; the calculator directly computes revenue only.

| Metric | Value |
|---|---:|
| task_success_rate, mean quality | 0.90 |
| full_success_rate | 0.80 |
| avg_step_efficiency | 1.50 |
| hallucination_count | 0 |
| deployment_ready, course threshold | True |

Final answers are scored against saved observations and task inputs. All five have support for their factual content; this does not independently establish the accuracy of retrieved web sources. Efficiency above 1 reflects the retained optimal estimates.
