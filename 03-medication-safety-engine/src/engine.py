import json,pathlib
RULES=json.loads((pathlib.Path(__file__).parents[1]/"data/rules.json").read_text())
def check(patient, prescription, rules=RULES):
    """patient: {allergies:[], medications:[{name,dose_mg}]}; prescription:{name,dose_mg}"""
    alerts=[]; drug=prescription["name"].lower(); current=[m["name"].lower() for m in patient.get("medications",[])]
    for allergy in patient.get("allergies",[]):
        group=rules["allergy_groups"].get(allergy.lower(),[allergy.lower()])
        if drug in group: alerts.append({"type":"allergy","severity":"high","message":f"{drug} conflicts with {allergy} allergy"})
    for a,b in rules["interactions"]:
        if (drug==a and b in current) or (drug==b and a in current): alerts.append({"type":"interaction","severity":"high","message":f"{drug} interacts with {b if drug==a else a}"})
    for cls,members in rules["therapy_classes"].items():
        if drug in members and any(m in members and m!=drug for m in current): alerts.append({"type":"duplicate-therapy","severity":"medium","message":f"duplicate {cls} therapy"})
    maxdose=rules["max_daily_mg"].get(drug)
    if maxdose and prescription.get("dose_mg",0)>maxdose: alerts.append({"type":"dosage","severity":"high","message":f"{drug} dose exceeds max {maxdose} mg/day"})
    order={"high":0,"medium":1,"low":2}; return sorted(alerts,key=lambda x:order[x["severity"]])
def seeded_cases():
    cases=[]
    unsafe=[({"allergies":["penicillin"],"medications":[]},{"name":"amoxicillin","dose_mg":500}),
      ({"allergies":[],"medications":[{"name":"warfarin"}]},{"name":"aspirin","dose_mg":325}),
      ({"allergies":[],"medications":[{"name":"lisinopril"}]},{"name":"enalapril","dose_mg":10}),
      ({"allergies":[],"medications":[]},{"name":"metformin","dose_mg":3000}),
      ({"allergies":["nsaid"],"medications":[]},{"name":"ibuprofen","dose_mg":400})]
    safe=[({"allergies":[],"medications":[{"name":"lisinopril"}]},{"name":"metformin","dose_mg":1000}),
      ({"allergies":["penicillin"],"medications":[]},{"name":"acetaminophen","dose_mg":1000}),
      ({"allergies":[],"medications":[{"name":"atorvastatin"}]},{"name":"lisinopril","dose_mg":10}),
      ({"allergies":[],"medications":[]},{"name":"ibuprofen","dose_mg":400}),
      ({"allergies":[],"medications":[{"name":"metformin"}]},{"name":"atorvastatin","dose_mg":20})]
    for i in range(4):
        for p,rx in unsafe: cases.append((p,rx,True))
        for p,rx in safe: cases.append((p,rx,False))
    return cases
def evaluate(cases=None):
    cases=cases or seeded_cases(); tp=fp=tn=fn=0; by_type={}
    for patient,rx,expected in cases:
        alerts=check(patient,rx); predicted=bool(alerts)
        for a in alerts: by_type[a["type"]]=by_type.get(a["type"],0)+1
        if predicted and expected: tp+=1
        elif predicted and not expected: fp+=1
        elif not predicted and not expected: tn+=1
        else: fn+=1
    precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0
    return {"cases":len(cases),"tp":tp,"fp":fp,"tn":tn,"fn":fn,"precision":round(precision,4),"recall":round(recall,4),"alerts_by_type":by_type}
