# Financial Statement Research Agent

A LangGraph ReAct agent compares Apple and Microsoft financial statements for FY2023–FY2024. Four financial records and selected report notes are embedded in the notebook. All amounts use USD millions; the companies have different fiscal year ends.

## Tools and Memory

- `GetFinancials` retrieves one company-year record with its source label.
- `GetReportNote` retrieves selected reporting context.
- `FinancialCalculator` computes financial margins, tax rates, and growth.

The agent chooses tools autonomously, accumulates structured findings, and cites observation identifiers. The limit is 12 LLM rounds; the trace also counts executed tool calls.

## Runtime

Google Colab runs `notebook.ipynb`. The OpenAI secret is named `OpenAI`. GPT-4o performs API inference; Python handles the financial calculations. Dependencies are installed in the notebook.

## Evaluation

The suite contains four simple tasks, four multi-step tasks, and two adversarial tasks. H8 demonstrates three-step financial research. H9 requests an unavailable reported result; H10 tests a misleading unit instruction.

Strict success is the proportion with quality 1. Mean quality also includes partial credit. Step efficiency is optimal divided by executed tool calls for H1–H8. Hallucination count measures affected answers; hallucination rate measures unsupported factual claims divided by all factual claims.

## Key Metrics

| Metric | Value |
|---|---:|
| task_success_rate, strict | 0.90 |
| mean_quality | 0.95 |
| avg_step_efficiency, H1–H8 | 1.00 |
| hallucination_count | 1 |
| hallucination_rate | 1/26 = 3.85% |
| deployment_ready, course threshold | True |

H8 completes financial lookup, effective tax rate calculation, and report note retrieval in three calls. H9 correctly refuses an unavailable reported result. H10 normalizes units and computes the correct margin, then claims verification without a financial lookup. Its numerical result receives partial credit; the verification claim lacks evidence.

## Improvements

Add a final verification node and retain structured links between reported inputs, sources, calculations, and claims. A proposed financial input verification tool would compare supplied amounts with published records and return their sources and verification status. The deployment recommendation is a pilot with human review of sources, periods, units, and final claims.
