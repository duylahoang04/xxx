"""Stáhne z data.binance.vision (zdarma) futures metriky BTCUSDT:
  - fundingRate (měsíčně) -> data/raw/funding/
  - metrics (denně, 5min: open interest, poměry long/short, taker buy/sell ratio) -> data/raw/metrics/
Použití: python scripts/stahni_metriky.py 2021-01 2026-11
"""
import sys, time, urllib.request, datetime as dt
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

B = "https://data.binance.vision/data/futures/um/"

def stahni(url, cesta):
    if cesta.exists(): return "ok"
    for i in range(4):
        try:
            urllib.request.urlretrieve(url, cesta); return "ok"
        except Exception as e:
            if "404" in str(e): return "404"
            time.sleep(2 ** i)
    return "chyba"

def main():
    od, do = sys.argv[1], sys.argv[2]
    f = Path("data/raw/funding"); f.mkdir(parents=True, exist_ok=True)
    m = Path("data/raw/metrics"); m.mkdir(parents=True, exist_ok=True)
    y, mo = map(int, od.split("-")); y2, m2 = map(int, do.split("-"))
    ulohy = []
    while (y, mo) <= (y2, m2):
        jm = f"BTCUSDT-fundingRate-{y:04d}-{mo:02d}.zip"
        ulohy.append((B + "monthly/fundingRate/BTCUSDT/" + jm, f / jm))
        mo += 1
        if mo == 13: y, mo = y + 1, 1
    d = dt.date(int(od[:4]), int(od[5:]), 1)
    konec = dt.date(y2, m2, 28) + dt.timedelta(days=4); konec = konec - dt.timedelta(days=konec.day)
    while d <= konec:
        jm = f"BTCUSDT-metrics-{d}.zip"
        ulohy.append((B + "daily/metrics/BTCUSDT/" + jm, m / jm)); d += dt.timedelta(days=1)
    with ThreadPoolExecutor(8) as ex:
        vys = list(ex.map(lambda u: stahni(*u), ulohy))
    print({k: vys.count(k) for k in set(vys)})

if __name__ == "__main__":
    main()
