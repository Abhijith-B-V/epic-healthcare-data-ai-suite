# Verified Metrics

All results below were produced by running the code in this repository on synthetic data. Command: `python3 run_all.py` (all demos and tests passed).

## Test totals

- Project 1 (Node test runner): **7/7 tests passed**
- Project 2 (Python unittest): **5/5 tests passed**
- Project 3 (Python unittest): **6/6 tests passed**
- Project 4 (Python unittest): **4/4 tests passed**
- **Total: 22/22 tests passed**

## 1. FHIR Patient Record Sharing Portal

- Synthetic dataset: 3 Patient resources, 2 Observations, 1 MedicationRequest.
- Validation: all 3 synthetic Patients valid; invalid-resource test correctly rejected.
- Patient matching: duplicate pair `p1` / `p1-dup` match score **1.000** (similar name, same birthDate, same phone, same gender); 1 probable-duplicate pair found for human review.
- Sharing demo: clinician + consent + treatment purpose produced a Bundle with **3 entries** (`Patient/p1`, `Observation/o1`, `MedicationRequest/m1`) and 1 audit-log share entry.
- Role checks verified: clinician can share; auditor cannot share; missing consent is rejected.

## 2. AI Clinical Note Summarization & Coding Assistant

- Synthetic dataset: 3 clinical notes, 3 guideline documents.
- Retrieval: correct top guideline for diabetes note (score **0.4399**), pneumonia note (**0.4632**), and hypertension note (**0.3002**).
- Grounding: for all 3 demo notes, every summary sentence came verbatim from the source note (`summary_sentences_from_source: true`), with 2 citations returned per note and `human_review_required: true`.
- Coding-concept examples: diabetes note suggested **E11**, **99213**, and **83036** concepts; pneumonia note suggested **J18**; hypertension note suggested **I10**.
- Method is local extractive TF-IDF + retrieval; **no external LLM was used**.

## 3. Medication Safety & Medical Error Prevention Engine

- Seeded synthetic evaluation: **40 cases** (20 unsafe, 20 safe).
- Confusion matrix: **TP 20, FP 0, TN 20, FN 0**.
- **Precision 1.000, recall 1.000** on this small seeded synthetic set (not a clinical performance claim).
- Alerts by type across evaluation: allergy 8, interaction 4, duplicate-therapy 4, dosage 4.

## 4. Patient Risk Prediction & Care Analytics Platform

- Synthetic dataset: **2,400 rows**, 9 features, deterministic seed.
- Data quality: injected missing values — BMI 72, systolic BP 48, lab abnormality score 96; duplicate rows 0; median imputation applied.
- Split: **1,920 train / 480 test** rows, stratified; test positive rate **36.25%**.
- Model: NumPy logistic regression (standardized features, L2 regularization).
- Test metrics at 0.50 threshold: **AUC 0.7603, precision 0.6508, recall 0.4713, accuracy 0.7167, F1 0.5467** (TP 82, FP 44, TN 262, FN 92).
- Largest standardized coefficients: age 0.5374, prior admissions 0.5082, comorbidity count 0.4318, lab abnormality score 0.3694.
- Outputs generated: `04-patient-risk-prediction-platform/outputs/dashboard.csv` (480 scored test rows, Power BI-ready), `dashboard.html`, and `metrics.json`.

## Not compiled / not run here

- C# / ASP.NET Core files: **code-present only**; `dotnet` was unavailable, so C# was not compiled or executed.
- TypeScript files: source/types included; runnable demos use Node ESM and Python, so TypeScript was not separately compiled.
- No PostgreSQL server, Power BI service, TensorFlow, scikit-learn, FastAPI server, or external LLM API was run.
