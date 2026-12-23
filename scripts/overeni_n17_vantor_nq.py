"""Ověření N17 (TikTok @vantor.quant): jeho „NQ VWAP OPEN“, pravidla přečtená z obrazovek bota a dopočítaná z jeho záznamu 10/2025.
V 9:35 NY 1 obchod: poslední cena nad VWAP seance (od 18:00) = long, pod = short. Stop 0,25 × průměrné rozpětí dne (RTH, 14 dní), cíl 1 × rozpětí,
po zisku 1R stop na vstup, konec 15:55. Shoda: vstup, stop, cíl i VWAP 29. 10. 2025 na desetinu bodu; 2026 bez nákladů +11,8 tis. USD, on uvádí +10,9 tis.
Není předregistrováno, jen první pohled na už viděná data. Použití: python3 scripts/overeni_n17_vantor_nq.py 2019-01-01 2021-01-01"""
import sys

import numpy as np
import pandas as pd

NY='America/New_York'
def nacti(od,do):
    d=pd.read_parquet('/mnt/project-files/data/nq_1m_2010-2026_adj.parquet',filters=[('ts_event','>=',pd.Timestamp(od,tz='UTC')),('ts_event','<',pd.Timestamp(do,tz='UTC'))])
    if 'ts_event' in d:d=d.set_index('ts_event')
    x=d.tz_convert(NY).copy();f=x.c_raw/x.c
    for k in 'ohlc':x[k]=x[k]*f
    return x
def dny(x):
    loc=x.index.tz_localize(None);S=(loc+pd.Timedelta(hours=6)).normalize();m=np.asarray(loc.hour*60+loc.minute)
    pv=(x.c*x.v).groupby(S).cumsum();vv=x.v.groupby(S).cumsum();vw=(pv/vv).values
    rth=(m>=570)&(m<960);R=x[rth];g=R.groupby(S[rth]);rng=(g.h.max()-g.l.min());adr=rng.rolling(14).mean().shift(1)
    out={}
    ix=np.flatnonzero(rth);Sr=S[rth]
    for day,idx in pd.Series(ix).groupby(np.asarray(Sr)):
        i=idx.values
        if len(i)<200 or m[i[0]]!=570 or not np.isfinite(adr.get(day,np.nan)):continue
        out[day]=dict(o=x.o.values[i],h=x.h.values[i],l=x.l.values[i],c=x.c.values[i],vw=vw[i],m=m[i]-570,adr=adr[day])
    return out
def den(D, k=.25, kt=1.0, be=1.0):
    o,h,l,c,vw,m,A=(D[z] for z in('o','h','l','c','vw','m','adr'));j=np.searchsorted(m,5)
    if j>=len(m):return None
    d=1 if c[j-1]>vw[j-1] else -1
    e=o[j];st=k*A;tg=kt*A;sl=e-d*st;T=np.searchsorted(m,385);T=min(T,len(m)-1)
    for q in range(j,T+1):
        if q==T:return d,d*(o[q]-e),'cas'
        a=l[q] if d>0 else h[q];b=h[q] if d>0 else l[q]
        if d*(a-sl)<=0:return d,d*((sl if d*(o[q]-sl)>0 else o[q])-e),'stop'
        if d*(b-e)>=tg:return d,tg,'cil'
        if be and d*(b-e)>=be*st:sl=max(sl,e) if d>0 else min(sl,e)

if __name__ == "__main__":
    od, do = sys.argv[1:3]
    D = {k: v for k, v in dny(nacti(pd.Timestamp(od) - pd.Timedelta(days=35), do)).items() if str(k)[:10] >= od}
    r = pd.DataFrame([(k, *den(v), v["adr"]) for k, v in D.items()], columns=["den", "smer", "body", "duvod", "adr"]).set_index("den")
    for nazev, nak in (("hrubě", 0), ("futures MNQ 1,21 b", 1.21), ("FTMO 1,95 b", 1.95)):
        q = (r.body - nak) / r.adr
        print(nazev, "Sharpe", round(q.mean() / q.std() * 252**.5, 2), "| 2 MNQ USD", round(((r.body - nak) * 4).sum()), "| dní", len(q))
