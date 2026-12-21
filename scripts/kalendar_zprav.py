"""Historický kalendář zpráv USA 2010–dnes: FOMC, CPI, NFP (bod 3 plánu, 21. 12. 2026).

Zdroje (primární, zdarma):
- FOMC: Federal Reserve, odkazy na prohlášení monetaryYYYYMMDDa.htm na stránkách
  https://www.federalreserve.gov/monetarypolicy/fomchistorical{rok}.htm (do 2020) a fomccalendars.htm (2021+).
  Obsahuje i mimořádná prohlášení (např. březen 2020).
- CPI a NFP: ALFRED (St. Louis Fed), data „vintage" = den, kdy BLS číslo zveřejnil.
  CPI = řada CPIAUCNS (bez sezónního očištění, takže žádné revize navíc), NFP = PAYEMS.
  bls.gov automatický přístup blokuje (Access Denied), proto ALFRED.
Časy (America/New_York): CPI a NFP 08:30. FOMC 14:00 od 2013; dřív 12:30 nebo 14:15 → sloupec cas je u FOMC
před 2013 ODHAD. Pro denní filtry rozhoduje datum.

Spuštění: python3 scripts/kalendar_zprav.py  → config/kalendar_historie.csv
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
import time
from pathlib import Path

OD, DO = 2010, 2026
VYSTUP = Path(__file__).resolve().parents[1] / "config" / "kalendar_historie.csv"


def stahni(url: str, pokusy: int = 4) -> str:
    """curl (spolehlivější přes proxy prostředí než urllib), s opakováním."""
    for i in range(pokusy):
        r = subprocess.run(["curl", "-s", "-m", "60", "-f", url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode("utf-8", "ignore")
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"nepodařilo se stáhnout {url}")


def fomc() -> set[str]:
    dny = set()
    stranky = [f"https://www.federalreserve.gov/monetarypolicy/fomchistorical{r}.htm" for r in range(OD, 2021)]
    stranky.append("https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm")
    for url in stranky:
        for d in re.findall(r"monetary/?(\d{8})a\.htm", stahni(url)):
            # jen prohlášení po zasedání; kalendářní oznámení Fedu (např. 20261112a) mají jiný text, filtr níže
            dny.add(f"{d[:4]}-{d[4:6]}-{d[6:]}")
    return dny


def vintage(seid: str) -> list[str]:
    """Data vintage = dny zveřejnění. Opravné vintage do 5 dnů po předchozím (např. NFP 2020-05-11) vynechány."""
    from datetime import date
    t = stahni(f"https://alfred.stlouisfed.org/series/downloaddata?seid={seid}")
    dny, posledni = [], None
    for d in sorted(set(re.findall(r"(?:value=\"|>)(\d{4}-\d{2}-\d{2})", t))):
        dd = date.fromisoformat(d)
        if posledni is None or (dd - posledni).days > 5:
            dny.append(d)
        posledni = dd
    return dny


def main() -> int:
    # Prohlášení Fedu, která nejsou rozhodnutím FOMC o politice (ověřeno podle titulků stránek federalreserve.gov 21. 12. 2026):
    # 2010-05-09 swapové linky (neděle), 2019-10-11 implementace (repo), 2020-03-31 FIMA repo,
    # 2020-08-27 a 2025-08-22 revize dlouhodobého rámce. (2020-03-23 = „FOMC statement“, zůstává FOMC.)
    jine = {"2010-05-09", "2019-10-11", "2020-03-31", "2020-08-27", "2025-08-22"}
    radky = []
    for d in sorted(fomc()):
        if f"{OD}-01-01" <= d <= f"{DO}-12-31":
            typ = "FED_jine" if d in jine else "FOMC"
            radky.append((d, typ, "14:00" if d >= "2013-01-01" else "14:00 (ODHAD)"))
    for seid, typ in (("CPIAUCNS", "CPI"), ("PAYEMS", "NFP")):
        for d in vintage(seid):
            if f"{OD}-01-01" <= d <= f"{DO}-12-31":
                radky.append((d, typ, "08:30"))
    radky.sort()
    VYSTUP.parent.mkdir(exist_ok=True)
    with VYSTUP.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datum", "typ", "cas_ny"])
        w.writerows(radky)
    for typ in ("FOMC", "CPI", "NFP"):
        n = sum(1 for r in radky if r[1] == typ)
        print(f"{typ}: {n} dní")
    print(f"zapsáno {VYSTUP}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
