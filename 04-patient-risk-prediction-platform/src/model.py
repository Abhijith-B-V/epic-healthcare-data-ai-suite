"""Synthetic patient-risk model: numpy logistic regression (no sklearn dependency)."""
import numpy as np, pandas as pd
FEATURES=["age","bmi","prior_admissions","comorbidity_count","medication_count","length_of_stay_days","missed_appointments","systolic_bp","lab_abnormality_score"]
def generate(n=2400,seed=42):
    rng=np.random.default_rng(seed)
    age=rng.normal(62,16,n).clip(18,95); bmi=rng.normal(29,6,n).clip(16,55)
    prior=rng.poisson(0.8,n).clip(0,6); comorb=rng.poisson(2.2,n).clip(0,8); meds=(comorb*2+rng.poisson(3,n)).clip(0,25)
    los=rng.gamma(2.2,2.0,n).clip(0.5,30); missed=rng.poisson(1.0,n).clip(0,8); bp=rng.normal(132,18,n).clip(85,210); lab=rng.normal(0,1,n).clip(-3,4)
    logit=-6.4+0.035*age+0.045*bmi+0.55*prior+0.28*comorb+0.06*meds+0.09*los+0.22*missed+0.012*(bp-120)+0.45*lab
    p=1/(1+np.exp(-logit)); y=(rng.random(n)<p).astype(int)
    df=pd.DataFrame({"age":age,"bmi":bmi,"prior_admissions":prior,"comorbidity_count":comorb,"medication_count":meds,"length_of_stay_days":los,"missed_appointments":missed,"systolic_bp":bp,"lab_abnormality_score":lab,"readmitted_30d":y})
    # inject missingness for data-quality handling
    for col,frac in [("bmi",0.03),("systolic_bp",0.02),("lab_abnormality_score",0.04)]:
        idx=rng.choice(n,size=int(n*frac),replace=False); df.loc[idx,col]=np.nan
    return df
def clean(df):
    report={"rows":len(df),"missing_by_column":{c:int(df[c].isna().sum()) for c in FEATURES},"duplicate_rows":int(df.duplicated().sum())}
    out=df.copy()
    for c in FEATURES: out[c]=out[c].fillna(out[c].median())
    return out,report
def split(df,seed=7):
    rng=np.random.default_rng(seed); idx=[]
    for label in [0,1]:
        pos=np.where(df["readmitted_30d"].values==label)[0]; rng.shuffle(pos); idx.append(pos)
    counts=[round(0.2*len(i)) for i in idx]; counts[0]+=round(0.2*len(df))-sum(counts); test=np.concatenate([i[:c] for i,c in zip(idx,counts)]); train=np.setdiff1d(np.arange(len(df)),test)
    return df.iloc[train].reset_index(drop=True),df.iloc[test].reset_index(drop=True)
def train_logistic(X,y,lr=0.15,iters=1200,l2=0.01):
    mu,sd=X.mean(0),X.std(0)+1e-9; Z=(X-mu)/sd; w=np.zeros(X.shape[1]); b=0.0
    for _ in range(iters):
        p=1/(1+np.exp(-(Z@w+b))); err=p-y; gw=Z.T@err/len(y)+l2*w; gb=err.mean(); w-=lr*gw; b-=lr*gb
    return {"w":w,"b":b,"mu":mu,"sd":sd}
def predict(model,X): return 1/(1+np.exp(-(((X-model["mu"])/model["sd"])@model["w"]+model["b"])))
def auc(y,scores):
    order=np.argsort(scores); ranks=np.empty(len(scores),float); ranks[order]=np.arange(1,len(scores)+1)
    # average ranks for ties (scores are continuous; simple handling is adequate here)
    pos=y==1; neg=~pos; return float((ranks[pos].sum()-pos.sum()*(pos.sum()+1)/2)/(pos.sum()*neg.sum()))
def metrics(y,scores,threshold=0.5):
    pred=(scores>=threshold).astype(int); tp=int(((pred==1)&(y==1)).sum()); fp=int(((pred==1)&(y==0)).sum()); tn=int(((pred==0)&(y==0)).sum()); fn=int(((pred==0)&(y==1)).sum())
    prec=tp/(tp+fp) if tp+fp else 0; rec=tp/(tp+fn) if tp+fn else 0; acc=(tp+tn)/len(y)
    return {"auc":round(auc(y,scores),4),"precision":round(prec,4),"recall":round(rec,4),"accuracy":round(acc,4),"f1":round(2*prec*rec/(prec+rec),4) if prec+rec else 0,"tp":tp,"fp":fp,"tn":tn,"fn":fn,"test_rows":int(len(y)),"positive_rate_test":round(float(y.mean()),4)}
def run_pipeline():
    raw=generate(); df,quality=clean(raw); train,test=split(df)
    model=train_logistic(train[FEATURES].values.astype(float),train["readmitted_30d"].values.astype(float))
    scores=predict(model,test[FEATURES].values.astype(float)); m=metrics(test["readmitted_30d"].values,scores)
    coefs=sorted(zip(FEATURES,model["w"]),key=lambda x:-abs(x[1]))
    return {"quality":quality,"train_rows":len(train),"metrics":m,"coefficients":[{"feature":f,"coefficient":round(float(c),4)} for f,c in coefs],"test_frame":test.assign(risk_score=np.round(scores,4))}
