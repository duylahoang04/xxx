"""Stínový zápis AI rozhodnutí před otevřením burzy (docs/ai-rozhoduje-prereg.md). Neobchoduje.

python3 paper/ai_rozhodnuti.py zapis --nasobek 1|0.5|0 --duvod "…"   (jen v den burzy před 9:25 NY, jednou denně)
python3 paper/ai_rozhodnuti.py vyhodnot                               (srovnání s čistou S14f z papíru)
"""
import argparse
import csv
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
SOUBOR = Path(__file__).with_name("ai_rozhodnuti.csv")
DNY = Path("/mnt/project-files/paper/s14_dny.csv")
UZAVERKA = time(9, 25)
POLE = ["den", "zapsano_ny", "nasobek", "duvod"]


def nacti(soubor):
    with open(soubor, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def zapis(nasobek, duvod, ted=None, soubor=SOUBOR):
    ted = (ted or datetime.now(NY)).astimezone(NY)
    if nasobek not in (0, 0.5, 1) or not duvod.strip():
        raise ValueError("násobek jen 0, 0.5 nebo 1 a důvod je povinný")
    if ted.weekday() > 4 or ted.time() >= UZAVERKA:
        raise ValueError("po uzávěrce 9:25 NY nebo víkend: nezapisuje se, den se počítá jako 1")
    den = ted.date().isoformat()
    if soubor.exists() and any(r["den"] == den for r in nacti(soubor)):
        raise ValueError(f"{den} už zapsáno, rozhodnutí se nemění")
    novy = not soubor.exists()
    with open(soubor, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, POLE)
        if novy:
            w.writeheader()
        w.writerow(dict(den=den, zapsano_ny=ted.isoformat(timespec="seconds"), nasobek=nasobek, duvod=duvod.strip()))


def vyhodnot(rozhodnuti, dny, losu=10_000):
    """Rozdíl (AI − S14f) v % účtu a podíl náhodných přeházení stejných násobků, která dopadla aspoň tak dobře."""
    import numpy as np
    r = {x["den"]: float(x["nasobek"]) for x in rozhodnuti}
    if not r:
        return None
    start = min(r)
    radky = [(x["den"], float(x["ucet_pct"])) for x in dny if x["den"] >= start and x["ucet_pct"]]
    if not radky:
        return None
    v = np.array([u for _, u in radky])
    m = np.array([r.get(d, 1.0) for d, _ in radky])  # chybějící zápis = normální velikost
    rng = np.random.default_rng(0)
    rozdil = float(((m - 1) * v).sum())
    nahoda = np.array([((rng.permutation(m) - 1) * v).sum() for _ in range(losu)])
    return dict(dnu=len(v), zapsanych=sum(d in r for d, _ in radky), zasahu=int((m < 1).sum()),
                s14f_pct=round(float(v.sum()), 3), ai_pct=round(float((m * v).sum()), 3), rozdil_pct=round(rozdil, 3),
                p_nahoda=round(float((nahoda >= rozdil - 1e-12).mean()), 3))


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    s = a.add_subparsers(dest="co", required=True)
    z = s.add_parser("zapis")
    z.add_argument("--nasobek", type=float, required=True)
    z.add_argument("--duvod", required=True)
    s.add_parser("vyhodnot")
    a = a.parse_args()
    if a.co == "zapis":
        zapis(a.nasobek, a.duvod)
    else:
        print(vyhodnot(nacti(SOUBOR) if SOUBOR.exists() else [], nacti(DNY)) or "zatím nic k vyhodnocení")
