# Resume Bullets — Epic Healthcare Data & AI Suite

Truthful, past-tense bullets using only verified MVP results. Parent may remove “(In Progress)” for these projects, with the stack caveats at the end.

## FHIR Patient Record Sharing Portal — TypeScript, JavaScript, C#, ASP.NET Core, HL7 FHIR, OAuth2, REST APIs
- Built a FHIR record-sharing MVP validating Patient, Observation, and MedicationRequest resources, with patient matching/reconciliation that flagged a synthetic duplicate pair at a 1.000 match score for human review.
- Implemented OAuth2-style role checks, consent and treatment-purpose gates, and audit logging for record sharing; verified with 7 automated Node tests and a 3-entry sharing Bundle demo.

## AI Clinical Note Summarization & Coding Assistant — Python, NLP, TF-IDF Retrieval, RAG-Style Grounding, TypeScript
- Built a local clinical-note assistant using extractive NLP and TF-IDF vector-search retrieval to generate citation-grounded summaries and ICD-10/CPT-concept coding suggestions across 3 synthetic notes and 3 guideline documents.
- Added grounding and human-in-the-loop checks verifying every summary sentence came from the source note, with correct top-guideline retrieval for diabetes, pneumonia, and hypertension examples; covered by 5 automated tests.

## Medication Safety & Medical Error Prevention Engine — Python, C#, TypeScript, Rules Engine, Analytics
- Built a configurable medication-safety rules engine covering allergy, drug-interaction, duplicate-therapy, and dosage checks, returning severity-ranked alerts designed to reduce medical errors and alert fatigue.
- Evaluated the engine on 40 seeded synthetic cases (20 unsafe, 20 safe), achieving 1.000 precision and 1.000 recall on that seeded set, with alert analytics by type and 6 automated tests.

## Patient Risk Prediction & Care Analytics Platform — Python, SQL Concepts, Pandas, NumPy, Machine Learning, Power BI
- Built a patient-risk analytics pipeline on a 2,400-row synthetic dataset with data-quality checks, median imputation for 216 injected missing values, feature engineering, and a stratified 1,920/480 train-test split.
- Trained a NumPy logistic-regression model achieving 0.7603 AUC, 0.6508 precision, and 0.4713 recall on the synthetic test set; exported 480 scored rows as a Power BI-ready CSV plus an HTML risk dashboard.

## Stack caveats for resume accuracy

- C# ASP.NET Core controller/engine code is included in the repo but was **not compiled/run here** (`dotnet` unavailable); equivalent logic was tested in Node/Python. Candidate knows C# basics.
- TypeScript source/types are included; runnable demos use Node ESM/Python rather than a separate TypeScript compile step.
- Project 2 is **not** a production LLM system: it is local extractive NLP + TF-IDF RAG-style retrieval with an LLM plug-in interface. Avoid claiming deployed LLM, FastAPI production service, PostgreSQL production database, TensorFlow, or scikit-learn unless separately built/verified.
- All data, rules, codes, and guidelines are synthetic; do not claim clinical validation or real patient impact.
