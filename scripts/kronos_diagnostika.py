# diagnostika na datech PŘED testem (1-6/2024), testovací období se nepoužívá
import sys; import os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.environ['KRONOS']]
import numpy as np,pandas as pd,torch,kronos_volatilita as K
from model import Kronos,KronosPredictor,KronosTokenizer
M=os.environ['KRONOS_MODELY'];torch.set_num_threads(4)
d=K.nacti();d=d[(d.index>='2023-11-01')&(d.index<'2024-07-01')];t=K.dny(d)
b=d.resample('30min').agg({'o':'first','h':'max','l':'min','c':'last','v':'sum'}).dropna();b.columns=['open','high','low','close','volume']
D=[x for x in t.index if x>=pd.Timestamp('2024-01-05')][::3];H=13;V=276
lr=lambda c0,c:np.log((np.diff(np.log(np.r_[c0,c]))**2).sum())
for jm in('mini','small'):
    mod,tok,ctx,_=K.MODELY[jm];T=KronosTokenizer.from_pretrained(f'{M}/{tok}');p=KronosPredictor(Kronos.from_pretrained(f'{M}/{mod}'),T,device='cpu',max_context=ctx)
    xs=[b[b.index<x+pd.Timedelta(hours=9.5)].tail(V) for x in D]
    # jen zakódovat a dekódovat skutečnost
    e=[]
    for x in D:
        w=b[b.index<x+pd.Timedelta(hours=16)].tail(V+H).copy();w['a']=w.volume*w[['open','high','low','close']].mean(axis=1)
        a=w.values.astype('f4');m,s=a[:V].mean(0),a[:V].std(0)+1e-5
        with torch.no_grad():
            z=T.decode(T.encode(torch.tensor(np.clip((a-m)/s,-5,5))[None],half=True),half=True)[0].numpy()*s+m
        e.append((lr(a[V-1,3],a[V:,3]),lr(z[V-1,3],z[V:,3])))
    e=np.array(e);print(jm,'dní',len(D),'| zakódování: rozdíl lnRV',round((e[:,1]-e[:,0]).mean(),2),'korelace',round(np.corrcoef(e.T)[0,1],2),flush=True)
    n=8 if jm=='mini' else 4
    for tp,Tm in((.9,1.),(1.,1.)):
        torch.manual_seed(1);R=[]
        for i in range(0,len(D),4):
            X=[q for q in xs[i:i+4] for _ in range(n)];Y=[pd.Series(pd.date_range(x+pd.Timedelta(hours=9.5),periods=H,freq='30min')) for x in D[i:i+4] for _ in range(n)]
            r=p.predict_batch(X,[pd.Series(q.index) for q in X],Y,pred_len=H,T=Tm,top_p=tp,verbose=False)
            v=[lr(q.close.iloc[-1],k.close.values) for q,k in zip(X,r)];R+=list(np.array(v).reshape(-1,n).mean(1))
        R=np.array(R);print('  top_p',tp,'rozdíl lnRV',round((R-e[:,0]).mean(),2),'korelace',round(np.corrcoef(R,e[:,0])[0,1],2),flush=True)
