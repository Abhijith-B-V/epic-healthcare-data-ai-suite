// TypeScript source mirroring src/fhir.mjs (runnable demo uses Node ESM; no TS compiler required here).
export interface HumanName { family?: string; given?: string[] }
export interface Patient { resourceType: "Patient"; id: string; name: HumanName[]; birthDate: string; gender?: string; telecom?: {system:string;value:string}[] }
export interface FhirResource { resourceType: string; id: string; subject?: { reference: string }; [key:string]: unknown }
export type Role = "clinician" | "admin" | "auditor" | "patient";
export interface MatchResult { score: number; reasons: string[] }
export const ROLE_PERMISSIONS: Record<Role,string[]> = { clinician:["read","share"], admin:["read","share","audit"], auditor:["audit"], patient:["read-own"] };
export function canAccess(role: Role, action: string): boolean { return ROLE_PERMISSIONS[role]?.includes(action) ?? false; }
// Full matching/validation/share logic: see fhir.mjs, kept API-compatible for a React/TypeScript front end.
