import sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/home/user/xxx/scripts'); from s33_vyvoj import spolu, sh, alfa
D='/tmp/claude-0/s33/cboe/'; K='2018-12-31'
def cb(k): d=pd.read_csv(D+k+'.csv'); d['DATE']=pd.to_datetime(d.DATE); return d.set_index('DATE').iloc[:,-1].astype(float)[:K]
rf=pd.to_numeric(pd.read_csv(D+'DTB3.csv',index_col=0,parse_dates=True).DTB3,errors='coerce').ffill()[:K]/100/252
y=pd.read_pickle(D+'yh.pkl')[:K]; y.index=pd.DatetimeIndex(y.index).tz_localize(None); spx=y['^SP500TR'].pct_change(fill_method=None).fillna(y['^GSPC'].pct_change(fill_method=None)).dropna()
ex=lambda k:(cb(k).pct_change().dropna().pipe(lambda r:r-rf.reindex(r.index).ffill()))
m=spx-rf.reindex(spx.index).ffill()
def hedge(r,n=60):
    m_=m.reindex(r.index); b=(r.rolling(n).cov(m_)/m_.rolling(n).var()).shift(1); return (r-b*m_).dropna()
sv=y['SVXY'].pct_change(fill_method=None).dropna(); sv=sv*np.where(sv.index>='2018-02-28',2.0,1.0)
V={'G1 CNDR':ex('CNDR')-.0004*12/252,'G2 BFLY':ex('BFLY')-.0004*12/252,'G3 PUT-b':hedge(ex('PUT'))-.0004*12/252,'G4 WPUT-b':hedge(ex('WPUT'))-.0002*52/252,'G5 VIX':hedge(sv)-.05*.0005*1}
f=pd.read_csv('/tmp/claude-0/s33/do2018/s14f_dny.csv',index_col=0,parse_dates=True)['s14f']; O={}
for k,n in V.items():
    h='2005' if k[:2] in ('G1','G2','G3') else str(n.index[len(n)//2].date()); w=(1+n).cumprod(); a=alfa(n,m)
    O[k]=dict(od=str(n.index[0].date()),pul=h,sh=round(sh(n),2),p1=round(sh(n[:pd.Timestamp(h)]),2),p2=round(sh(n[pd.Timestamp(h):]),2),od12_2010=round(sh(n['2010-12':]),2),roc=round(n.mean()*25200,1),vol=round(n.std()*252**.5*100,1),nejh_den_sd=round(n.min()/n.std(),1),DD=round((w/w.cummax()-1).min()*100,1),sikm=round(n.skew(),1),alfa=round(a[0]*100,1),beta=round(a[1],2),t=round(a[2],2),**spolu(n,f))
print(pd.DataFrame(O).T.to_string())
m1=m.reindex(f.index)
print('ES beta-hedge ann.', {k:round(sh((1*n).groupby([n.index.year]).sum()*1),2) for k,n in V.items()})
print(pd.DataFrame({k:n.groupby(n.index.year).sum()*100 for k,n in V.items()}).round(1).T.to_string())
