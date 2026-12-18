"""Zjistí cenu stažení z Databento (nic nestahuje). Klíč čte z .env (DATABENTO_API_KEY), nikdy ho nevypisuje.
Použití: python scripts/databento_cena.py
"""
import os
from pathlib import Path
import databento as db

for r in (Path(__file__).resolve().parent.parent / ".env").read_text().splitlines():
    if r.startswith("DATABENTO_API_KEY="):
        os.environ["DATABENTO_API_KEY"] = r.split("=", 1)[1].strip()
c = db.Historical()
print("balance/kredit:", end=" ")
try:
    print(c.metadata.get_dataset_range(dataset="GLBX.MDP3"))
except Exception as e:
    print("chyba", type(e).__name__, str(e)[:200])
for sym, start in (("NQ.c.0", "2021-01-01"), ("NQ.c.0", "2010-06-06"), ("ES.c.0", "2021-01-01"), ("MNQ.c.0", "2021-01-01")):
    for schema in ("ohlcv-1m",):
        try:
            cost = c.metadata.get_cost(dataset="GLBX.MDP3", symbols=[sym], stype_in="continuous", schema=schema,
                                       start=start, end="2026-12-01")
            print(sym, schema, start, f"{cost:.2f} USD")
        except Exception as e:
            print(sym, schema, start, "chyba", type(e).__name__, str(e)[:200])
