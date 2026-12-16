# AI Clinical Note Summarization & Coding Assistant (MVP)

Local extractive NLP summarization, TF-IDF vector-search/RAG-style guideline retrieval with citations, ICD-10/CPT-concept coding suggestions, grounding checks, and human-in-the-loop flag. **No external LLM/API is used**; `summarize_with_llm()` is an explicit plug-in interface. Synthetic notes only; not clinical advice.

Run: `python3 src/demo.py` · Test: `python3 -m unittest discover -s test -v`
