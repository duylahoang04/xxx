"""Rodina F: pásmo šumu a průlom první pětiminutovky na jednotlivých akciích. Argumenty: rok_od rok_do [f = akcie FTMO] ; výstup f_dny_{rok}.pq (po akcii a dni)"""
import sys, glob, warnings, numpy as np, pandas as pd, pyarrow.parquet as pq
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'/home/user/xxx/scripts'); import motor_s30 as M
warnings.filterwarnings('ignore'); D0='/tmp/claude-0/s33/'; ft=len(sys.argv)>3; N=390
def nacti(y):
    o=[]
    for p in sorted(glob.glob(D0+f'hf2/{"f" if ft else "s"}{y}_*.parquet')):
        t=pq.read_table(p,read_dictionary=['ticker']).to_pandas(); lo=t.timestamp.dt.tz_convert('America/New_York'); t['m']=(lo.dt.hour*60+lo.dt.minute-570).astype('int16'); t['den']=lo.dt.normalize().dt.tz_localize(None); o.append(t.drop(columns='timestamp').assign(ticker=t.ticker.astype(str)))
    d=pd.concat(o); T,it=np.unique(d.ticker.values.astype(str),return_inverse=True); U,iu=np.unique(d.den.values,return_inverse=True); A={}
    for k,c in (('O','open'),('H','high'),('L','low'),('C','close'),('V','volume')):
        a=np.full((len(T),len(U),N),np.nan,'f4'); a[it,iu,d.m.values]=d[c].values; A[k]=a
    return T,pd.DatetimeIndex(U),A
def rok(y):
    T,U,A=nacti(y); s=list(T).index('SPY'); ok=(~np.isnan(A['C'][s])).sum(1)>=.97*N; U=U[ok]; A={k:v[:,ok].astype('f8') for k,v in A.items()}
    TR=~np.isnan(A['C']); ff=np.maximum.accumulate(np.where(TR,np.arange(N),-1),2); prv=np.where(TR.any(2),TR.argmax(2),N-1); ff=np.where(ff<0,prv[...,None],ff); C=np.take_along_axis(A['C'],ff,2)
    for k in 'OHL': A[k]=np.where(TR,A[k],C)
    V=np.where(TR,A['V'],0.0); O,H,L=A['O'],A['H'],A['L']; dec=np.arange(30,N-29,30); nd=len(U); nic=np.full(nd,10**6); nc=np.full(nd,-1); R=[]
    def sd(c):
        r=np.r_[np.nan,c[1:]/c[:-1]-1]; r[np.abs(r)>.25]=np.nan; return pd.Series(r).rolling(14,min_periods=12).std().shift(1).values
    def pas(o,h,l,c,v,tr,PC,dobre):
        rel=np.abs(c/o[:,:1]-1); rel[~dobre]=np.nan; S=pd.DataFrame(rel).rolling(14,min_periods=12).mean().shift(1).values; tp=(h+l+c)/3; cv=v.cumsum(1); W=np.where(cv>0,(tp*v).cumsum(1)/np.maximum(cv,1e-9),c)
        pc=np.where(dobre,PC,np.nan); return M.hlasy(c,o[:,0].copy(),pc,S,W,tr,1.0,dec,nic,nc,nic,nc).astype(float)
    def zisk(P,o,c): dx=np.c_[o[:,1:],c[:,-1:]]-o; return (P*dx).sum(1)/o[:,0], np.abs(np.diff(np.c_[np.zeros(nd),P,np.zeros(nd)],axis=1)).sum(1)
    os_,cs=O[s],C[s]; zs=dict(den=U,y=y)
    for i,t in enumerate(T):
        o,h,l,c,v,tr=O[i],H[i],L[i],C[i],V[i],TR[i]; PC=np.r_[np.nan,c[:-1,-1]]; gap=o[:,0]/PC-1; dobre=(tr.sum(1)>=.8*N)&(prv[i]<=2)&(np.abs(gap)<=.25)&(o[:,0]>3)
        s14=sd(c[:,-1]); P=pas(o,h,l,c,v,tr,PC,dobre); g1,t1=zisk(P,o,c)
        ro,rc=o/os_,c/cs; P2=pas(ro,(h+l+c)/3/cs,(h+l+c)/3/cs,(h+l+c)/3/cs*0+rc,v,tr,np.r_[np.nan,rc[:-1,-1]],dobre); a2,t2=zisk(P2,o,c); b2,_=zisk(P2,os_,cs); s14r=sd(rc[:,-1])
        q=lambda n:(lambda x:x/pd.Series(np.where(dobre,x,np.nan)).rolling(14,min_periods=12).mean().shift(1).values)(v[:,:n].sum(1)); v30,v5=q(30),q(5)
        pcx=np.where(np.isnan(PC),o[:,0],PC); tr_=np.maximum(h.max(1),pcx)-np.minimum(l.min(1),pcx); tr_[np.abs(gap)>.25]=np.nan; atr=pd.Series(tr_/pcx).rolling(14,min_periods=12).mean().shift(1).values*pcx
        sm=np.sign(c[:,4]-o[:,0]); e=o[:,5]; st=e-sm*.1*atr; hit=np.where(sm[:,None]>0,l[:,5:]<=st[:,None],h[:,5:]>=st[:,None]); j=np.where(hit.any(1),hit.argmax(1),-1)
        ex=np.where(j>=0,np.where(sm>0,np.minimum(st,o[np.arange(nd),5+np.maximum(j,0)]),np.maximum(st,o[np.arange(nd),5+np.maximum(j,0)])),c[:,-1]); g5=sm*(ex/e-1)
        R.append(pd.DataFrame(dict(den=U,t=t,ok=dobre,s14=s14,s14r=s14r,g1=g1,t1=t1,g2=a2-b2,t2=t2,v30=v30,v5=v5,g5=g5,t5=2.0*(sm!=0),oc=c[:,-1]/o[:,0]-1,px=o[:,0],atr=atr/pcx)))
    x=pd.concat(R); x=x[x.den.dt.year==y]; x.to_parquet(D0+f'{"ff" if ft else "f"}_dny_{y}.pq'); return y,len(T),nd,len(x)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p:
        for r in p.map(rok,range(int(sys.argv[1]),int(sys.argv[2])+1)): print(r,flush=True)
