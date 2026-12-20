"""Rychlá kontrola: dá se předpovědět Kaufmanův efficiency ratio NQ (RTH, 5m) na další den? Holdout >= 2025-12-01 se nečte."""
import numpy as np, pandas as pd
q = pd.read_parquet("/mnt/project-files/data/nq_1m_2010-2026_adj.parquet", columns=["c","kontrakt"])
q.index = q.index.tz_convert("America/New_York"); q = q[q.index < "2025-12-01"]
t = q.index.hour*60+q.index.minute; q = q[(t>=570)&(t<960)]
b = q.c.resample("5min", label="right", closed="right").last().dropna()
k = q.kontrakt.resample("5min", label="right", closed="right").last().reindex(b.index)
d = pd.DataFrame({"c":b,"k":k}); d["den"]=d.index.normalize()
g = d.groupby("den")
S = pd.DataFrame({"net":g.c.last()-g.c.first(), "path":g.c.apply(lambda x: x.diff().abs().sum()), "nk":g.k.nunique(), "n":g.c.size(),
                  "rv":g.c.apply(lambda x: np.log(x).diff().std()*np.sqrt(len(x))), "close":g.c.last(),
                  "vr":g.c.apply(lambda x: np.log(x).diff(6).var()/(6*np.log(x).diff().var()) if len(x)>20 else np.nan)})
S = S[(S.nk==1)&(S.n>=70)]; S["er"]=S.net.abs()/S.path
er=S.er; f=pd.DataFrame(index=S.index)
f["er0"]=er; f["er1"]=er.shift(1); f["er2"]=er.shift(2); f["er5"]=er.rolling(5).mean(); f["er10"]=er.rolling(10).mean(); f["er20"]=er.rolling(20).mean()
f["rv"]=S.rv; f["drv"]=S.rv/S.rv.rolling(20).mean(); f["vr"]=S.vr; f["d50"]=S.close/S.close.rolling(50).mean()-1
med=er.rolling(252).median(); chop=(er<med).astype(float)
f["chop5"]=chop.rolling(5).mean(); f["chop10"]=chop.rolling(10).mean()
y=(er.shift(-1)>med).astype(float); y[er.shift(-1).isna()|med.isna()]=np.nan
D=f.assign(y=y,ern=er.shift(-1)).dropna()
print("dní",len(D), "autokorelace ER lag1", round(er.autocorr(1),3), "lag5", round(er.autocorr(5),3))
print("Spearman er0→ER zítra", round(D.er0.corr(D.ern),3), " rv→ER zítra", round(D.rv.corr(D.ern),3))
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
X=D.drop(columns=["y","ern"]); IS=D.index<"2020-01-01"
mu,sd=X[IS].mean(),X[IS].std(); Z=(X-mu)/sd
m=LogisticRegression(C=1.0,max_iter=1000).fit(Z[IS],D.y[IS])
for nm,msk in [("IS 2010-19",IS),("OOS 2020-25/11",~IS)]:
    p=m.predict_proba(Z[msk])[:,1]; print(nm,"AUC",round(roc_auc_score(D.y[msk],p),3),"n",msk.sum())
# smysl pro obchod: NQ RTH absolutní pohyb (trendový potenciál) podle tercilu predikce OOS
p=pd.Series(m.predict_proba(Z[~IS])[:,1],index=D.index[~IS]); nx=S.net.shift(-1).abs()/S.close
for lab,msk in [("dolní třetina p",p<p.quantile(1/3)),("horní třetina p",p>p.quantile(2/3))]:
    i=p.index[msk]; print(lab,"ER zítra průměr",round(D.ern[i].mean(),3),"|pohyb| zítra bp",round(nx[i].mean()*1e4,1))
print("váhy",dict(zip(X.columns,np.round(m.coef_[0],3))))
