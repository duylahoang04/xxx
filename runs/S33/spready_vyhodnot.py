import pandas as pd,sys
d=pd.read_csv(sys.argv[1],comment='#'); d['c']=pd.to_datetime(d.cas).dt.tz_convert('America/New_York'); 
for c in ('bid','ask','spread'): d[c]=pd.to_numeric(d[c],errors='coerce')
d['bp_strana']=(d.ask-d.bid)/d.bid*5000; d['h']=d.c.dt.hour; print(len(d),d.c.min(),d.c.max()); print(d.groupby('symbol')[['bid','spread','bp_strana']].median().round(4).join(d.groupby('symbol').bp_strana.quantile(.9).rename('p90').round(3)))
print(d[d.symbol.str.contains('OIL')].groupby(['symbol','h']).bp_strana.agg(['median','count']).unstack(0).round(2))
