"""Extractive clinical-note summarization + TF-IDF RAG-style retrieval.
Honest scope: no external LLM/API. An LLM can plug in behind summarize_with_llm()
later; this MVP is local, deterministic, and citation-grounded. Synthetic data only.
"""
import math, re
from collections import Counter
STOP=set("the a an and or of to in for with on at is was were are be patient plan reports".split())
CODING=[("diabetes",("E11","Type 2 diabetes mellitus concept")),("hypertension",("I10","Essential hypertension concept")),("pneumonia",("J18","Pneumonia concept")),("blood pressure",("99213","Office/outpatient visit concept")),("hba1c",("83036","HbA1c lab concept"))]
def tokens(text): return [t for t in re.findall(r"[a-z0-9]+",text.lower()) if t not in STOP and len(t)>2]
def sentences(text): return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if s.strip()]
def tfidf_vectors(docs):
    toks=[tokens(d) for d in docs]; df=Counter()
    for t in toks: df.update(set(t))
    vecs=[]
    for t in toks:
        c=Counter(t); v={}
        for term,n in c.items(): v[term]=(n/len(t))*(math.log((1+len(docs))/(1+df[term]))+1)
        vecs.append(v)
    return vecs
def cosine(a,b):
    dot=sum(a.get(k,0)*b.get(k,0) for k in a); na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return dot/(na*nb) if na and nb else 0.0
def retrieve(query, guidelines, top_k=2):
    docs=[query]+[g["text"]+" "+g["title"] for g in guidelines]; vecs=tfidf_vectors(docs)
    scored=sorted(({"id":g["id"],"title":g["title"],"score":round(cosine(vecs[0],vecs[i+1]),4)} for i,g in enumerate(guidelines)),key=lambda x:-x["score"])
    return [s for s in scored if s["score"]>0][:top_k]
def summarize(note, guidelines, max_sentences=2):
    sents=sentences(note); vecs=tfidf_vectors(sents+[note]); centroid=vecs[-1]
    ranked=sorted(range(len(sents)),key=lambda i:-cosine(vecs[i],centroid))[:max_sentences]
    chosen=[sents[i] for i in sorted(ranked)]
    low=note.lower(); codes=[]
    for kw,(code,label) in CODING:
        if kw in low and code not in [c["code"] for c in codes]: codes.append({"code":code,"label":label,"evidence_keyword":kw})
    citations=retrieve(note,guidelines)
    checks={"summary_sentences_from_source":all(s in note for s in chosen),"citation_count":len(citations),"human_review_required":True,"unsupported_claims":[]}
    return {"summary":chosen,"coding_suggestions":codes,"citations":citations,"checks":checks,"method":"extractive TF-IDF + retrieval (no external LLM)"}
def summarize_with_llm(note,guidelines): raise NotImplementedError("Plug an approved LLM here; MVP intentionally uses local extractive method.")
