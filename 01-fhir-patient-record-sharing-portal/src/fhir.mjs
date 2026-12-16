const REQUIRED={Patient:["resourceType","id","name","birthDate"],Observation:["resourceType","id","status","code","subject"],MedicationRequest:["resourceType","id","status","intent","medicationCodeableConcept","subject"]};
export function validateResource(r){
  const errors=[]; if(!r||typeof r!=="object") return {valid:false,errors:["resource must be an object"]};
  const req=REQUIRED[r.resourceType]; if(!req) return {valid:false,errors:[`unsupported resourceType: ${r.resourceType}`]};
  for(const f of req) if(r[f]===undefined||r[f]===null||r[f]==="") errors.push(`missing ${f}`);
  if(r.resourceType==="Patient"&&r.birthDate&&!/^\d{4}-\d{2}-\d{2}$/.test(r.birthDate)) errors.push("birthDate must be YYYY-MM-DD");
  return {valid:errors.length===0,errors};
}
const norm=s=>String(s||"").toLowerCase().replace(/[^a-z0-9 ]/g,"").trim();
function lev(a,b){const dp=Array.from({length:a.length+1},(_,i)=>[i,...Array(b.length).fill(0)]);for(let j=0;j<=b.length;j++)dp[0][j]=j;for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)dp[i][j]=Math.min(dp[i-1][j]+1,dp[i][j-1]+1,dp[i-1][j-1]+(a[i-1]===b[j-1]?0:1));return dp[a.length][b.length];}
const sim=(a,b)=>{a=norm(a);b=norm(b);if(!a||!b)return 0;return 1-lev(a,b)/Math.max(a.length,b.length);};
const fullName=p=>{const n=(p.name&&p.name[0])||{};return `${(n.given||[]).join(" ")} ${n.family||""}`.trim();};
const phone=p=>{const t=(p.telecom||[]).find(x=>x.system==="phone");return t?String(t.value).replace(/\D/g,""):"";};
export function matchScore(a,b){
  let score=0; const reasons=[];
  const ns=sim(fullName(a),fullName(b)); score+=0.45*ns; if(ns>0.85)reasons.push("similar name");
  if(a.birthDate&&a.birthDate===b.birthDate){score+=0.30;reasons.push("same birthDate");}
  if(phone(a)&&phone(a)===phone(b)){score+=0.20;reasons.push("same phone");}
  if(a.gender&&a.gender===b.gender){score+=0.05;reasons.push("same gender");}
  return {score:Math.round(score*1000)/1000,reasons};
}
export function reconcilePatients(patients,threshold=0.85){
  const pairs=[]; for(let i=0;i<patients.length;i++)for(let j=i+1;j<patients.length;j++){const m=matchScore(patients[i],patients[j]);if(m.score>=threshold)pairs.push({left:patients[i].id,right:patients[j].id,...m,decision:"probable-duplicate-review"});}
  return pairs;
}
export class AuditLog{constructor(){this.entries=[];}record(e){const entry={at:new Date().toISOString(),...e};this.entries.push(entry);return entry;}}
const ROLE_PERMISSIONS={clinician:["read","share"],admin:["read","share","audit"],auditor:["audit"],patient:["read-own"]};
export function canAccess(role,action){return (ROLE_PERMISSIONS[role]||[]).includes(action);}
export function shareRecord({patient,resources,requesterRole,purpose,consent,audit}){
  if(!canAccess(requesterRole,"share")){audit?.record({action:"share-denied",patientId:patient.id,role:requesterRole,reason:"role"});throw new Error("role not permitted to share records");}
  if(purpose!=="treatment")throw new Error("purpose must be treatment for this MVP");
  if(consent!==true)throw new Error("patient consent required");
  const v=validateResource(patient); if(!v.valid)throw new Error("invalid Patient: "+v.errors.join(", "));
  const included=resources.filter(r=>validateResource(r).valid&&r.subject?.reference===`Patient/${patient.id}`);
  audit?.record({action:"share",patientId:patient.id,role:requesterRole,purpose,resourceCount:included.length+1});
  return {resourceType:"Bundle",type:"collection",entry:[{resource:patient},...included.map(resource=>({resource}))]};
}
