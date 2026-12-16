// TypeScript counterpart types for a clinician-facing UI (runnable engine: engine.py).
export type Severity = "high" | "medium" | "low";
export interface MedicationAlert { type: "allergy"|"interaction"|"duplicate-therapy"|"dosage"; severity: Severity; message: string }
export interface Prescription { name: string; dose_mg: number }
export const severityRank: Record<Severity,number> = { high:0, medium:1, low:2 };
export function sortAlerts(alerts: MedicationAlert[]): MedicationAlert[] { return [...alerts].sort((a,b)=>severityRank[a.severity]-severityRank[b.severity]); }
