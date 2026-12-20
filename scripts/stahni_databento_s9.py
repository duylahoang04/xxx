"""S9: stáhne denní svíčky ohlcv-1d pro 30 futures trhů z Databento GLBX.MDP3, 2010-06-06..2026-12-18.
Kontinuální podle objemu: .v.0 (přední) + .v.1 (druhý) kvůli přesnému zpětnému upravení při rolování.
Cena ověřena get_cost 18. 12. 2026: 3,10 USD z kreditu (Duy: „vyber obojí… dokud mám kredity, v pohodě“).
Klíč z .env, nikdy se nevypisuje. Výstup: data/s9_raw.dbn.zst, data/s9_1d.parquet
"""
import os
from pathlib import Path
import databento as db

K = Path(__file__).resolve().parent.parent
TRHY = "ES NQ YM RTY NKD 6E 6J 6B 6A 6C 6S 6N 6M 6Z 6L CL GC SI HG NG ZN ZB ZF ZT PL HO RB ZC ZW ZS".split()
for r in (K / ".env").read_text().splitlines():
    if r.startswith("DATABENTO_API_KEY="):
        os.environ["DATABENTO_API_KEY"] = r.split("=", 1)[1].strip()
c = db.Historical()
kw = dict(dataset="GLBX.MDP3", symbols=[f"{t}.v.{i}" for t in TRHY for i in (0, 1)], stype_in="continuous",
          schema="ohlcv-1d", start="2010-06-06", end="2026-12-18")
cena = c.metadata.get_cost(**kw)
print(f"cena {cena:.2f} USD")
assert cena < 3.2, "cena se změnila, nestahuji"
raw = K / "data" / "s9_raw.dbn.zst"
raw.parent.mkdir(exist_ok=True)
if not raw.exists():
    c.timeseries.get_range(**kw, path=str(raw))
st = db.DBNStore.from_file(str(raw))
d = st.to_df(map_symbols=True)
d.to_parquet(K / "data" / "s9_1d.parquet")
print(len(d), d.index.min(), d.index.max())
print(d.groupby("symbol").size().to_string())
