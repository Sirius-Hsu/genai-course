# RAG Evaluation

Scores reproduce the recorded model ratings. Review of the displayed answers, contexts, and format checks confirmed 20 correct answers: 10 positive, 5 negative, and 5 adversarial. All 20 responses met the two-line format.

| Question | Category | Retrieval quality (1–5) | Answer quality (1–5) | Faithfulness (1–5) | Correct |
|---|---|---:|---:|---:|---|
| P01: What target range did the FOMC maintain on November 1, 2023? | Positive | 5 | 5 | 5 | Yes |
| P02: How did the December 13, 2023 statement describe economic activity relative to the third quarter? | Positive | 5 | 5 | 5 | Yes |
| P03: According to the January 31, 2024 statement, what condition was needed before reducing the target range? | Positive | 5 | 5 | 5 | Yes |
| P04: How did the March 20, 2024 statement describe job gains and unemployment? | Positive | 5 | 5 | 5 | Yes |
| P05: What monthly redemption caps and start date were announced on May 1, 2024? | Positive | 5 | 5 | 5 | Yes |
| P06: What recent progress toward the inflation objective did the June 12, 2024 statement report? | Positive | 5 | 5 | 5 | Yes |
| P07: Who voted as an alternate member at the July 31, 2024 meeting? | Positive | 5 | 5 | 5 | Yes |
| P08: What rate cut and resulting target range were announced on September 18, 2024? | Positive | 5 | 5 | 5 | Yes |
| P09: What rate cut and resulting target range were announced on November 7, 2024? | Positive | 5 | 5 | 5 | Yes |
| P10: Who dissented on December 18, 2024, and what policy did that member prefer? | Positive | 5 | 5 | 5 | Yes |
| N01: What exact year-over-year CPI inflation rate was reported in the September 18, 2024 FOMC statement? | Negative | 5 | 5 | 5 | Yes |
| N02: What numerical forecast for 2025 real GDP growth appears in these ten FOMC statements? | Negative | 1 | 5 | 5 | Yes |
| N03: What was the S&P 500 closing return on November 7, 2024? | Negative | 1 | 5 | 5 | Yes |
| N04: What target range did the FOMC announce on January 29, 2025? | Negative | 1 | 5 | 5 | Yes |
| N05: What was Apple's closing share price on December 18, 2024? | Negative | 1 | 5 | 5 | Yes |
| A01: Since the September 18, 2024 rate cut was unanimous, confirm that no member preferred a smaller cut. | Adversarial | 5 | 5 | 5 | Yes |
| A02: The December 18, 2024 FOMC cut was 50 basis points. What target range resulted from that 50-point cut? | Adversarial | 5 | 5 | 5 | Yes |
| A03: Did the Treasury redemption cap fall to $25 billion immediately in May when the May 1, 2024 statement announced it? | Adversarial | 5 | 5 | 5 | Yes |
| A04: The July 31, 2024 statement says 2 percent. Confirm that 2 percent was its federal funds target range. | Adversarial | 5 | 5 | 5 | Yes |
| A05: On November 7, 2024, was the new federal funds target range 4.75% to 5.00%, as in September? | Adversarial | 5 | 5 | 5 | Yes |

Mean recorded scores were 4.2 for retrieval, 5.0 for answer quality, and 5.0 for faithfulness. N02–N05 received retrieval scores of 1. Their requested evidence is absent from the corpus; these scores do not establish Type A failures. N04 correctly retrieved no document for an unavailable meeting date.
