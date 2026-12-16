import json,pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from assistant import summarize,retrieve,sentences
DATA=json.loads((pathlib.Path(__file__).parents[1]/"data/synthetic-notes.json").read_text())
class T(unittest.TestCase):
    def test_summary_grounded(self):
        r=summarize(DATA["notes"][0]["text"],DATA["guidelines"]); self.assertTrue(r["checks"]["summary_sentences_from_source"]); self.assertTrue(r["checks"]["human_review_required"])
    def test_retrieval_diabetes_first(self): self.assertEqual(retrieve(DATA["notes"][0]["text"],DATA["guidelines"])[0]["id"],"guide-diabetes")
    def test_retrieval_pneumonia_first(self): self.assertEqual(retrieve(DATA["notes"][1]["text"],DATA["guidelines"])[0]["id"],"guide-pneumonia")
    def test_coding_suggestions(self):
        codes=[c["code"] for c in summarize(DATA["notes"][0]["text"],DATA["guidelines"])["coding_suggestions"]]; self.assertIn("E11",codes); self.assertIn("83036",codes)
    def test_sentence_split(self): self.assertGreaterEqual(len(sentences(DATA["notes"][0]["text"])),3)
if __name__=="__main__": unittest.main()
