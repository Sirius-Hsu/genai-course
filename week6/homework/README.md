# Prompt Engineering Audit

This project evaluates five prompting strategies for explaining numerical results from generative AI experiments. The five recorded inputs cover VAE training, GAN stability, diffusion schedules, DDPM–DDIM sampling, and classifier-free guidance. Two separate experiments supply the few-shot examples.

V5 wins with average correctness of 4.0, usefulness of 4.0, and a 20% raw JSON format pass rate. It ties V1 on correctness and ranks higher on usefulness. V3 is the weakest variant and supplies the baseline for three adversarial tests and three cumulative revisions.

The first revision improves raw JSON compliance from 0/3 to 3/3 on the stress tests. The final V6 retains valid formatting and still makes an unsupported mode collapse claim. The V5 LangChain implementation produces five valid objects by parsing Markdown-wrapped JSON. A separate controlled example triggers field validation and one successful model-assisted repair. Structural validation leaves factual errors and omissions unresolved.

## Files

- `notebook.ipynb`: prompts, embedded experiment records, model responses, evaluation, adversarial tests, and LangChain implementation.
- `analysis.md`: prompt comparison, adversarial failure classifications, iteration outcomes, and the 200-word and 150-word analyses.
- `capstone_pitch.md`: one-paragraph project pitch covering the problem, architecture, and extension of the Week 7 RAG lab.

