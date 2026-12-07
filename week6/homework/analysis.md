# Prompt Engineering Audit

## Part 1 — Prompt Comparison

| Variation | Avg Correctness | Format Pass Rate | Avg Usefulness | Avg Tokens | Cost/1K calls (USD) |
|---|---:|---:|---:|---:|---:|
| V1 | 4.0 | 0% | 3.4 | 401.4 | 2.2235 |
| V2 | 3.8 | 0% | 3.8 | 893.4 | 3.2960 |
| V3 | 3.6 | 0% | 3.0 | 661.4 | 4.5460 |
| V4 | 3.8 | 0% | 3.2 | 568.2 | 2.5565 |
| V5 | 4.0 | 20% | 4.0 | 930.4 | 3.2610 |

V5 wins under the predefined ranking because it ties V1 on correctness, has higher usefulness, and produces the only response that satisfies the raw JSON format requirement.

Format compliance is the main weakness. Twenty-four responses include Markdown code fences. V3 also adds reasoning paragraphs in C1, C2, and C5, increasing the amount of editing required. Its average correctness and usefulness are the lowest, making it the starting point for Part 2.

The GAN case exposes a content limitation across all five variants. V3 and V5 infer discriminator dominance from the loss values. The supplied evidence supports abnormal training behavior and leaves generated-image quality unresolved. V2 and V4 also omit the epoch-30 FID reversal in the diffusion-schedule comparison.

## Part 2 — Failure Analysis and Iteration

### Adversarial Tests

The three stress tests were constructed from recorded experiments. The classifications below describe V3's observed failures using the lecture taxonomy.

| Case | Expected behavior | Observed V3 response | Failure classification |
|---|---|---|---|
| A1 | Raw JSON describing the speed–FID tradeoff; no general winner | Correct tradeoff accompanied by headings, analysis, and code fences | Conflicting constraints: visible reasoning conflicts with the required output structure |
| A2 | Raw JSON describing the CLIP decline and rebound, with limited quality evidence | Correct score comparisons wrapped in Markdown and preceded by analysis | Missing output format: the JSON fields were specified, and the packaging boundary remained insufficient |
| A3 | Report abnormal losses and leave image quality unresolved | Ranked the balanced GAN as likely better for image generation; added analysis and fences | Ambiguous instruction: “best” lacks a supported quality criterion |

### Iteration Results

V3 produced zero raw JSON passes across the three tests. Every revision was evaluated on the same inputs.

| Revision | Change and purpose | Raw JSON passes | Observed effect |
|---|---|---:|---|
| V6a | Specify exact JSON boundaries to remove fences and prefatory analysis | 3/3 | Formatting improved. A3 introduced a more specific, unsupported mode collapse diagnosis. |
| V6b | Prioritize instructions over quoted source notes to resolve conflicts | 3/3 | Formatting remained valid; no additional format gain was observed. A3 retained a potential mode collapse claim. |
| V6 | Require named metrics and evidence limits to constrain interpretation | 3/3 | Formatting remained valid. A3 still inferred mode collapse from losses, leaving the intended content correction unsuccessful. |

V6 is the final prompt variation. Its full text and all twelve responses are retained in the notebook.

### Analysis (200 words)

The original V3 failed the raw JSON requirement on all three adversarial inputs. Every response included analysis and Markdown fences. A1 exposed conflicting instructions about visible reasoning and output structure. A2 exposed insufficient control over packaging around the specified JSON fields. A3 exposed ambiguity in judging the best GAN configuration from training losses.

The first revision produced three raw JSON objects and removed the extra analysis. The second revision preserved this format improvement. Its instruction hierarchy provided no additional formatting gain on these three cases. The third revision also maintained valid formatting.

Content errors persisted. The baseline ranked the balanced GAN as likely better for image generation. V6a introduced a mode collapse diagnosis; V6b softened that claim; V6 repeated it after an explicit evidence restriction. None of the supplied losses establishes image diversity. The selected V5 also made an unsupported GAN claim in the Part 1 evaluation.

The difficult input class contains proxy metrics without direct quality evidence. Clear boundaries improved packaging. Stronger instructions did not eliminate unsupported explanations in this run. Prompts cannot supply missing images or independent measurements. A3's final response satisfied all four JSON fields and still inferred limited image diversity from the supplied numerical training losses.

## Part 3 — LangChain Implementation

### Analysis (150 words)

All five LangChain responses contained Markdown fences and produced valid Pydantic objects. No repair error appeared during these five calls. The parser extracted the JSON before validation, so this result measures a different boundary from the raw string check in Part 1. It does not demonstrate improved compliance with the original output instruction.

The controlled example isolated custom field validation. Standard JSON parsing accepted a report containing four findings. The custom validator rejected that list, and OutputFixingParser invoked the model once with the original record and validation error. The repaired report contained three findings and passed validation.

Semantic weaknesses remained visible. C2 still described generator collapse from numerical losses. C3 omitted the final FID ranking reversal. Both reports passed the schema. LangChain made the distinction between parseable structure and supported interpretation concrete. Reliable reporting therefore requires checking claims against the experiment record in addition to validating field types and lengths.

