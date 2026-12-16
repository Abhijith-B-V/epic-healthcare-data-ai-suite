import json,pathlib,sys; sys.path.insert(0,str(pathlib.Path(__file__).parent))
from engine import check,evaluate
print("Example alerts:",json.dumps(check({"allergies":["penicillin"],"medications":[{"name":"warfarin"}]},{"name":"amoxicillin","dose_mg":500}),indent=2))
print("Seeded evaluation:",json.dumps(evaluate(),indent=2))
