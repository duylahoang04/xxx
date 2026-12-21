"""Odhad času do projití FTMO 2-Step (bez časového limitu) pro S14f, s pojistkami R1+R2 a bez nich. Bootstrap bloků 20 dnů z OOS 2019–11/2025 (ODHAD, ne nový test). Spuštění: python3 scripts/cas_projiti_ftmo.py"""
import numpy as np, pandas as pd
from numba import njit
d=pd.read_csv('vysledky/s14f/s14_dny.csv',parse_dates=['den']).set_index('den')
d=d[d.index<'2025-12-01']
x=d.lev*d.ciste; xw=d.lev*np.minimum(d.worst,d.ciste)
IS=d.index<='2018-12-31'
@njit
def mc(r,rm,rh,rmh,akt,paths,blok,okno,seed,r2):
    np.random.seed(seed); nd=len(r); t=np.full(paths,-1); brk=0
    for p in range(paths):
        den=0;konec=False;ok=True
        for faze in range(2):
            cil=1.10 if faze==0 else 1.06; E=1.0;vrch=1.0;obch=0;hot=False
            while den<okno and not hot and not konec:
                st=np.random.randint(0,nd-blok)
                for j in range(blok):
                    i=st+j; pul=r2 and E<=vrch*0.97
                    a=rh[i] if pul else r[i]; m=rmh[i] if pul else rm[i]
                    if E*(1+m)<=E-0.03 or E*(1+m)<=0.90: konec=True;break
                    E*=1+a; vrch=max(vrch,E)
                    if akt[i]: obch+=1
                    den+=1
                    if E>=cil and obch>=4: hot=True;break
                    if den>=okno: break
            if not hot: ok=False;break
        if konec: brk+=1
        if ok: t[p]=den
    return t,brk/paths
def r1(a,m,L=0.015):
    hit=m<=-L; a=np.where(hit,-L-0.0002,a); m=np.where(hit,-L-0.0002,m); return a,m
oos=~IS
for vol in (0.004,0.005,0.0075):
    k=vol/x[IS].std()
    a,m=(k*x)[oos].values,(k*xw)[oos].values; ah,mh=a/2,m/2
    akt=(d.n>0)[oos].values
    for nm,(A,M,AH,MH,r2) in {"bez pojistek":(a,np.minimum(m,a),ah,np.minimum(mh,ah),False),
                              "R1+R2":(*r1(a,np.minimum(m,a)),*r1(ah,np.minimum(mh,ah)),True)}.items():
        t,b=mc(A,M,AH,MH,akt,20000,20,1260,1,r2)
        ok=t[t>0]
        print(f"vol {vol*100:.2f}%/den {nm}: projde do 5 let {len(ok)/len(t)*100:.0f} %, do 1 roku {np.mean((t>0)&(t<=252))*100:.0f} %, do 2 let {np.mean((t>0)&(t<=504))*100:.0f} %, medián {np.median(ok)/21:.0f} měsíců, porušení {b*100:.1f} %")
