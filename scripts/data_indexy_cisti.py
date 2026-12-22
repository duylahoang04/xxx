"""HistData indexy (bid, „původní čas“) -> čistá minutová data v UTC, jen správný index. python3 scripts/data_indexy_cisti.py
1) Čas: do 2018 přepíná letní čas podle USA (America/New_York), od 2019 podle Evropy (Europe/London − 5 h); web tvrdí „EST bez letního času“, neplatí.
2) Cizí data: každý den se porovná poslední cena domácí seance s oficiálním zavřením (Yahoo). Odchylka > 6 % = pod značkou je jiný index → den pryč.
   GRXEUR od 15. 6. 2020 do 3. 12. 2023 je ve skutečnosti Euro Stoxx 50 (tyhle dny doplní řadu EU50, kde ETXEUR končí 1. 2. 2019)."""
import json, urllib.request
from pathlib import Path
import numpy as np, pandas as pd

S = Path("/mnt/project-files/data/s29"); ZLOM = pd.Timestamp("2019-01-01")
TRHY = {  # název: (soubor, Yahoo, časová zóna, začátek, konec seance v minutách)
    "GER40": ("grxeur", "^GDAXI", "Europe/Berlin", 540, 1050), "FRA40": ("frxeur", "^FCHI", "Europe/Paris", 540, 1050),
    "UK100": ("ukxgbp", "^FTSE", "Europe/London", 480, 990), "EU50": ("etxeur", "^STOXX50E", "Europe/Berlin", 540, 1050),
    "HK50": ("hkxhkd", "^HSI", "Asia/Hong_Kong", 570, 960), "AUS200": ("auxaud", "^AXJO", "Australia/Sydney", 600, 960)}


def yahoo(s):
    f = S / f"yahoo_{s.strip('^')}.parquet"
    if not f.exists():
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(s)}?period1=1262304000&period2=1797000000&interval=1d"
        j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))["chart"]["result"][0]
        t = pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert(j["meta"]["exchangeTimezoneName"]).tz_localize(None).normalize()
        pd.DataFrame(dict(c=j["indicators"]["quote"][0]["close"]), index=t).dropna().to_parquet(f)
    y = pd.read_parquet(f).c; return y[~y.index.duplicated()]


def do_utc(x):
    k = dict(ambiguous="NaT", nonexistent="NaT"); st = x < ZLOM
    return x[st].tz_localize("America/New_York", **k).tz_convert("UTC").append((x[~st] + pd.Timedelta(hours=5)).tz_localize("Europe/London", **k).tz_convert("UTC"))


def nacti(par):
    d = pd.read_parquet(S / f"{par}_1m_2010_2026_puvodni_cas.parquet"); d.index = do_utc(d.index); d = d[d.index.notna()]
    d = d[~d.index.duplicated()].sort_index(); d["v"] = 1.0; d["c_raw"] = d.c; d["kontrakt"] = 1; return d


def zavreni(d, tz, a, b):
    lo = d.index.tz_convert(tz); mn = lo.hour * 60 + lo.minute; k = (mn >= a) & (mn < b)
    return d.c[k].groupby(lo[k].tz_localize(None).normalize()).last()


def cisti(nazev, uloz=True):
    par, ya, tz, a, b = TRHY[nazev]; y = yahoo(ya); casti = [nacti(par)] + ([nacti("grxeur")] if nazev == "EU50" else [])
    out = []
    for d in casti:
        z = zavreni(d, tz, a, b); q = (z / y.reindex(z.index) - 1); dob = q.index[(q.abs() <= 0.06)]
        den = d.index.tz_convert(tz).tz_localize(None).normalize(); out.append(d[den.isin(dob)]); print(f"{nazev} {par}: dní {len(z)}, ponecháno {len(dob)}, bez Yahoo {int(q.isna().sum())}, cizí {int((q.abs() > .06).sum())}")
    d = pd.concat(out).sort_index(); d = d[~d.index.duplicated()]; d.index.name = "t"
    if uloz:
        d.to_parquet(S / f"{nazev.lower()}_1m_utc.parquet")
    z = zavreni(d, tz, a, b); r = pd.concat([z.pct_change(), y.reindex(z.index).pct_change()], axis=1).dropna()
    r = r[(r.abs() < .2).all(axis=1)]
    print(f"   korelace denních výnosů s Yahoo {r.corr().iloc[0, 1]:.3f}, medián |odchylky zavření| {((z / y.reindex(z.index) - 1).abs().median()) * 1e4:.1f} bp, dny po letech {z.groupby(z.index.year).size().to_dict()}")
    # kontrola hodin: ve které půlhodině místního času skočí rozpětí (musí být otevření) – po letech
    lo = d.index.tz_convert(tz); m = lo.hour * 60 + lo.minute; k = (m >= a - 90) & (m <= a + 60)
    x = ((d.h / d.l - 1)[k]).groupby([lo[k].year, m[k]]).mean().unstack(); print("   nejživější minuta u otevření:", {int(r_): f"{int(v) // 60}:{int(v) % 60:02d}" for r_, v in x.idxmax(axis=1).items()})
    return d


if __name__ == "__main__":
    for n in TRHY:
        cisti(n)
