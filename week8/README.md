# Lab 7 — Tool-Using ReAct Agent

Jingheng Xu · COM SCI-X 455 · Week 8

## Agent
A LangGraph agent uses OpenAI web search, a numerical calculator, and working memory. GPT-4o chooses actions; GPT-4.1 mini handles the search request. Each observation receives an evidence ID. The graph stops after ten reasoning rounds. API credentials come from the Colab secret named `OpenAI`.

## Evaluation
Five tasks cover factual retrieval, arithmetic, comparative research, and an unverifiable personal detail. The intentional experiments test repeated calls, malformed calculator arguments, and premature termination.

Steps counts executed tool calls. T4 has undefined efficiency. The course success metric averages the 0/0.5/1 quality scores; full_success_rate counts fully correct tasks. Hallucinated claims lack support in observations or task inputs.

## Results

| Metric | Value |
|---|---:|
| task_success_rate, mean quality | 0.90 |
| full_success_rate | 0.80 |
| avg_step_efficiency | 1.50 |
| hallucination_count | 0 |
| deployment_ready, course threshold | True |


