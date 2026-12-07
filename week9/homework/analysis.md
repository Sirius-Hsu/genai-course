# Analysis

## Fine-Tuning Comparison

The adapter improved response structure across ten financial questions. Adapter responses followed two-line formatting, raising mean format scores from 3.0 to 5.0. Mean tone scores also increased from 3.0 to 5.0. The base model often repeated evidence or generated unrelated code.

Mean manual accuracy scores rose from 3.2 to 3.9. In Q2, the adapter supplied the correct division and rounded 86.7841% to a valid whole-percent answer, 87%. In Q1, both models returned 7,403, and the adapter added a correct calculation. The reference answer, 7,408, conflicts with the supplied figures. Q7 also contains an incomplete reference program. These inconsistencies require evaluation against the evidence.

Arithmetic remained unreliable. In Q8, the adapter returned 6,327 alongside a program totaling 6,957. Its Q6 percentage was less precise than the base response. Nine adapter programs used the intended operations; correct programs did not guarantee correct answers.

The lecture's overfitting on small datasets failure mode fits the loss pattern: training loss decreased, and validation loss rose from 0.2475 to 0.2573 after epoch two. Rank too high for dataset is another possible explanation: 13.6 million trainable parameters were fitted using 500 examples. Fine-tuning improved formatting and the mean domain score, with numerical inconsistencies remaining in several answers.

## Production Deployment

A production financial assistant needs traceable source excerpts, explicit reporting periods, and consistent units. Each response should link its figures to the supplied evidence and show the calculation in readable form. A calculator should verify arithmetic before the answer reaches the user. The interface also needs controls for confidential documents, access permissions, request limits, and retention settings. Monitoring should track unsupported claims, response quality, latency, and failures. An analyst review step is essential for decisions. Persistent GPU hosting and a maintained model version would support reliable access. Clear scope statements should explain the limits of this financial question answering service.
