import subprocess,sys,pathlib
ROOT=pathlib.Path(__file__).parent
cmds=[["node","--test","01-fhir-patient-record-sharing-portal/test/fhir.test.mjs"],["node","01-fhir-patient-record-sharing-portal/src/demo.mjs"],
["python3","-m","unittest","discover","-s","02-ai-clinical-note-summarization-assistant/test","-v"],["python3","02-ai-clinical-note-summarization-assistant/src/demo.py"],
["python3","-m","unittest","discover","-s","03-medication-safety-engine/test","-v"],["python3","03-medication-safety-engine/src/demo.py"],
["python3","-m","unittest","discover","-s","04-patient-risk-prediction-platform/test","-v"],["python3","04-patient-risk-prediction-platform/src/demo.py"]]
for c in cmds:
    print("\n$"," ".join(c),flush=True); subprocess.run(c,cwd=ROOT,check=True)
print("\nALL DEMOS AND TESTS PASSED")
