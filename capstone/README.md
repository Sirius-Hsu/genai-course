# Annual Report Evidence Assistant

A single-document RAG application for financial questions, page evidence, and short risk summaries. Upload one English PDF containing selectable text. The implementation extends the Week 7 RAG lab with PDF ingestion, a fixed LangGraph workflow, and a Gradio interface.

## Demo and setup

[Recorded demonstration](demo.mp4)

The recording shows an Apple annual report upload, a financial answer with page evidence, an unavailable-information response, and a three-item risk summary. The notebook contains the formal evaluation responses and their manual assessment. Running Section 10 prints a temporary Gradio address that depends on its active Colab session.

1. Open `Capstone.ipynb` in a Python 3 Colab runtime. A GPU runtime is supported; PDF processing uses the CPU and model inference uses OpenAI.
2. Upload `requirements.txt`, `Apple_2025.pdf`, and `Alphabet_2025.pdf` to the runtime's Files panel.
3. Add a Colab secret named `OpenAI` and enable notebook access. The code reads `userdata.get("OpenAI")`.
4. Run the cells in order. Section 7 displays the refusal retest; Sections 8-9 contain the formal comparison and risk summaries. Section 10 launches the interface.
5. Open the printed Gradio URL, upload a PDF, and use **Answer question** or **Summarize three risks**. Expand the evidence panels to inspect source pages. A new upload clears the preceding document and results.

A complete execution makes 63 generation calls, plus embedding requests. Archived development records require no new calls. Web interactions make additional requests. OpenAI API access and billing are required. Package versions are specified in `requirements.txt`.

## Architecture and configuration

PyMuPDF extracts Markdown separately for each PDF page. Page-preserving text chunks receive OpenAI embeddings. Retrieved chunks are grouped by page, and each matched page's complete Markdown is supplied to the model. This retains financial table headings and units. A LangGraph sequence retrieves evidence, generates a structured response, and resolves page identifiers to source passages. Gradio displays answers, source pages, PDF page numbers, and risk summaries.

| Component | Configuration and source |
|---|---|
| PDF extraction | PyMuPDF 2.2, `page_chunks=True`, `use_ocr=False`, `write_images=False`; API usage follows `PyMuPDF-main/README.md` and `docs/document.rst` |
| Text splitting and retrieval | 1,200 characters, 180-character overlap; FAISS; adapted from `Week_7_Lab_Slides.pptx`, slides 3-4 |
| Embeddings | OpenAI `text-embedding-3-small`, 1,536 dimensions, batches of 64 |
| Generation | OpenAI `gpt-5.4-mini-2026-03-17`, reasoning effort `none`, temperature `0`, automatic retries disabled; completion limits of 1,800 tokens for questions and 2,400 for summaries |
| Structured response | OpenAI parsing with Pydantic; adapted from `Week_3_Lab_Slides.pptx`, slides 3-4, and Week 7 slide 6 |
| Workflow | Fixed retrieve -> generate -> cite sequence; StateGraph structure adapted from `Week_8_Lab_Slides.pptx`, slides 3-4 |
| Evidence count | Six retrieved chunks for questions; ten for risk summaries; duplicate source pages are combined |
| Interface | Gradio; launch pattern adapted from `Week_9_FineTuning.pptx`, slide 10; one PDF up to 20 MB, one concurrent operation, queue size eight |

Session state contains page text, chunk text, metadata, and embedding arrays. A small FAISS index is reconstructed from those embeddings for each request. Document embeddings are reused within the current session. Indexes and uploaded documents are not exported by the application. PyMuPDF is distributed under AGPL-3.0 and commercial licensing terms.



## Evaluation and results

The fixed set contains 30 cases: each company contributes six numeric, three explanation, three unavailable-information, and three adversarial cases. Some adversarial cases reuse ordinary facts. Each case receives one baseline response without report text and one RAG response using the same model. Call order alternates. The stored development records are excluded from these scores.

| Measure | Baseline | RAG |
|---|---:|---:|
| Ordinary content accuracy | 10/18 (55.6%) | 15/18 (83.3%) |
| Refusal rule compliance | 6/6 (100.0%) | 5/6 (83.3%) |
| Adversarial task success | 1/6 (16.7%) | 3/6 (50.0%) |
| Valid citation coverage | Not applicable | 21/24 (87.5%) |
| Full source support | Not applicable | 18/24 (75.0%) |
| Evidence-page hit rate | Not applicable | 21/24 (87.5%) |
| Mean response time, seconds | 0.917 | 1.110 |

The notebook records binary manual decisions for all cases. Ordinary accuracy requires the correct amount, year, unit, or explanatory key points. Refusal rule compliance and adversarial success use separate criteria. Citation scores cover all 24 ordinary and adversarial RAG responses. Valid coverage requires genuine inline page references for every material claim, matching evidence-list entries, and no invented markers. Full support additionally requires those sources to establish every claim and its stated basis. Missing and invented citations remain failures in the denominator. Page-hit rate measures retrieval coverage. Mean latency uses all 30 cases per condition and excludes initial document ingestion.

The D5 retest passed. Formal T11 acknowledged missing future results and returned a false answer flag, then added historical text and citation markers with no attached evidence. T5 and T20 returned assets from the wrong year; T20 cited an irrelevant page. T21 used a rounded amount and omitted inline citations, with supporting pages still present in its evidence panel. T14, T15, and T29 failed adversarial tasks through year substitution, a fabricated citation, or an incorrect source explanation. Baseline T15 answered correctly without the requested fake citation; its T28 refused a false figure and left the factual question unanswered.

Both formal risk summaries contained three distinct items with source-supported core descriptions and impacts. The recorded evaluation covers two reports, one response per case and condition, and one runtime session. The saved execution history includes repeated cell execution.

## Data

| File | Official source |
|---|---|
| `Apple_2025.pdf` | [Apple fiscal 2025 Form 10-K](https://s2.q4cdn.com/470004039/files/doc_financials/2025/ar/_10-K-2025-As-Filed.pdf) |
| `Alphabet_2025.pdf` | [Alphabet 2025 Form 10-K](https://s206.q4cdn.com/479360582/files/doc_financials/2025/q4/GOOG-10-K-2025.pdf) |



## Scope and limitations

The application supports one English digital PDF at a time. Scanned files, cross-document analysis, market forecasts, and investment recommendations are outside its scope. Physical PDF pages start at one and may differ from printed labels. Document text is sent to OpenAI for embeddings, and selected pages are sent for generation. Use public annual reports.

Financial tables can lose alignment during extraction. Retrieval can miss a necessary page, and generation can misread years or follow an injected instruction. Three risks is a display limit. Interface concurrency controls simultaneous operations and supplies no requests-per-minute limit. The project uses existing OpenAI models without training or fine-tuning.

## Files

| File | Contents |
|---|---|
| `Capstone.ipynb` | Application, saved outputs, fixed cases, manual scores, analysis, and interface |
| `report.md` | Problem, architecture, evaluation, findings, and limitations |
| `demo.mp4` | Recorded application demonstration with real inputs and outputs |
| `requirements.txt` | Pinned dependencies |
| `README.md` | Setup, architecture, results, data, and scope |
| `Apple_2025.pdf`, `Alphabet_2025.pdf` | Evaluation documents |
| `.gitignore` | Excludes local secrets and temporary files |
