"""Šance plánu „Střed“ a starého plánu do 6/12/24/36 měsíců, 1 a 2 pokusy (docs/plan-challenge.md). python3 scripts/plan_challenge_sance.py"""
import sys; sys.path.insert(0,'scripts')
import risk_challenge as R, numpy as np
r,w=R.slozky(["S14f"])["S14f"]
for nm,pr in (("stred",(.0075,.0075,1,0,.015)),("stara",R.S30)):
  for k,j in (("2010-19",slice(None,"2019")),("2020-26",slice("2020",None))):
    for m in (6,12,24,36):
      o=[]
      for s in (.86,.5,0.):
        for p in (1,2):
          x=R.mc(*R.posun(r[j].values,w[j].values,s),*pr,.0002,21*m,p,20000,41); o.append(f"{s}/{p}p {100*(x[:,0]>0).mean():.0f}% pok {x[:,1].mean():.2f}")
      print(nm,k,m,' | '.join(o),flush=True)
