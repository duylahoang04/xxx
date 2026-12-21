import sys,subprocess,numpy as np,pandas as pd
sys.path.insert(0,'../../scripts')
import ftmo_soulad_s14f as fs
import test_s14_noise_area as S
m=S.nacti(); x=m[m.den>='2018-10-01']
np.c_[x.index.as_unit('s').asi8.astype(float),x.o,x.h,x.l,x.c].astype('<f8').tofile('bars.bin')
subprocess.run(['./t'],check=True)
out=pd.read_csv('out.csv',header=None); out[0]=pd.to_datetime(out[0].str.replace('.','-')); out=out.set_index(0)
dny,O,H,L,C,V,CR,KON=S.matice(m); rel=abs(C/O[:,:1]-1); ret=C[1:,-1]/C[:-1,-1]-1
ok=n=0; full=0; days=0; lev=[]; bad=[]; ld=[]
for i in range(15,len(dny)):
    if dny[i] not in out.index: continue
    s=rel[i-14:i].mean(0); pc=C[i-1,-1]; o=O[i,0]; ub=max(o,pc)*(1+s); lb=min(o,pc)*(1-s)
    tp=(H[i]+L[i]+C[i])/3; vw=np.cumsum(tp)/np.arange(1,391); zak,ft=fs.zakaz_dne(dny[i].date())
    if ft: zak=zak-{810,840}   # indikator ma FOMC jen pro 2027
    p=0; r=[]
    for T in S.DEC:
        k=T-571; c=C[i,k]; g=1 if c>max(ub[k],vw[k]) else -1 if c<min(lb[k],vw[k]) else 0
        if T in zak and g!=p: g=0
        p=g; r.append(p)
    a=out.loc[dny[i]].values; e=(a[1:]==np.array(r)); ok+=e.sum(); n+=12; days+=1; full+=e.all()
    sd=np.std(ret[i-15:i-1],ddof=1); q=abs(a[0]-min(4,.02/sd)); lev.append(q)
    if q>1e-3: ld.append(str(dny[i].date()))
    if not e.all(): bad.append(str(dny[i].date()))
print('dny',days,'rozhodnuti',ok,'/',n,'cele dny',full,'max rozdil paky',max(lev),'dny s rozdilem paky',len(ld),ld[:12]); print(bad[:20])
b=[d for d in dny[dny>='2019-01-25'] if d not in out.index]; print('chybi v indikatoru',len(b),[str(x.date()) for x in b][:60])
