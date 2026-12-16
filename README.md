# Healthcare Data & AI Projects

Hi, I'm Abhijith. I built these four projects to explore how data and AI can help in healthcare — sharing patient records more safely, summarizing clinical notes, catching medication issues, and predicting patient risk.

I mainly used Python, TypeScript, JavaScript, C#, and SQL, and I focused more on the data/AI side than cloud. Each project has a small demo and tests so it's easy to run and see how it works.

> **Note:** I used synthetic data for everything here. There's no real patient data, and these are portfolio projects, not production medical software.

## Projects

| # | Project | What it does | Runnable implementation |
|---|---|---|---|
| 1 | FHIR Patient Record Sharing Portal | FHIR Patient/Observation/MedicationRequest validation, patient matching/reconciliation, OAuth2-style role checks, consent gate, audit log, sharing Bundle | Node.js ESM (`src/fhir.mjs`) + TypeScript source (`src/fhir.ts`) + C# ASP.NET Core-style controller |
| 2 | AI Clinical Note Summarization & Coding Assistant | Extractive NLP summary, TF-IDF vector-search/RAG-style guideline retrieval with citations, ICD-10/CPT-concept suggestions, grounding checks, human-in-the-loop | Python stdlib |
| 3 | Medication Safety & Medical Error Prevention Engine | Allergy, interaction, duplicate-therapy, and dosage rules; severity-ranked alerts; seeded-case evaluation/analytics | Python engine + C# engine code + TypeScript UI types |
| 4 | Patient Risk Prediction & Care Analytics Platform | 2,400-row synthetic dataset, data-quality checks/imputation, logistic-regression ML, AUC/precision/recall, coefficients, Power BI-ready CSV + HTML dashboard | Python + pandas + NumPy |

## Architecture

```text
Synthetic data ──► validation / cleaning ──► domain logic ──► tested outputs
FHIR JSON            resource checks          matching/share    Bundle + audit log
Clinical notes       sentence split           TF-IDF retrieval  summary + citations + codes
Prescriptions        configurable rules       safety engine     severity alerts + analytics
Patient table        missing-value handling   logistic model    risk scores + dashboard CSV/HTML
```

## Run everything

```bash
python3 run_all.py
```

Individual demos/tests are listed in each project README. Requirements: Python 3.12 with pandas/NumPy, Node.js 24. No network, API keys, scikit-learn, FastAPI, or TensorFlow runtime is required for the runnable MVPs.

## A few notes on the stack

- **C# / ASP.NET Core:** controller and medication-engine C# files are included and structured for ASP.NET Core, but they were **not compiled or run in this environment because `dotnet` is unavailable**. The equivalent logic is tested in Node/Python.
- **TypeScript:** TypeScript source/types are included; runnable demos use Node ESM / Python so no TypeScript compiler install is required.
- **LLM/RAG:** Project 2 does **not** call a real LLM. It implements local extractive summarization plus TF-IDF retrieval (RAG-style grounding/citations) and exposes `summarize_with_llm()` as an explicit plug-in interface for an approved LLM.
- **PostgreSQL / Power BI / TensorFlow / scikit-learn:** Project 4 exports a Power BI-ready CSV and HTML dashboard; the model is NumPy logistic regression rather than scikit-learn/TensorFlow, chosen for reproducibility in this environment. PostgreSQL is represented in the FHIR/medication project design/stack, not as a running database server here.
- Rules, codes, guidelines, and patients are small synthetic examples, not comprehensive clinical knowledge bases.

## What I learned / talking points

- **Record sharing:** how patient matching scores name/DOB/phone/gender, why probable duplicates go to human review, and why sharing requires role + consent + treatment purpose + audit.
- **AI safety:** why extractive, citation-grounded summaries with human review are safer than unsupported generated text; how an approved LLM would plug in behind evaluation checks.
- **Medication safety:** configurable rules, severity ranking to reduce alert fatigue, and seeded-case precision/recall evaluation.
- **ML analytics:** synthetic data generation, missing-data handling, stratified split, AUC vs precision/recall trade-offs, coefficient interpretation, and dashboard-ready outputs.
- **Trade-offs:** lightweight reproducible stacks over fragile dependencies; clear separation between tested logic and code-present C#/TypeScript counterparts.

See `METRICS.md` for verified results and `RESUME_BULLETS.md` for truthful resume wording.
