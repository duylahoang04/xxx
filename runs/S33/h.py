import sys, glob, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/home/user/xxx/scripts'); import motor_s30 as M, s32_motor as S2; from s33_vyvoj import spolu, sh
d=pd.concat([pd.read_parquet(p) for p in sorted(glob.glob('/tmp/claude-0/s33/etf/*.parquet'))]); d=d.drop_duplicates(['ticker','timestamp']).set_index('timestamp'); d.index=pd.DatetimeIndex(d.index)
f=pd.read_csv('/tmp/claude-0/s33/do2018/s14f_dny.csv',index_col=0,parse_dates=True)['s14f']; N={'USO':3.,'SLV':3.,'UNG':10.,'GLD':1.5,'SPY':1.}; X={}; O={}
def zap(k,h,ob,bp):
    n=h-ob*bp*1e-4; X[k]=n; O[k]=dict(od=str(n.index[0].date()),dni=len(n),hrube=round(sh(h),2),ciste=round(sh(n),2),n2x=round(sh(h-2*ob*bp*1e-4),2),do2012=round(sh(n[:'2012']),2),od2013=round(sh(n['2013':]),2),bp_strana=round(h.sum()/ob.sum()*1e4,2),**spolu(n,f)); return n
for t in N:
    q=d[d.ticker==t].rename(columns=dict(open='o',high='h',low='l',close='c',volume='v')).sort_index(); q['c_raw']=q.c; q['kontrakt']=1.0; D=M.matice(q,**M.NY,min_podil=.9,tol_start=3)
    PC=np.r_[np.nan,D['C'][:-1,-1]]; gap=np.abs(D['O'][:,0]/PC-1)>.25
    r,P=S2.beh(D,(),True); r=r[~pd.Index(r.index).isin(D['dny'][gap])]; zap({'USO':'H1 ropa','SLV':'H2 stříbro','UNG':'H3 plyn'}.get(t,'kontrola '+t),r.hrube*r.lev,r.obrat*r.lev,N[t])
    if t=='USO':
        dn=D['dny']; s14=M.sd14(D); st=(dn.dayofweek==2)&np.r_[False,False,[(dn[i]-dn[i-2]).days==2 for i in range(2,len(dn))]]&~np.isnan(s14)&~gap; sm=np.sign(D['C'][:,64]/D['O'][:,60]-1); w=np.minimum(4,.02/s14); h=pd.Series(np.where(st,sm*w*(D['C'][:,-1]/D['O'][:,65]-1),0.0),dn); zap('H4 EIA',h[h.index>=dn[20]],pd.Series(np.where(st&(sm!=0),2*w,0.0),dn)[h.index>=dn[20]],3.)
v=pd.DataFrame({k:X[k] for k in ('H1 ropa','H2 stříbro','H3 plyn')}); n=(v/v.std()).mean(axis=1); O['H5 průměr']=dict(od=str(n.index[0].date()),dni=len(n),ciste=round(sh(n),2),do2012=round(sh(n[:'2012']),2),od2013=round(sh(n['2013':]),2),**spolu(n,f))
print(pd.DataFrame(O).T.to_string())
print('\nROPA: Sharpe podle nákladu na stranu'); q=d[d.ticker=='USO'].rename(columns=dict(open='o',high='h',low='l',close='c',volume='v')).sort_index(); q['c_raw']=q.c; q['kontrakt']=1.0; D=M.matice(q,**M.NY,min_podil=.9,tol_start=3); r,P=S2.beh(D,(),True)
for bp in (0,1,1.5,2,2.5,3,4): n=(r.hrube-r.obrat*bp*1e-4)*r.lev; print(bp,round(sh(n),2),round(sh(n[:'2012']),2),round(sh(n['2013':]),2),spolu(n,f))
n=(r.hrube-r.obrat*1.5e-4)*r.lev; print('po letech při 1,5 bp',(n.groupby(n.index.year).sum()*100).round(1).to_dict()); print('obrat/den',round(r.obrat.mean(),2),'páka',round(r.lev.mean(),2),'dny bez obchodu',round((r.obrat==0).mean(),2),'cena',q.c.resample('YE').mean().round(1).to_dict())
r.to_pickle('ropa_r.pkl')
