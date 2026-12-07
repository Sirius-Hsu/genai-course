# Failure Mode Audit

## Failure Classification

Scope: the 20 single-turn questions, P01-P10, N01-N05, and A01-A05. Observed counts: Type A = 0; Type B = 0; Type C = 0; Type D = 0. Memory-conversation formatting deviations are discussed separately in the recommendation memo.

| Question | Failure Type | Root Cause | Proposed Fix |
|---|---|---|---|
| All 20 questions | None observed | Answers matched the available evidence and required format. Negative cases correctly refused. | None required for the observed answers. Proposed extension: include adjacent paragraphs with selected chunks. |

## Analysis

Twenty questions were answered correctly in this run: ten positive cases, five negative cases, and five adversarial cases. Each response satisfied the two-line format. No Type A retrieval failures, Type B unsupported answers, Type C format failures, or Type D over-refusals occurred in this suite. Consequently, no failure type was most common, and these results provide no observed failure case for the examples.

Retrieved evidence supports this outcome. Date metadata restricted each dated question to the requested FOMC statement, and semantic ranking selected relevant passages within that statement. The positive answers recovered policy ranges, voting details, and economic descriptions. Adversarial answers corrected misleading dates, quantities, and policy interpretations. All five negative questions received the required refusal.

Retrieval scores need separate interpretation. Four negative cases received one because the requested information was absent or no matching document existed. Such scores do not establish Type A failures, which require correct evidence inside the index. The judge's explanations also blur topical relevance and evidence availability. The raw mean of 4.2 therefore needs this qualification; it does not imply four answerable questions failed.

A prospective architectural extension would attach adjacent paragraphs to selected chunks, preserving evidence that crosses chunk boundaries. Keep meeting dates attached to all expanded passages and preserve the existing date filter. Hold the model and system prompt fixed during comparison. Record answer correctness and inspect how each added passage supports the answer. Future evaluation should include ambiguous meeting references, comparisons spanning additional dates, and questions whose supporting details occupy separate passages.
