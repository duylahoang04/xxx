"""Z data/nq_1m.parquet (Databento NQ.c.0 ohlcv-1m) udělá back-adjusted řadu data/nq_1m_adj.parquet.
Databento kontinuální symbol NQ.c.0 dává SUROVÉ ceny aktuálního kontraktu, takže při rolování (66× za 2010–2026)
skočí cena v průměru o 1 %. Úprava: poměrová (ratio) zpětná úprava, faktor = open nového kontraktu / close starého
v minutě přechodu (ODHAD: obsahuje i skutečný pohyb za 1 minutu, ten je proti rozdílu kontraktů malý).
Sloupce: o h l c v (upravené), c_raw (skutečná cena pro výpočet ticků/poplatků), kontrakt (instrument_id), rth (9:30–16:00 NY).
"""
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent
d = pd.read_parquet(K / "data" / "nq_1m.parquet")
roll = d.instrument_id.ne(d.instrument_id.shift()).to_numpy().copy(); roll[0] = False
f = np.ones(len(d)); idx = np.flatnonzero(roll)
pomery = d.open.values[idx] / d.close.values[idx - 1]
# kumulativní faktor pro všechny svíčky PŘED každým rolem
kum = np.ones(len(d))
for i, p in zip(idx[::-1], pomery[::-1]):
    kum[:i] *= p
out = pd.DataFrame({k[0]: d[k].values * kum for k in ("open", "high", "low", "close")}, index=d.index)
out["v"] = d.volume.values; out["c_raw"] = d.close.values; out["kontrakt"] = d.instrument_id.values
ny = d.index.tz_convert("America/New_York"); m = ny.hour * 60 + ny.minute
out["rth"] = (m >= 570) & (m < 960) & (ny.dayofweek < 5)
out.to_parquet(K / "data" / "nq_1m_adj.parquet")
print("rolů", len(idx), "průměrný |skok| %", round(float(np.abs(pomery - 1).mean() * 100), 3),
      "po úpravě max |výnos přes rol| %", round(float(np.abs(out.o.values[idx] / out.c.values[idx - 1] - 1).max() * 100), 4))
