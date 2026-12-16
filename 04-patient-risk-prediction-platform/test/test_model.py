import pathlib,sys,unittest; sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from model import generate,clean,run_pipeline,auc
import numpy as np
class T(unittest.TestCase):
    def test_generate_size(self): self.assertEqual(len(generate()),2400)
    def test_clean_imputes(self):
        df,q=clean(generate()); self.assertEqual(int(df.isna().sum().sum()),0); self.assertGreater(sum(q["missing_by_column"].values()),0)
    def test_auc_perfect(self): self.assertEqual(auc(np.array([0,0,1,1]),np.array([.1,.2,.8,.9])),1.0)
    def test_pipeline_metrics(self):
        m=run_pipeline()["metrics"]; self.assertGreater(m["auc"],0.65); self.assertEqual(m["test_rows"],480)
if __name__=="__main__": unittest.main()
