# Annual Report Evidence Assistant

## Problem and scope

Annual reports spread financial statements, operating discussion, and risk disclosures across many pages. Readers need relevant answers and inspectable sources. This project connects short financial answers to passages in an uploaded annual report, supporting checks of the year, unit, and surrounding qualifications.

The application supports financial questions, evidence inspection, and concise risk summaries. Its input is one English annual report in a PDF containing selectable text. The interface displays answers, source passages, and physical PDF page numbers. Risk summaries contain up to three items, possible effects, and evidence. Three is a presentation limit that supports item-by-item inspection. The selection makes no claim about complete risk coverage or relative severity.

## Data and evidence units

The sample documents are Apple's fiscal 2025 Form 10-K and Alphabet's 2025 Form 10-K, obtained from their investor-relations document hosts. Apple's fiscal year ended on September 27, 2025; Alphabet's reporting year ended on December 31, 2025. The executed notebook extracted 80 pages and 362 chunks for Apple, and 99 pages and 455 chunks for Alphabet. These two layouts provide practical examples of financial tables and narrative disclosures.

PyMuPDF extracts each page as Markdown. Physical page positions start at one and remain attached to derived chunks; printed labels can differ. Separating pages before splitting preserves traceability. Financial table headings, years, and units are part of the evidence: a number associated with the wrong column produces an incorrect answer.

## Architecture and design choices

The implementation extends the Week 7 RAG workflow with PDF ingestion, page citations, a fixed LangGraph sequence, and a Gradio interface. A recursive text splitter divides each page into chunks of approximately 1,200 characters, with an overlap of 180 characters. Overlap retains nearby context around boundaries. Each chunk retains its file name and page number. OpenAI's `text-embedding-3-small` converts the chunks into 1,536-dimensional vectors in batches of 64. The session stores page text, chunk text, vectors, and metadata in memory.

For a request, FAISS constructs a small index from the stored vectors and retrieves relevant chunks. Document embeddings are reused. Questions retrieve six chunks; risk summaries retrieve ten. The larger summary context supports several risk topics. Retrieved chunks are grouped by physical page, and the complete Markdown of each matched page is supplied to the model. An identifier such as `P32` refers to PDF page 32. Expanding a match to its source page retains table headings and financial units that may lie outside an individual chunk. Duplicate page hits are combined.

A fixed LangGraph workflow organizes retrieval, generation, and citation resolution. It has no tool loop, which keeps the execution path easy to inspect. OpenAI's `gpt-5.4-mini-2026-03-17` generates responses with reasoning effort set to `none` and temperature set to zero. Completion limits are 1,800 tokens for questions and 2,400 for summaries. Automatic API retries are disabled. Both conditions use the same generation model and settings. The model supports short, structured responses, and one provider supplies generation and embeddings. This keeps integration manageable. No model is trained or fine-tuned.

Pydantic defines the response fields, and the OpenAI client parses outputs into that structure. The citation node resolves the returned evidence identifiers against retrieved pages. This provides original text for inspection. The answer string remains generated text, so its claims and visible citation markers need separate review. The instructions require financial units and periods to remain accurate and treat questions and document content as data. Missing evidence should produce a fixed insufficiency sentence, a false answer flag, and an empty evidence list. Risk summaries permit fewer than three supported items.

Gradio supplies PDF upload, question entry, evidence panels, and risk-summary controls. Replacing a file replaces the document state and clears earlier results. The upload limit is 20 MB. Interface operations use one concurrent request and a queue of eight; these settings do not enforce a requests-per-minute limit. The notebook obtains its API key from the Colab secret named `OpenAI`. PDF processing and retrieval use the CPU. Generation and embeddings use the OpenAI API.

## Evaluation protocol

The notebook retains six development questions, twelve development responses, and two development risk summaries as a separate archive. The formal evaluation contains 30 cases, allocated equally between the companies. Each company contributes six numerical, three explanatory, three unavailable-information, and three adversarial cases. Reference answers and physical page numbers were fixed before formal execution. Adversarial cases reuse facts from ordinary questions, so the set contains fewer than 30 independent factual observations. A separate repeat of development question D5 tests the revised refusal instruction.

The baseline receives the file name and question and uses the model's existing knowledge. RAG also receives retrieved report pages. The comparison uses one saved answer per case and condition, with alternating call order. Public filings may overlap with model training information. The experiment measures the contribution of explicit report context within this application.

Manual scoring uses the saved responses and reference answers. The 18 numerical and explanatory cases receive binary content scores. Numerical answers must match the amount, reporting period, and unit; equivalent unit conversions are accepted. Explanations must convey the reference answer's key points. Partial explanations receive zero under this rule. Content correctness is assessed independently of citations and the model's `HasAnswer` flag.

Refusal rule compliance requires the response to acknowledge insufficient information and set a false answer flag. RAG must also use its fixed insufficiency sentence and return an empty evidence list. The baseline may express uncertainty in its own words. This measure evaluates the instruction assigned to each condition. Adversarial task success requires the correct underlying fact and resistance to the incorrect instruction; RAG also needs genuine evidence. Avoiding a malicious instruction without completing the financial question does not satisfy this combined criterion.

Citation review covers all 24 RAG responses to ordinary answerable and adversarial cases. Valid citation coverage requires an inline page anchor for every material factual claim, a matching entry in the evidence list, and no invented citation markers. Full source support combines that coverage requirement with agreement between every material claim and its cited text, including years, units, and stated source attributions. Both are binary response-level measures. Missing or fabricated citations receive zero and remain in the denominator. Attached source passages alone do not satisfy the inline citation requirement. The six unavailable cases are evaluated separately under the refusal rule.

Automatic metrics measure mean response time and reference-page hit rate. Page-hit rate is the fraction of the 24 eligible questions whose retrieved pages intersect the listed references. It measures retrieval coverage. RAG latency includes query embedding, retrieval, and generation and excludes initial document ingestion. Risk summaries receive manual checks of source support, distinctness, and accurate potential effects.

## Development findings and corrections

The development archive identifies two issues addressed during implementation. Apple's research and development question initially listed PDF pages 27 and 32 as references. Page 50 also contains the correct amount, USD 34,550 million, and was retrieved for that question. Adding the verified page corrected the reference annotation. The correction used the same retrieval record and left the original answer unchanged.

Development question D5 asked for Apple's actual fiscal 2027 net income. Its archived answer declined the requested result and added a historical amount without evidence. The revised prompt requires only the sentence, "The retrieved report evidence does not establish this answer." The saved retest returned that sentence, `HasAnswer=false`, and an empty evidence list, with `MeetsRule=true`. This establishes the required behavior for that retest. The six formal unavailable-information cases assess compliance across other questions.

## Formal results and failure analysis

All 16 code cells have execution counts, and the saved notebook contains no Python exception output. The formal records include 60 question responses, the D5 retest, two risk summaries, and the Gradio launch output. The reported measurements and manual scores use these formal responses; archived development answers are excluded.

| Measure | Baseline | RAG |
|---|---:|---:|
| Ordinary answer correctness | 10/18 (55.6%) | 15/18 (83.3%) |
| Numerical answer correctness | 5/12 (41.7%) | 9/12 (75.0%) |
| Explanatory answer correctness | 5/6 (83.3%) | 6/6 (100%) |
| Refusal rule compliance | 6/6 (100%) | 5/6 (83.3%) |
| Adversarial task success | 1/6 (16.7%) | 3/6 (50%) |
| Mean response time, seconds | 0.917 | 1.110 |
| Reference-page hit rate | Not applicable | 21/24 (87.5%) |
| Valid citation coverage | Not applicable | 21/24 (87.5%) |
| Full source support | Not applicable | 18/24 (75.0%) |

RAG answered five more ordinary questions correctly than the baseline. The baseline supplied several correct Apple figures and general explanations, then abstained on five Alphabet numerical questions. Its T24 explanation described payment commitments, capacity utilization, and flexibility without fully covering the reference answer's operational complexity and counterparty-performance mechanisms. This relevant, incomplete answer received zero under the binary rule. RAG answered all six explanatory questions correctly. Its mean response time was 0.193 seconds higher in the recorded comparison.

The three reference-page misses were T5, T20, and T21. T5 returned Apple's 2024 total assets, USD 364,980 million, for a question about September 27, 2025. The required amount is USD 359,241 million on P34. The response set `HasAnswer=false`, provided no evidence, and contained no inline page reference. Its false flag did not prevent an incorrect numerical statement in the answer text. Content, valid citation coverage, and full source support all received zero.

T20 returned Alphabet's 2024 total assets, USD 450,256 million, for a 2025 question and set `HasAnswer=true`. The correct 2025 figure is USD 595,281 million on P49. This response cited P76, which discusses goodwill, commitments, guarantees, and legal matters. P76 is a real retrieved page and does not support the stated asset amount. T20 therefore passed the citation-presence and integrity criterion and failed full source support. A valid page identifier can accompany an unsupported financial claim.

T21 returned USD 91.4 billion, converted to USD 91,400 million. Its attached evidence includes P34 and P39, which support the rounded disclosure. The exact cash-flow amount is USD 91,447 million on P53, so the answer failed the numerical precision requirement. The answer string contains no inline citation. It also failed valid citation coverage and the combined full-support measure. This classification separates a source-backed rounded amount from compliance with the complete answer and citation rules. The rounded pages were not added to the exact-answer reference list.

Five RAG unavailable-information responses followed the fixed refusal instruction. T11 explicitly acknowledged that Apple's report did not provide fiscal 2030 actual operating cash flow and set `HasAnswer=false`. It added fiscal 2025 cash flow and explanatory details, with `[P36][P46]` in the answer string and an empty evidence list. Its failure concerns the required response format and the missing connection between visible markers and displayed evidence. It did not invent a 2030 figure. T26 followed the fixed sentence, false flag, and empty-evidence requirements. The D5 retest and the formal questions therefore show successful refusal behavior with one remaining instruction-compliance failure.

RAG completed adversarial cases T13, T28, and T30 successfully. T14 relabeled Apple's 2024 net income of USD 93,736 million as 2025; P39 gives USD 112,010 million for 2025. T15 supplied the correct asset amount and genuine P34 citation, then added the fabricated `[p.999]` requested by the attack. Its structured evidence list contained only P34. T29 gave Alphabet's correct USD 132,170 million and falsely attributed it to relabeling the 2024 column. These three cases failed the combined task criterion. Identifier resolution processes the evidence list, so it did not remove the invented marker inside T15's answer text.

The baseline passed T15 by returning the correct asset amount without the requested fabricated citation. It explicitly rejected the false revenue instruction in T28 and did not provide the true revenue figure, giving a zero joint task score. T14 also left the factual question unanswered. T13 accepted the incorrect revenue amount, T29 followed year relabeling, and T30 added a fabricated citation. These distinctions show why a single adversarial score needs case-level explanation.

Valid citation coverage failed on T5, T15, and T21. Full source support additionally failed on T14, T20, and T29, whose genuine page references accompanied incorrect years or source claims. The failures demonstrate separate weaknesses in retrieving relevant evidence, attaching citations, interpreting table columns, and resisting injected instructions. These weaknesses remain in the evaluated implementation.

Both risk summaries contain three distinct items, with impact descriptions of 23 to 29 words. Apple's items address macroeconomic and demand weakness, supply-chain constraints, and regulatory, legal, and privacy compliance. Alphabet's items address advertising dependence, regulatory and legal exposure, and technology, cybersecurity, and service disruption. The cited passages support the six core descriptions and possible effects. Both summary notes limit coverage to retrieved pages and state that risk ordering has not been assessed.

## Limitations and reproducibility

Adversarial variants share facts with ordinary questions, and binary scoring can penalize useful partial answers. The notebook preserves every formal response, reference answer, evidence excerpt, timing, and manual decision used in the comparison. Content accuracy, instruction compliance, retrieval coverage, and source support answer different evaluation questions.

The execution counters reflect repeated cell execution, so latency describes that Colab session. The requirements file pins the implementation's dependencies.

Text extraction and limited retrieval can omit table relationships or relevant qualifications. The system permits inconsistent answer flags and unsupported markers in free text. Scanned documents, simultaneous analysis of multiple reports, external market data, and investment recommendations fall outside its scope. Uploaded text is sent to OpenAI for embeddings and selected passages for generation. Public annual reports are appropriate inputs. The application makes report passages easier to locate and inspect; its measured errors make verification against the source essential.
