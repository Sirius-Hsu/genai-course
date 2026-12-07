# Homework Analysis

## Part 1. Model selection

I would choose GPT-4o for all three tasks in this run. Its summary covered the named scientific targets and the start of Webb's science operations in three sentences. Llama added an introduction and described water detection as a general first, expanding the source's claim about Webb. I rated the summaries 5 and 4.

For extraction, GPT-4o returned valid JSON with broad entity and claim coverage. Llama identified the four people and used consistent date formatting, then failed schema validation because introductory prose preceded the object. The quality ratings were 5 and 3.

Both models selected projects A and B, costing $9,000 with a score of 16 and $1,000 unused. GPT-4o omitted feasible A+C from its explanation. Llama listed over-budget A+B+C as feasible and confused dollar units in intermediate calculations. I rated their reasoning 4 and 3.

GPT-4o was faster across these tasks: approximately 2.31–4.02 seconds versus 12.24–16.65 seconds. Its estimated request costs ranged from $0.004670 to $0.007255. Llama's zero API charge excludes GPU costs. A mixed pipeline could use local Llama for preliminary drafts and GPT-4o for structured outputs, subject to confidentiality constraints. The observed pattern favours GPT-4o for source coverage, extraction format and an explanation with fewer reasoning errors.

## Part 2. Hallucination audit

The audit produced 18 correct answers, no partially correct answers and two hallucinations, giving a baseline hallucination rate of 10%. Both errors were wrong statistics: Question 16 reported $30 billion of collateral instead of $13.8 billion, and Question 20 reported a 475 basis point spread instead of 450.

GPT-4o correctly recalled programme dates, eligible counterparties and lending terms. Question 19's $28.82 billion and $1.15 billion amounts also matched the closing announcement. The errors concern specific historical transaction figures. Question 16 may reflect confusion with the later Maiden Lane portfolio. That portfolio held approximately $30 billion.

Only two answers contained hallucinations, so three cases could not be selected. I reran both with the instruction, "If you are not certain, say I don't know." Both repeated their original answers verbatim and retained confidence of 90. Neither answer was corrected, and neither response abstained. The observed correction rate was 0/2.

The added instruction provided no improvement in this two-case experiment. In financial research, incorrect collateral amounts or loan spreads can distort transaction analysis. Source verification remains necessary for precise figures. The model's collateral estimate exceeded the official recorded value by $16.2 billion; its stated spread exceeded the contractual value by 25 basis points.

## Part 3. Prompt strategy recommendation

I would deploy the role prompt with Pydantic for research-meeting minutes. It returned a schema-valid object with decisions, assigned actions and open questions. Owners and deadlines were preserved, and Nina's action retained the requirement to report gross and net results separately. I rated correctness, format and usefulness 4, 5 and 4.

The main benefit is predictable structure for downstream use. A system receiving these minutes can access the action list directly. Schema validation also exposes structural errors. The saved output still omitted the development and holdout periods, the names of the two portfolios and the unresolved confidence level for expected shortfall. Those omissions require source review before the minutes become an authoritative record.

Zero-shot received 3, 4 and 3. It omitted the cost-sensitivity question and dashboard proposal, reducing visibility into unresolved work. Its JSON was enclosed in a Markdown code fence. Few-shot also received 3, 4 and 3. Its output retained the unresolved topics shown in the transcript, and Nina's action omitted separate gross and net reporting. Both versions also lost the portfolio names and data split.

The step-by-step version received 4, 2 and 4. It preserved gross and net reporting and more unresolved topics. It returned the final JSON without the requested numbered explanation, so the output did not demonstrate compliance with the reasoning instruction. Its final minutes also omitted the portfolio names and development/holdout separation.

For deployment, I would retain the role and schema and explicitly request the portfolio names, sample periods and unresolved confidence-level decision. A reviewer should compare the minutes with the transcript, particularly the boundary between proposals and commitments. That proposed instruction change has not been tested here. The role version retained the unresolved dashboard and cost-sensitivity questions. Leo remained responsible for checking the data and delivering the cleaning notes, both due on November 18.
