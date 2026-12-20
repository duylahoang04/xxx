"""Stáhne 1min svíčky BTCUSDT z data.binance.vision (zdarma, oficiální archiv Binance).
Použití: python scripts/stahni_binance.py spot 2021-01 2026-11
         python scripts/stahni_binance.py futures 2021-01 2026-11
Ukládá ZIP + ověří SHA256 checksum. Výsledek: data/raw/<trh>/BTCUSDT-1m-YYYY-MM.zip
"""
import hashlib, sys, time, urllib.request
from pathlib import Path

TRHY = {"spot": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/",
        "futures": "https://data.binance.vision/data/futures/um/monthly/klines/BTCUSDT/1m/"}

def mesice(od, do):
    y, m = map(int, od.split("-")); y2, m2 = map(int, do.split("-"))
    while (y, m) <= (y2, m2):
        yield f"{y:04d}-{m:02d}"; m += 1
        if m == 13: y, m = y + 1, 1

def stahni(url, cesta, pokusy=4):
    for i in range(pokusy):
        try:
            urllib.request.urlretrieve(url, cesta); return True
        except Exception as e:
            if "404" in str(e): return False
            time.sleep(2 ** i)
    raise RuntimeError(url)

def main():
    trh, od, do = sys.argv[1], sys.argv[2], sys.argv[3]
    cil = Path("data/raw") / trh; cil.mkdir(parents=True, exist_ok=True)
    for ym in mesice(od, do):
        jm = f"BTCUSDT-1m-{ym}.zip"; p = cil / jm
        if p.exists(): continue
        if not stahni(TRHY[trh] + jm, p):
            print("chybí", ym); continue
        stahni(TRHY[trh] + jm + ".CHECKSUM", cil / (jm + ".CHECKSUM"))
        ocek = (cil / (jm + ".CHECKSUM")).read_text().split()[0]
        if hashlib.sha256(p.read_bytes()).hexdigest() != ocek:
            p.unlink(); raise RuntimeError("checksum nesedí " + jm)
        print("ok", ym, flush=True)

if __name__ == "__main__":
    main()
