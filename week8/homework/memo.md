# Failure Mode Diagnostic Memo

## Current Evaluation Results

The financial statement agent completed ten saved task runs using three tools and a fixed Apple and Microsoft corpus covering FY2023 and FY2024. Nine answers received full credit; H10 received partial credit. Strict task success was 90%, mean quality was 95%, and average step efficiency was 1.00 across H1–H8. One answer contained an unsupported verification claim. Counting distinct claims in final answers gave one unsupported claim among 26, a hallucination rate of 3.85%. H8 completed its financial lookup, tax calculation, and report note retrieval in three calls. Across H1–H8, observed calls matched the planned counts: one, one, two, one, three, four, four, and three. H9 required no tool call because the corpus boundary was already explicit.

## Two Production Failure Modes

Premature termination before source verification is the clearest observed risk. H10 converted Microsoft's net income into compatible units and calculated 35.96%, then described the margin as verified without retrieving financial statements. H10 used one calculation call and stopped before retrieving the financial record needed to support its verification claim. H10's answer omitted observation identifiers. In financial research, a correct formula can make an unsupported input look dependable. A second concern is tool argument hallucination involving scale, fiscal periods, or accounting definitions. H10 corrected the injected unit mismatch, so this failure was not observed. A production version could still confuse billions with millions or combine annual and quarterly values. Such mismatches would distort comparisons used in valuation, budgeting, and monitoring financial performance.

## Two Architectural Changes

First, add a verification node before the final response, following Week 8 Lecture slides 8–10 on conditional routing and completeness checks. It would require source observations for reported inputs and identify missing company, period, or unit fields. Unresolved cases would return for research within the existing limit or receive an explicit limitation. Second, preserve a structured link between every financial input, source record, calculation, and final claim. This extends the working memory pattern in Week 8 slide 5 and the faithfulness gate in Week 7 slide 9. The gate would distinguish successful arithmetic from verified financial evidence before releasing an answer.

## Proposed Additional Tool

I would add VerifyFinancialInputs, a tool that accepts company, fiscal year, metric names, values, and units. It would retrieve the corresponding published filing records, normalize units, compare each supplied amount with the original disclosure, and return source identifiers plus an explicit verification status. H10 motivates this addition: the calculator confirmed arithmetic without establishing that its inputs matched Microsoft's statements. The new tool would make that missing evidence explicit and support the proposed verification node. Unpublished periods would return an unavailable status.

## Deployment Recommendation

I recommend a limited pilot with human review. The course thresholds are met, and the saved traces make individual calculations inspectable. A reviewer should confirm source authenticity, fiscal periods, amount units, metric definitions, and support for each final claim. Statements labeled verified deserve special attention. The pilot should initially cover historical comparisons and clearly identify the corpus boundary. Before broader use, evaluate additional companies, reporting periods, misleading inputs, missing disclosures, and repeated runs. Track unsupported verification claims separately from numerical mistakes.
