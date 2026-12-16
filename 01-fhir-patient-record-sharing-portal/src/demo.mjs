import fs from "node:fs"; import {validateResource,reconcilePatients,shareRecord,AuditLog} from "./fhir.mjs";
const data=JSON.parse(fs.readFileSync(new URL("../data/synthetic-fhir.json",import.meta.url)));
const audit=new AuditLog();
console.log("Validation:",data.patients.map(p=>({id:p.id,...validateResource(p)})));
console.log("Probable duplicates:",reconcilePatients(data.patients));
const bundle=shareRecord({patient:data.patients[0],resources:data.resources,requesterRole:"clinician",purpose:"treatment",consent:true,audit});
console.log("Shared bundle entries:",bundle.entry.map(e=>`${e.resource.resourceType}/${e.resource.id}`));
console.log("Audit:",audit.entries);
