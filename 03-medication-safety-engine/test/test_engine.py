import pathlib,sys,unittest; sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from engine import check,evaluate
class T(unittest.TestCase):
    def test_allergy(self): self.assertEqual(check({"allergies":["penicillin"],"medications":[]},{"name":"amoxicillin","dose_mg":500})[0]["type"],"allergy")
    def test_interaction(self): self.assertTrue(any(a["type"]=="interaction" for a in check({"allergies":[],"medications":[{"name":"warfarin"}]},{"name":"aspirin","dose_mg":325})))
    def test_duplicate(self): self.assertTrue(any(a["type"]=="duplicate-therapy" for a in check({"allergies":[],"medications":[{"name":"lisinopril"}]},{"name":"enalapril","dose_mg":10})))
    def test_dosage(self): self.assertTrue(any(a["type"]=="dosage" for a in check({"allergies":[],"medications":[]},{"name":"metformin","dose_mg":3000})))
    def test_safe_no_alert(self): self.assertEqual(check({"allergies":[],"medications":[{"name":"lisinopril"}]},{"name":"metformin","dose_mg":1000}),[])
    def test_seeded_metrics(self):
        m=evaluate(); self.assertEqual(m["cases"],40); self.assertGreaterEqual(m["precision"],0.9); self.assertGreaterEqual(m["recall"],0.9)
if __name__=="__main__": unittest.main()
