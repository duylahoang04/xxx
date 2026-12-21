"""Audit S14 vs. studie Zarattini, Aziz, Barbon 2024 (SFI 24-97, PDF alexandria.unisg.ch, str. 6-9, 12-14).
Diagnostika: původní logika vs. „cílová pozice“ (long jen nad max(UB,VWAP), short jen pod min(LB,VWAP), bez výstupu a
znovuvstupu ve stejné kontrole) + VWAP z HLC/3 vs. z close. Holdout >= 2025-12 se nečte (nacti() z test_s14). Výsledky: docs/audit-s14-vs-studie.md.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/xxx/scripts')
import test_s14_noise_area as S
D = S.matice(S.nacti())
orig = S.den_obchody
stat = dict(reentry=0, entry_below_vwap=0, entries=0)

def var(o,h,l,c,v,cr,sig,pc,zp,cfd, mode="orig", vw="hlc3"):
    O0=o[0]; ub=max(O0,pc)*(1+sig); lb=min(O0,pc)*(1-sig)
    tp=(h+l+c)/3 if vw=="hlc3" else c
    cv=np.cumsum(v); vwap=np.where(cv>0,np.cumsum(tp*v)/np.maximum(cv,1e-9),c)
    poz=0; vst=0.; vi=0; kh=0.; kn=0.; ob=[]
    def zav(ie,px):
        nonlocal poz,kh,kn
        g=(px/vst-1)*poz; cost=(2*S.TICKY+cfd)*S.TICK/cr[vi]; kh+=g; kn+=g-cost; ob.append((poz,g,g-cost)); poz=0
    for T in S.DEC:
        k=T-571; px=c[k]; ex=min(k+1+zp,389)
        if mode=="orig":
            vyst=False
            if poz==1 and px<max(ub[k],vwap[k]): zav(ex,o[ex]); vyst=1
            elif poz==-1 and px>min(lb[k],vwap[k]): zav(ex,o[ex]); vyst=-1
            if poz==0 and T<=930:
                if px>ub[k]:
                    stat['entries']+=1; stat['entry_below_vwap']+= px<vwap[k]; stat['reentry']+= vyst==1
                    poz=1; vst=o[ex]; vi=ex
                elif px<lb[k]:
                    stat['entries']+=1; stat['entry_below_vwap']+= px>vwap[k]; stat['reentry']+= vyst==-1
                    poz=-1; vst=o[ex]; vi=ex
        else:  # cílová pozice: long jen nad max(UB,VWAP), short jen pod min(LB,VWAP)
            cil = 1 if px>max(ub[k],vwap[k]) else (-1 if px<min(lb[k],vwap[k]) else 0)
            if T>930 and cil!=poz and cil!=0: cil=0
            if cil!=poz:
                if poz!=0: zav(ex,o[ex])
                if cil!=0: poz=cil; vst=o[ex]; vi=ex
    if poz!=0: zav(389,c[389])
    return kh,kn,min(0,kn),len(ob),ob

def run(**kw):
    S.den_obchody=lambda *a: var(*a,**kw)
    b,tr=S.beh(D); o=b[b.index>S.IS_END]; i=b[b.index<=S.IS_END]
    to=tr[tr.den>S.IS_END]
    return dict(IS=round(S.sharpe(i.lev*i.ciste),2), OOS_hrube=round(S.sharpe(o.lev*o.hrube),2),
                OOS_ciste=round(S.sharpe(o.lev*o.ciste),2), t=round(S.tstat(o.lev*o.ciste),2),
                obchodu_OOS=len(to), bp_ciste=round(to.ciste.mean()*1e4,2))
print("orig", run(mode="orig"), {k:v for k,v in stat.items()})
print("orig_closeVWAP", run(mode="orig", vw="close"))
print("cil", run(mode="cil"))
print("cil_closeVWAP", run(mode="cil", vw="close"))
