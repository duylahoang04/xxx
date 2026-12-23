# nezávislý přepis: jen hrubý výnos S14f pravidel, bez kódu projektu (kromě načtení zipů)
import sys; sys.path.insert(0,'scripts'); import data_histdata_ropa as D,numpy as np,pandas as pd
d=pd.concat([D.nacti(sys.argv[1],'wtiusd','2018-10-01','2023-11-30'),D.nacti(sys.argv[1],'bcousd','2023-12-01','2026-11-30')]) if sys.argv[2]=='o' else D.nacti(sys.argv[1],'wtiusd','2010-11-15','2018-12-31')
d.index=d.index.tz_convert('America/New_York'); m=d.index.hour*60+d.index.minute; d=d[(m>=570)&(m<960)&(d.index.dayofweek<5)]; d['m']=d.index.hour*60+d.index.minute-570; H=[];pc=None;R=[]
for day,g in d.groupby(d.index.normalize()):
    if len(g)<351: continue
    g=g.set_index('m').reindex(range(390)); c=g.c.ffill().bfill().values; o=g.o.fillna(g.c.ffill()).bfill().values; tp=((g.h+g.l+g.c)/3).ffill().bfill().values; v=np.cumsum(tp)/np.arange(1,391)
    if len(H)>=14 and o[0]>10 and abs(o[0]/pc-1)<.25:
        s=np.mean(H[-14:],0); u=max(o[0],pc)*(1+s); l=min(o[0],pc)*(1-s); p=0;x=0;e=0
        for k in range(29,389,30):
            t=1 if c[k]>max(u[k],v[k]) else -1 if c[k]<min(l[k],v[k]) else 0
            if t!=p:
                if p: x+=p*(o[k+1]/e-1)
                p=t;e=o[k+1]
        if p: x+=p*(c[389]/e-1)
        R.append((day,x))
    H.append(abs(c/o[0]-1)); pc=c[389]
r=pd.Series(dict(R)); print(sys.argv[2],len(r),'hrubě bp/den',round(r.mean()*1e4,2),'Sharpe bez velikosti',round(r.mean()/r.std()*252**.5,2))
