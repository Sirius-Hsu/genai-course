# Financial Evidence Q&A

Llama 3 8B is adapted to answer financial questions from supplied report evidence.
The base and FinQA adapter use identical prompts and decoding settings.
Expected responses contain an Answer line and a Calculation line.

## Data and Training

FinQA (Chen et al., 2021) supplies public financial facts, questions, answers, and
calculation programs. Its project specifies CC BY 4.0 for the data.
Data version: `0f16e2867befa6840783e58be38c9efb9229d742`.

The experiment uses 500 training, 50 validation, and 10 test examples from
separate original splits. Each subset is balanced by reference program length:
one operation or multiple operations. Length filtering retains complete evidence
and targets within 1024 tokens. The Q7 reference program omits an operation,
so this balance describes dataset labels.

| Setting | Value |
|---|---|
| Base model | `meta-llama/Meta-Llama-3-8B` |
| Recorded hardware | One NVIDIA L4 GPU, Google Colab |
| Quantization and precision | 4-bit NF4, double quantization, FP16 |
| LoRA | Rank 16, alpha 32, dropout 0.05 |
| Target modules | q_proj, k_proj, v_proj, o_proj |
| Epochs | 3 |
| Learning rate | 0.0002, linear schedule, 5% warmup |
| Batch size | 2 training, 1 validation |
| Gradient accumulation | 4; effective training batch size 8 |
| Optimizer | 8-bit AdamW, weight decay 0.01, gradient clipping 1.0 |
| Objective | Completion-only cross entropy |
| Sequence length | 1024 |
| Seed | 42 |
| Generation | Greedy, maximum 128 new tokens |

## Results and Access

| Metric | Saved result |
|---|---|
| Final training loss, last epoch | 0.1668 |
| Final validation loss | 0.2573 |
| Trainable parameters | 13,631,488 |
| Mean domain accuracy score, base / adapter | 3.2 / 3.9 |
| Mean format score, base / adapter | 3.0 / 5.0 |
| Mean tone score, base / adapter | 3.0 / 5.0 |

Ratings are manual scores from 1 to 5 on ten test questions. Every adapter
response follows the two-line format. Arithmetic errors remain, including
6,327 paired with a program totaling 6,957. Q1's reference answer conflicts
with its evidence; evaluation uses the evidence sum.

- [Published adapter and model card](https://huggingface.co/SiriusHsu/Llama-3-8B-FinQA-QLoRA)
- [Public Gradio demonstration](https://a68e59e13dfab0ec5f.gradio.live)

The demonstration uses a temporary share URL and requires the Colab runtime
to remain active.

## Files

- `notebook.ipynb`: training, saved metrics, ten comparisons, manual evaluation,
  and an embedded demonstration screenshot.
- `app.py`: shared prompt, inference functions, comparison interface, and
  loading of the published adapter.
- `analysis.md`: 200-word comparison and 100-word production discussion.
- `demo.jpg`: screenshot showing a financial question and both responses.

## Run

Use a Colab GPU runtime with access to the base model. Store the Hugging Face
token in the Colab secret `HF_TOKEN` and upload `app.py` beside the notebook.
Training and publication require repository write permission.
Run the notebook cells in order to reproduce the experiment.

To launch the published adapter without training, upload `app.py` in a fresh
Colab GPU session, run the notebook's dependency installation cell, and execute
`%run app.py`. The token needs permission to read the base model.
The interface displays both models on the same prompt.

Built with Meta Llama 3.
