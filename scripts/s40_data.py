"""S40: 2m teploty z archivu GEFS (NOAA, volná data) a denostupně pro 12 metropolí USA.
stažení po částech:  python3 scripts/s40_data.py refc|op W N SLOZKA   (W = 0..N-1, výstup SLOZKA/{refc|op}_{W}.pkl)
součet do parquetu:  python3 scripts/s40_data.py spoj refc|op N SLOZKA VYSTUP.parquet
Pozor: středeční běhy reforecastu mají dny 10+ ve složce Days:10-35, ostatní v Days:10-16 (chyba z 22. 12. 2026, journal/chyby.md)."""
import sys,requests, numpy as np, pandas as pd, concurrent.futures as cf, time, pickle
P={ 'NewYork':(40.71,-74.01),'LosAngeles':(34.05,-118.24),'Chicago':(41.88,-87.63),'Dallas':(32.78,-96.80),'Philadelphia':(39.95,-75.17),'Houston':(29.76,-95.37),
 'Washington':(38.91,-77.04),'Miami':(25.76,-80.19),'Atlanta':(33.75,-84.39),'Boston':(42.36,-71.06),'SanFrancisco':(37.77,-122.42),'Detroit':(42.33,-83.05),
 'Minneapolis':(44.98,-93.27),'KansasCity':(39.10,-94.58),'Denver':(39.74,-104.99),'StLouis':(38.63,-90.20),'Columbus':(39.96,-83.00),'Indianapolis':(39.77,-86.16),
 'DesMoines':(41.59,-93.62),'SpringfieldIL':(39.80,-89.64),'Omaha':(41.26,-95.93),'Buffalo':(42.89,-78.88),'Pittsburgh':(40.44,-79.99),'Milwaukee':(43.04,-87.91),'Wichita':(37.69,-97.34)}
lat=np.array([v[0] for v in P.values()]); lon=np.array([v[1] for v in P.values()])%360
S=requests.Session(); a=requests.adapters.HTTPAdapter(pool_connections=64,pool_maxsize=64); S.mount('https://',a)
def get(u,h=None):
    for k in range(5):
        try:
            r=S.get(u,headers=h or {},timeout=60)
            if r.status_code in (200,206): return r.content
            if r.status_code==404: return None
        except Exception: pass
        time.sleep(1+2*k)
    return None
def dec(m):
    import eccodes as ec
    h=ec.codes_new_from_message(m); v=ec.codes_get_values(h); ni=ec.codes_get(h,'Ni'); d=ec.codes_get(h,'iDirectionIncrementInDegrees'); ec.codes_release(h)
    i=np.rint((90-lat)/d).astype(int); j=np.rint(lon/d).astype(int)%ni
    return v[i*ni+j].astype('f4')
STEPS=list(range(12,337,12))
def rng(url,pats):
    x=get(url+'.idx')
    if x is None: return {}
    L=x.decode().splitlines(); off=[int(l.split(':')[1]) for l in L]+[None]; o={}
    for k,l in enumerate(L):
        for key,p in pats.items():
            if p in l:
                b='' if off[k+1] is None else off[k+1]-1
                m=get(url,{'Range':f'bytes={off[k]}-{b}'}); 
                if m: 
                    try:o[key]=dec(m)
                    except Exception as e: print('dec',url,key,e,flush=True)
    return o
def refc(t):
    d=t.strftime('%Y%m%d00'); dlouhe='Days%3A10-35' if t.dayofweek==2 else 'Days%3A10-16'; out=np.full((3,len(STEPS),len(P)),np.nan,'f4')
    for mi,mem in enumerate(('c00','p01','p02')):
        b=f'https://noaa-gefs-retrospective.s3.amazonaws.com/GEFSv12/reforecast/{t.year}/{d}/{mem}/'
        o=rng(b+f'Days%3A1-10/tmp_2m_{d}_{mem}.grib2',{s:f':{s} hour fcst' for s in STEPS if s<=240})
        o|=rng(b+f'{dlouhe}/tmp_2m_{d}_{mem}.grib2',{s:f':{s} hour fcst' for s in STEPS if s>240})
        for s,v in o.items(): out[mi,STEPS.index(s)]=v
    return np.nanmean(out,0),int(np.isfinite(out[:,:,0]).sum())
def op(t):
    out=np.full((len(STEPS),len(P)),np.nan,'f4'); hh=f'{t.hour:02d}'
    for i,s in enumerate(STEPS):
        u=f'https://noaa-gefs-pds.s3.amazonaws.com/gefs.{t:%Y%m%d}/{hh}/atmos/pgrb2ap5/geavg.t{hh}z.pgrb2a.0p50.f{s:03d}'
        o=rng(u,{s:'TMP:2 m above ground'})
        if s in o: out[i]=o[s]
    return out,int(np.isfinite(out[:,0]).sum())
POP={'NewYork':19.567,'LosAngeles':12.829,'Chicago':9.461,'Dallas':6.426,'Philadelphia':5.965,'Houston':5.920,'Washington':5.636,'Miami':5.565,'Atlanta':5.287,'Boston':4.552,'SanFrancisco':4.335,'Detroit':4.296}  # sčítání 2010, miliony
PLNE={'refc':84,'op':28}   # počet polí v úplném běhu (členové × 28 kroků)


def stahni(mode, w, n, slozka):
    T=pd.date_range('2010-05-25','2019-12-31',freq='D') if mode=='refc' else pd.date_range('2020-09-24','2026-12-21',freq='D')
    f=refc if mode=='refc' else op; T=T[w::n]; res={}; t0=time.time()
    with cf.ThreadPoolExecutor(28) as ex:
        fut={ex.submit(f,t):t for t in T}
        for k,q in enumerate(cf.as_completed(fut)):
            res[fut[q]]=q.result()
            if k%50==0: print(mode,w,k,len(T),round(time.time()-t0),'s',flush=True)
    pickle.dump({'body':list(P),'steps':STEPS,'res':res},open(f'{slozka}/{mode}_{w}.pkl','wb'))


def spoj(mode, n, slozka, vystup):
    R={}
    for i in range(n): d=pickle.load(open(f'{slozka}/{mode}_{i}.pkl','rb')); R|=d['res']
    stupne(R,d['body'],mode).to_parquet(vystup)


def stupne(R, body, mode):
    """Řádek = běh 00Z, sloupec = platný den 1–14, hodnota = |T − 65 °F| vážené počtem obyvatel. Neúplný běh = chyba, ne tichá nula."""
    w=np.array([POP.get(b,0) for b in body]); w=w/w.sum(); out={}
    for t,(a,pocet) in sorted(R.items()):
        if t.hour: continue
        if pocet!=PLNE[mode] or not np.isfinite(a).all(): raise ValueError(f'neúplný běh {t}: {pocet}')
        F=(a-273.15)*9/5+32; den=(F[0::2]+F[1::2])/2; out[pd.Timestamp(t)]=np.abs(den-65)@w
    D=pd.DataFrame(out).T; D.columns=[f'den{i+1}' for i in range(14)]; D.index.name='beh_00z'
    if (D.index.to_series().diff().dropna()!=pd.Timedelta('1D')).any(): raise ValueError('chybí běh')
    return D.round(3)


if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['spoj']: spoj(a[1],int(a[2]),a[3],a[4])
    elif len(a)==4: stahni(a[0],int(a[1]),int(a[2]),a[3])
    else: print(__doc__)
