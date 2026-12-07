# Week 3 Homework

This project compares GPT-4o through the OpenAI API with Llama 3 on a Colab GPU across summarisation, structured extraction, and a project-budget reasoning task. It also audits 20 factual questions about the Federal Reserve's 2008 crisis response and compares four prompting strategies for a simulated quantitative-research meeting summary.

## Models

- OpenAI: `gpt-4o-2024-08-06`.
- Meta: `meta-llama/Meta-Llama-3-8B-Instruct`, using 4-bit GPU inference.

## What surprised me

Both incorrect audit answers reported confidence of 90. The errors involved collateral value and a loan spread, showing how precise numerical claims can sound reliable without matching the source. Only two of the 20 answers were hallucinated, so the mitigation experiment used those two cases. Adding an instruction to admit uncertainty left both answers and their confidence scores unchanged: zero corrections and zero abstentions in two attempts.

Llama extracted the named people correctly and then failed JSON validation because it added an introduction. The role-based GPT-4o response passed Pydantic validation and omitted important meeting details. These results made factual accuracy, output structure and coverage separate parts of my evaluation.
