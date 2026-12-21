import numpy as np
rng=np.random.default_rng(1)
def run(s,sr,delev=False,N=20000,T=1500,tgt=.10,flo=-.10,dl=-.03,df=5):
    mu=sr/np.sqrt(252)*s
    eq=np.zeros(N);pk=np.zeros(N);st=np.zeros(N,int) # 0 run,1 pass,2 fail
    days=np.zeros(N)
    for t in range(T):
        a=st==0
        if not a.any():break
        z=rng.standard_t(df,N)/np.sqrt(df/(df-2))
        f=np.where((pk-eq>=.03)&delev,.5,1.0) if delev else 1.0
        r=(mu+s*z)*f
        # intraday worst ~ extra: ODHAD breach if r < -3% (close basis)
        e2=eq+r
        fail=a&((e2<=flo)|(r<=dl)); ok=a&~fail&(e2>=tgt)
        st[fail]=2;st[ok]=1;days[ok]=t+1
        eq=np.where(a&~fail&~ok,e2,eq);pk=np.maximum(pk,eq)
    p=(st==1).mean();return p,days[st==1].mean() if (st==1).any() else 0,(st==0).mean()
for sr in (0,1,2):
  for s in (.003,.005,.0075,.01,.015):
    print("SR",sr,"sd/den %.2f%%"%(s*100),"pass %.3f dni %.0f nedokonceno %.3f"%run(s,sr),"| delev pass %.3f dni %.0f %.3f"%run(s,sr,True))
