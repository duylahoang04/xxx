import sys, glob, zipfile, urllib.request, json, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/home/user/xxx/scripts'); import motor_s30 as M, s32_motor as S2; from s33_vyvoj import spolu, sh
f=pd.read_csv('/tmp/claude-0/s33/do2018/s14f_dny.csv',index_col=0,parse_dates=True)['s14f']; k=dict(ambiguous='NaT',nonexistent='NaT')
def nacti(par):
    o=[]
    for p in sorted(glob.glob(f'/tmp/claude-0/s33/hd/{par}_*.zip')):
        z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith('.csv')][0]; o.append(pd.read_csv(z.open(n),sep=';',header=None,usecols=range(5),names=['t','o','h','l','c']))
    d=pd.concat(o); d.index=pd.DatetimeIndex(pd.to_datetime(d.pop('t'),format='%Y%m%d %H%M%S')).tz_localize('America/New_York',**k).tz_convert('UTC'); d=d[d.index.notna()]; d=d[~d.index.duplicated()].sort_index()[:'2018-12-31']; d['v']=1.; d['c_raw']=d.c; d['kontrakt']=1.; return d
O={}; R={}
for nm,par,a,b in (('H6 WTI 9:30-16','wtiusd',570,960),('H7 WTI 9:00-14:30','wtiusd',540,870),('H8 Brent 9:30-16','bcousd',570,960)):
    d=nacti(par); lo=d.index.tz_convert('America/New_York'); m=lo.hour*60+lo.minute
    if nm[:2]!='H7': x=((d.h/d.l-1)).groupby([lo.year,m]).mean().unstack(); print(par,'nejživější minuty (hodiny?)',{int(y):[f'{int(q)//60}:{int(q)%60:02d}' for q in v.nlargest(3).index] for y,v in x.iterrows()})
    D=M.matice(d,'America/New_York',a,b,min_podil=.9,tol_start=3); r,P=S2.beh(D,(),True); R[nm]=r; h=r.hrube*r.lev
    def n_(c): return h-r.obrat*r.lev*c*1e-4
    O[nm]=dict(od=str(r.index[0].date()),dni=len(r),hrube=round(sh(h),2),bp_strana=round((h.sum()/(r.obrat*r.lev).sum())*1e4,2),**{f'c{c}':round(sh(n_(c)),2) for c in (1,1.5,2,3)},c2_do14=round(sh(n_(2)[:'2014']),2),c2_od15=round(sh(n_(2)['2015':]),2),let_plus=int((n_(2).groupby(r.index.year).sum()>0).sum()),**spolu(n_(2),f))
print(pd.DataFrame(O).T.to_string())
u=pd.read_pickle('/tmp/claude-0/s33/ropa_r.pkl'); q=pd.concat([u.hrube*u.lev,R['H6 WTI 9:30-16'].hrube*R['H6 WTI 9:30-16'].lev,R['H8 Brent 9:30-16'].hrube*R['H8 Brent 9:30-16'].lev],axis=1,keys=['USO','WTI','BR']).dropna(); print(q.corr().round(2)); print('stejné období, hrubě',{c:round(sh(q[c]),2) for c in q},len(q)); print((q.groupby(q.index.year).sum()*100).round(1).T)
print('\nnáklad v dolarech na barel a stranu'); 
for nm,r in R.items():
    h=r.hrube*r.lev; T={}
    for c in (.006,.008,.01,.013,.016,.02,.04):
        n=h-r.obrat_cena*r.lev*c; T[c]=(round(sh(n),2),round(sh(n[:'2014']),2),round(sh(n['2015':]),2),spolu(n,f)['sh_spolu'],spolu(n,f)['v_ztratach_sd'])
    print(nm,T)
n=R['H7 WTI 9:00-14:30']; m=(n.hrube-n.obrat_cena*.013)*n.lev; print('H7 1,3 c po letech',(m.groupby(m.index.year).sum()*100).round(1).to_dict(),'vol',round(m.std()*252**.5*100,1),'obrat',round(n.obrat.mean(),2))
