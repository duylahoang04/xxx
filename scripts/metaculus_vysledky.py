"""Je předpovídání AI dovednost, nebo náhoda? Skutečné výsledky a výplaty turnajů botů Metaculus z veřejného API (bez přihlášení).

Měří: (1) kolik se vyplácí, (2) jestli stejní boti vyhrávají znovu, (3) kolik by dostal základní bot Metaculus s jedním dotazem.
Spuštění: python3 scripts/metaculus_vysledky.py  → vysledky/metaculus_vysledky.json
"""
import json
import statistics as st
import urllib.request
from datetime import datetime, timezone

import pandas as pd

API = "https://www.metaculus.com/api/"
SEZONY = ["fall-aib-2025", "spring-aib-2026", "summer-futureeval-2026", "fall-futureeval-2026"]
TRHY = ["market-pulse-26q1", "market-pulse-26q2", "market-pulse-26q3", "market-pulse-26q4"]


def nacti(cesta):
    r = urllib.request.Request(API + cesta, headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(r, timeout=60))


def zebricek(slug):
    t = nacti(f"projects/tournaments/{slug}/")
    z = nacti(f"leaderboards/project/{t['id']}/")
    z = z[0] if isinstance(z, list) else z
    f = pd.DataFrame([dict(jmeno=e["user"]["username"], skore=e["score"], otazek=e["contribution_count"] or 0, cena=e.get("prize") or 0)
                      for e in z["entries"] if e["user"]]).set_index("jmeno")
    f["metac"] = f.index.str.startswith("metac-")
    return f, bool(z["finalized"])


def main():
    out = {"stazeno_utc": datetime.now(timezone.utc).isoformat(timespec="minutes"), "vyplaty": {}, "vytrvalost": {}, "zakladni_boti": {}}
    data = {}
    for s in SEZONY + TRHY:
        f, konec = zebricek(s)
        data[s] = f
        h = f[~f.metac]
        ceny = sorted(h.cena[h.cena > 0], reverse=True)
        out["vyplaty"][s] = dict(ukonceno=konec, soutezicich=len(h), s_cenou=len(ceny), nejvyssi=round(ceny[0]), median_s_cenou=round(st.median(ceny)),
                                 desaty=round(ceny[9]))
    for a, b in zip(SEZONY[:-1], SEZONY[1:]):
        A, B = (x[(~x.metac) & (x.otazek > .3 * x.otazek.max())] for x in (data[a], data[b]))
        j = A.join(B, lsuffix="_a", rsuffix="_b", how="inner")
        out["vytrvalost"][f"{a} -> {b}"] = dict(spolecnych=len(j), poradova_korelace=round(j.skore_a.corr(j.skore_b, method="spearman"), 2),
                                                s_cenou=int((j.cena_a > 0).sum()), s_cenou_znovu=int(((j.cena_a > 0) & (j.cena_b > 0)).sum()))
    for s in SEZONY:  # cena je úměrná druhé mocnině skóre, základní boti ji nedostávají, proto přepočet
        f = data[s]
        h = f[~f.metac]
        c = h.cena.max() / h.skore.max() ** 2
        m = f[f.metac & (f.otazek > .5 * f.otazek.max())]
        out["zakladni_boti"][s] = {k: round(c * max(v, 0) ** 2) for k, v in m.skore.sort_values(ascending=False).head(15).items()}
    json.dump(out, open("vysledky/metaculus_vysledky.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in ("vyplaty", "vytrvalost")}, ensure_ascii=False, indent=1))
    for s, d in out["zakladni_boti"].items():
        v = sorted(d.values())
        print(s, "základní boti (nejlepších 15) medián", st.median(v), "rozsah", v[0], v[-1])


if __name__ == "__main__":
    main()
