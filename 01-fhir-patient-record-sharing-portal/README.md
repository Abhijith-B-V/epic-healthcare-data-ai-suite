# FHIR Patient Record Sharing Portal (MVP)

Synthetic FHIR Patient/Observation/MedicationRequest resources, validation, patient matching/reconciliation, OAuth2-style role checks, consent + treatment-purpose gate, audit log, and record-sharing Bundle creation.

Run: `node src/demo.mjs` · Test: `node --test test/`

TypeScript source is in `src/fhir.ts`; runnable logic is Node ESM in `src/fhir.mjs`. C# ASP.NET Core-style controller is in `csharp/` and is **code-present but not compiled here** because `dotnet` is unavailable in this environment. Synthetic data only; not for clinical use.
