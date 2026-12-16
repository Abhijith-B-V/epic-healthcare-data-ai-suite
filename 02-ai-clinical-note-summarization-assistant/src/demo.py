import json,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from assistant import summarize
data=json.loads((pathlib.Path(__file__).parents[1]/"data/synthetic-notes.json").read_text())
for n in data["notes"]:
    print("\n",n["id"]); print(json.dumps(summarize(n["text"],data["guidelines"]),indent=2))
