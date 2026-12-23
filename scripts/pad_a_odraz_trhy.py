"""Funguje nákup po hodinovém pádu > 4 σ i mimo krypto? Prodej po 4 hodinách, hrubě v bp. Popisné. python scripts/pad_a_odraz_trhy.py <složka krypto>"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd

P = Path("/mnt/project-files/data"); K = Path(sys.argv[1])
TR = [("BTC", K / "5m_BTC.parquet"), ("ETH", K / "5m_ETH.parquet"), ("Nasdaq", P / "nq_1m_2010-2026_adj.parquet"), ("Dow", P / "s24/ym_1m.parquet"), ("DAX", P / "s31/ger40_plny_1m_utc.parquet"),
      ("Zlato", P / "s17/gc_1m.parquet"), ("EURUSD", P / "s28/eurusd_1m_2012_2026.parquet")]


def jeden(a):
    jm, f = a; d = pd.read_parquet(f); d = d.reset_index(drop=not isinstance(d.index, pd.DatetimeIndex)).rename(columns={"ts_event": "t", "close": "c", "open": "o"})
    d["t"] = pd.to_datetime(d.t, utc=True); g = d.set_index("t").sort_index().resample("5min"); c, o = np.log(g.c.last()), np.log(g.o.first())
    r5 = c.diff(); sg = r5.rolling(2016, min_periods=700).std() * 12 ** .5; z = c.diff(12) / sg; f4 = (o.shift(-49) - o.shift(-1)); out = []
    for n, s in (("pád → nákup", -1), ("růst → short", 1)):
        m = (z * s > 4) & f4.notna(); t0 = pd.Timestamp("1990", tz="UTC"); i = []
        for t in m.index[m]:
            if t >= t0: i.append(t); t0 = t + pd.Timedelta("4h")
        x = -s * f4[i]; q = x.groupby(x.index.floor("D")).sum(); vz = lambda y: f"{1e4*y.mean():.1f} (n {len(y)})"
        out.append((jm, n, len(x), round(1e4 * x.mean(), 1), round(100 * (x > 0).mean(), 1), round(q.mean() / q.std() * len(q) ** .5, 1), vz(x[:"2019"]), vz(x["2020":"2023"]), vz(x["2024":])))
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: print(pd.DataFrame([y for x in ex.map(jeden, TR) for y in x], columns="trh směr n bp uspesnost t do2019 2020-23 2024+".split()).to_string())
