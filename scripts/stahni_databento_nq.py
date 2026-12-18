"""Stáhne NQ (Nasdaq-100 futures, kontinuální přední kontrakt NQ.c.0) ohlcv-1m z Databento GLBX.MDP3, 2010-06-06..2026-12-01.
Cena předem ověřena: 20,04 USD z kreditu (schválil Duy 17. 12. 2026). Klíč z .env, nikdy se nevypisuje.
Uloží data/nq_1m_raw.dbn.zst a data/nq_1m.parquet (+ instrument_id kvůli rolování).
"""
import os
from pathlib import Path
import databento as db

K = Path(__file__).resolve().parent.parent
for r in (K / ".env").read_text().splitlines():
    if r.startswith("DATABENTO_API_KEY="):
        os.environ["DATABENTO_API_KEY"] = r.split("=", 1)[1].strip()
c = db.Historical()
kw = dict(dataset="GLBX.MDP3", symbols=["NQ.c.0"], stype_in="continuous", schema="ohlcv-1m", start="2010-06-06", end="2026-12-01")
cena = c.metadata.get_cost(**kw)
print(f"cena {cena:.2f} USD")
assert cena < 21, "cena se změnila, nestahuji"
raw = K / "data" / "nq_1m_raw.dbn.zst"
if not raw.exists():
    c.timeseries.get_range(**kw, path=str(raw))
d = db.DBNStore.from_file(str(raw)).to_df()
d.to_parquet(K / "data" / "nq_1m.parquet")
print(len(d), d.index.min(), d.index.max())
print(d.head(3))
