"""Ověření N17 (TikTok @vantor.quant): přibližná rekonstrukce jeho „GOLD EMA BRACKET“ ze záznamu v jeho videích.
Pravidla: MGC 15m, EMA 9/21/50, vstup na open další svíčky po průrazu EMA9 ve směru trendu, stop 10 USD, cíl 15 USD, konec 16:00 NY,
po ztrátě 1 500 USD za seanci už žádný vstup. Shoda s jeho 20 dny z 10/2025: korelace 0,79–0,88 (není to jeho přesný kód).
Stop se škáluje cenou zlata (0,29 %), náklady 34,2 USD na obchod s 10 MGC (poplatek 14,2 z jeho hlášky + 1 tick skluzu na stranu = ODHAD).
Není to náš kandidát. Holdout zlata 12/2025–11/2026 se nečte.
Použití: python3 scripts/overeni_n17_vantor.py 2022-01-01 2025-01-01"""
import sys

import numpy as np
import pandas as pd

NY='America/New_York'
def nacti(od,do):
    f=['/mnt/project-files/data/s17/gc_1m_2010_2019.parquet','/mnt/project-files/data/s17/gc_1m.parquet']
    fl=[('ts_event','>=',pd.Timestamp(od,tz='UTC')),('ts_event','<',pd.Timestamp(do,tz='UTC'))]
    d=[]
    for p in f:
        try:q=pd.read_parquet(p,filters=fl)
        except Exception as e:print(p,e);continue
        if len(q):d.append(q.set_index('ts_event') if 'ts_event' in q else q)
    g=pd.concat(d);g=g[~g.index.duplicated()].sort_index()
    # zpětné navázání kontraktů (posun o rozdíl v okamžiku rollu)
    ch=np.flatnonzero(g.instrument_id.values[1:]!=g.instrument_id.values[:-1])+1
    adj=np.zeros(len(g));o=g.open.values;c=g.close.values
    for i in ch:adj[:i]+=o[i]-c[i-1]
    for k in('open','high','low','close'):g[k]=g[k].values+adj
    return g.tz_convert(NY)
def bary(x):
    b=x.resample('15min').agg(dict(open='first',high='max',low='min',close='last')).dropna()
    for n in(9,21,50):b[f'e{n}']=b.close.ewm(span=n,adjust=False).mean()
    return b


def priprav(x,b):
    t=x.index;tl=t.tz_localize(None);m=np.asarray(t.hour*60+t.minute)
    ses=(tl+pd.Timedelta(hours=6)).normalize().values
    N=len(x);e=np.empty(N,int);nx=N-1
    for i in range(N-1,-1,-1):
        if i<N-1 and ses[i]!=ses[i+1]:nx=i
        if 960<=m[i]<1080:nx=i
        e[i]=nx
    st=b.index+pd.Timedelta(minutes=15);idx=t.searchsorted(st)
    ok=np.array([i<N and (t[i]-s)<=pd.Timedelta(minutes=5) for i,s in zip(idx,st)])
    return dict(t=t,m=m,ses=ses,e=e,idx=idx,ok=ok,o=x.open.values,h=x.high.values,l=x.low.values,c=x.close.values)
def sim(P,s,ex_l=None,ex_s=None,be=None,stop=10.,tgt=15.,dll=1500.,naklad=0.,strany=(1,-1),pct=None,skluz=0.,dll_intr=False,od=945):
    o,h,l=P['o'],P['h'],P['l'];idx,e,ses,m=P['idx'],P['e'],P['ses'],P['m'];N=len(o);out=[];volno=0;pn={}
    for k in np.flatnonzero(s):
        d=s[k];i=idx[k]
        if not P['ok'][k] or d not in strany or i<volno or od<=m[i]<1080:continue
        S=ses[i];z0=pn.get(S,0.)
        if z0<=-dll:continue
        en=o[i];f=1. if pct is None else P['raw'][i]/pct;st,tg=stop*f,tgt*f
        J=e[i];kk=k+1;sl=en-d*st;hit=None;moved=False
        # bar po baru kvuli signalnimu vystupu
        a=i;res=None
        while res is None:
            while kk<len(idx) and idx[kk]<=a:kk+=1
            z=min(J,idx[kk]-1 if kk<len(idx) else N-1)
            for j in range(a,z+1):
                adv=l[j] if d>0 else h[j];fav=h[j] if d>0 else l[j]
                if d*(adv-sl)<=0:
                    px=sl if d*(o[j]-sl)>0 or j==i else o[j];res=(j,d*(px-en)-skluz,'be' if moved else 'stop');break
                if d*(fav-(en+d*tg))>=0:res=(j,tg,'cil');break
                if be is not None and not moved and d*(fav-en)>=be*f:sl=en;moved=True
            if res:break
            if z>=J:res=(J,d*(o[J]-en)-skluz,'cas');break
            # zavrel bar kk → kontrola vystupu
            w=ex_l if d>0 else ex_s
            if w is not None and kk<len(idx) and w[kk]:
                q=idx[kk];res=(q,d*(o[q]-en)-skluz,'sig');break
            a=z+1
        usd=res[1]*100/f*(1. if pct is None else 1.)-naklad if pct is not None else res[1]*100-naklad
        pn[S]=z0+usd;volno=res[0]+1 if res[2]!='sig' else res[0]
        out.append((S,P['t'][i],d,en,P['t'][res[0]],res[2],usd))
    return pd.DataFrame(out,columns='ses vstup smer cena vystup duvod usd'.split())
def pravidla(b):
    c=b.close;pc=c.shift();e={n:b[f'e{n}'] for n in(9,21,50)}
    F={'21>50':(e[21]>e[50],e[21]<e[50]),'9>50':(e[9]>e[50],e[9]<e[50]),'c>50':(c>e[50],c<e[50]),'c>50&21>50':((c>e[50])&(e[21]>e[50]),(c<e[50])&(e[21]<e[50])),'stack':((e[9]>e[21])&(e[21]>e[50]),(e[9]<e[21])&(e[21]<e[50])),'c>vse':((c>e[9])&(c>e[21])&(c>e[50]),(c<e[9])&(c<e[21])&(c<e[50])),'nic':(c>0,c>0)}
    T={'kriz9':((pc<=e[9].shift())&(c>e[9]),(pc>=e[9].shift())&(c<e[9])),
       'dotek9':((b.low<=e[9])&(c>e[9]),(b.high>=e[9])&(c<e[9])),
       'dotek21c9':((b.low<=e[21])&(c>e[9]),(b.high>=e[21])&(c<e[9])),
       'dotek21c21':((b.low<=e[21])&(c>e[21]),(b.high>=e[21])&(c<e[21])),
       'kriz21':((pc<=e[21].shift())&(c>e[21]),(pc>=e[21].shift())&(c<e[21]))}
    X={'-':(None,None,None),'c<9':(c<e[9],c>e[9],None),'c<21':(c<e[21],c>e[21],None),'c<50':(c<e[50],c>e[50],None),'9<21':(e[9]<e[21],e[9]>e[21],None),'9<50':(e[9]<e[50],e[9]>e[50],None),'21<50':(e[21]<e[50],e[21]>e[50],None),'be5':(None,None,5.),'be7.5':(None,None,7.5),'be10':(None,None,10.)}
    return F,T,X


if __name__ == "__main__":
    od, do = sys.argv[1:3]
    if pd.Timestamp(do) > pd.Timestamp("2025-12-01"):
        sys.exit("Holdout zlata od 12/2025 je zamčený.")
    x=nacti(pd.Timestamp(od)-pd.Timedelta(days=20),do);b=bary(x);P=priprav(x,b);F,T,X=pravidla(b)
    g=pd.concat([pd.read_parquet(p,columns=['ts_event','open'],filters=[('ts_event','>=',pd.Timestamp(od,tz='UTC')-pd.Timedelta(days=20)),('ts_event','<',pd.Timestamp(do,tz='UTC'))]) for p in ['/mnt/project-files/data/s17/gc_1m_2010_2019.parquet','/mnt/project-files/data/s17/gc_1m.parquet']]).drop_duplicates('ts_event').set_index('ts_event').open
    P['raw']=g.reindex(x.index.tz_convert('UTC')).values
    for tn,fn,xn in [('kriz9','c>vse','-'),('kriz9','c>vse','21<50'),('kriz9','c>50','-')]:
        (tu,td),(fu,fd),(xl,xs,be)=T[tn],F[fn],X[xn];s=np.where(tu&fu,1,np.where(td&fd,-1,0))
        d=sim(P,s,None if xl is None else xl.values,None if xs is None else xs.values,be,pct=3400.)
        d=d[d.ses>=od];r=P['raw'][x.index.get_indexer(pd.DatetimeIndex(d.vstup))]
        cal=pd.DatetimeIndex([z for z in map(pd.Timestamp,np.unique(P['ses'])) if str(z)[:10]>=od and z.dayofweek<5])
        A=[]
        for nak in(0,34.2):
            q=(d.usd-nak*3400/r).groupby(d.ses).sum().reindex(cal).fillna(0);A.append((round(q.mean()),round(q.mean()/q.std()*252**.5,2)))
        f=cal.dayofweek==4
        print(od[:7],do[:7],tn,fn,xn,'obch/den',round(len(d)/len(cal),1),'HRUBE USD/den,Sharpe',A[0],'CISTE',A[1],'patek',round(q[f].mean()),'ost',round(q[~f].mean()),flush=True)
