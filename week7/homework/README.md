# FOMC Statement RAG

This project examines monetary-policy question answering using ten official Federal Reserve statements from November 2023 through December 2024. The complete statement text is embedded in `notebook.ipynb`, including voting records and dated source identifiers.

## Method

MiniLM embeddings and FAISS index 41 chunks, each limited to 800 characters with 100-character overlap. LangChain connects retrieval to GPT-4o. A search plan resolves the question and memory into dates and search terms; each requested date selects up to three chunks. Answers use retrieved evidence, correct misleading premises, and cite statement IDs. Twenty tests cover positive, negative, and adversarial questions. The same six-turn workflow compares full history, summary compression, and slot tracking.

The notebook uses Colab GPU for embeddings and the Colab secret `OpenAI` for API access. Evaluation and memory comparison outputs are included.

## Key Findings

All 20 test answers were correct and met the two-line format. No Type A–D failure was observed in that suite. Recorded average retrieval, answer-quality, and faithfulness scores were 4.2, 5.0, and 5.0; four negative questions received low retrieval scores for unavailable information.

All three final memory answers preserved the requested meeting facts and the 100 bp total. Final input counts were 2181 tokens for full history, 1521 for summary compression, and 1553 for slots. Summary and slot outputs contained three extra-blank-line format deviations across the conversation. Content completeness and exact formatting require separate judgments. The recommendation favors summary compression for short research exchanges, with formatting validation and a full-history recovery path proposed for deployment.


