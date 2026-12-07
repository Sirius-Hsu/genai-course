# Lab 6 Reflection

## Faithfulness pass rates and unsupported claims

Faithfulness passed for all five positive queries and all five negative queries: 100% in each group. Positive-answer correctness was 4/5. P2 returned “Not found” because its three retrieved chunks omitted the 305-patient sample size. The information remained available elsewhere in the index. All five negative queries correctly refused unsupported requests. A1 also refused the double-blind premise without recovering the open-label design evidence.

These results separate grounded behavior from useful retrieval. A faithful refusal can leave an answerable question unresolved. The controlled claim about 10,000 children received 1/5 and was withheld, demonstrating the gate's value against unsupported assertions.

## Error propagation across the four roles

The extraction and summary retained the reported numerical results. The summary compressed eligibility: it omitted the explicit previously untreated condition and changed “no sensitizing mutation” to “without EGFR mutations.” The Critic reported no factual contradiction and did not identify these changes. The generated summary also contained 144 words against the 150-word requirement.

The Critic identified missing randomization details, possible open-label bias, and missing stratification details. These concerns shaped the Recommender's proposed research priority on randomization and stratification. The sequence shows how an appraisal's emphasis can propagate into a recommendation. Missing details in an abstract establish reporting gaps; they do not establish defective trial methods.

The recommendation received a grounding score of 2. The final report copied it unchanged and received 5. The report evaluator had the full analysis state, and the recommendation evaluator lacked the preceding critique. This inconsistency limits confidence in automated scoring. The final gate released the report according to its final score.

## Scripted and autonomous ReAct

The scripted pipeline fixes the retrieval action and its order in advance. An autonomous agent chooses tools and decides when to stop from its observations. It can select an unsuitable tool or repeat actions, increasing cost and allowing errors to redirect the workflow.

## Connection to a retrieval-based answer engine

The `Retrieve` function filters by an explicitly named trial and uses `k=3` to select evidence within that trial. This illustrates a source-selection decision relevant to an answer engine such as Perplexity. Entity matching narrows the evidence pool; the chunk limit controls coverage and input length. P2 shows the remaining risk: selecting the correct source still leaves relevant evidence outside the prompt.
