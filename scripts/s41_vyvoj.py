"""S41 vývoj, jen 2010-2019: stejné pravidlo jako S40 na jiných trzích, směr podle ekonomiky předem."""
import sys, pickle; S=sys.argv[1]; sys.path[:0]=['scripts']  # S = složka se surovými běhy refc_*.pkl ze scripts/s40_data.py
import numpy as np,pandas as pd,test_s40 as T
R={}
for i in range(4): q=pickle.load(open(f'{S}/refc_{i}.pkl','rb')); R|=q['res']; b=q['body']
if any(n<84 for _,n in R.values()): raise SystemExit('neúplné běhy')
def den(mesta,typ):
    j=[b.index(m) for m in mesta]; o={}
    for t,(a,n) in sorted(R.items()):
        F=(a[:,j]-273.15)*9/5+32; d=(F[0::2]+F[1::2])/2
        o[pd.Timestamp(t)]=(np.maximum(65-d,0) if typ=='zima' else d).mean(1)
    return pd.DataFrame(o).T
SEV=['NewYork','Boston','Philadelphia','Buffalo','Pittsburgh']; PAS=['DesMoines','SpringfieldIL','Omaha','Indianapolis','Columbus','Minneapolis']
u=pd.read_parquet('/mnt/project-files/data/s9/s9_upravene.parquet'); u=u[u.date<'2020-01-01']; P={}
for trh,m,typ,mes in (('HO',SEV,'zima',(10,11,12,1,2,3)),('ZC',PAS,'leto',(6,7,8)),('ZS',PAS,'leto',(6,7,8))):
    g=u[u.trh==trh].copy(); g.index=pd.to_datetime(g.date); v=T.revize(den(m,typ)); z=T.signal(v)
    z=z.where(z.index.month.isin(mes),0); w=T.pozice(z,g.r); h,c=T.vynos(w,g.r,g.roll.astype(float),.0006); a=w.shift(1).abs()>0
    h,c=h[a],c[a]; P[trh]=c; k=len(c)
    print(trh,'dní',k,'souběžná kor.',round(g.r[g.index.month.isin(mes)].corr(v.reindex(g.index)),3),'hrubé t',round(T.t(h),2),'čisté t',round(T.t(c),2),'Sharpe v sezoně čistě',round(T.sh(c),2),'poloviny',round(T.sh(c[:'2014']),2),round(T.sh(c['2015':]),2))
x=pd.DataFrame(P).reindex(pd.bdate_range('2010-08-01','2019-12-31')).fillna(0).sum(axis=1); print('součet 3 trhů, celý rok čistě',round(T.sh(x),2),'t',round(T.t(x),2))
