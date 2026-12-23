"""Číselný předpovídač pro Metaculus Market Pulse: rozdělení ceny za 10 obchodních dní, bez AI a bez kreditu.
Řady: VIX (maximum období), výnos 10letého dluhopisu, rozdíly výnosů NQ-ES, zlato-ES, ropa-ES, NVDA-MSFT, NVDA-AAPL.
  python prognozy/ciselny_model.py stahni            (Yahoo, US Treasury, SEC; vše zdarma)
  python prognozy/ciselny_model.py predpoved         (kvantily z posledních dat)
Směr se nepředpovídá, jen šířka. Předregistrace a test: docs/market-pulse-model.md"""
import io, json, os, sys, time, urllib.request
import numpy as np, pandas as pd
from scipy import stats

DATA = os.environ.get("MP_DATA", "/mnt/project-files/data/market_pulse")
H = 10
YAHOO = {"VIX": "^VIX", "NQ": "NQ=F", "ES": "ES=F", "GC": "GC=F", "CL": "CL=F", "NVDA": "NVDA", "MSFT": "MSFT", "AAPL": "AAPL"}
CIK = {"NVDA": "0001045810", "MSFT": "0000789019", "AAPL": "0000320193"}
DVOJICE = {"NQ-ES": ("NQ", "ES"), "GC-ES": ("GC", "ES"), "CL-ES": ("CL", "ES"), "NVDA-MSFT": ("NVDA", "MSFT"), "NVDA-AAPL": ("NVDA", "AAPL")}
RADY = ["VIX", "UST10", *DVOJICE]


def _get(u, ua="Mozilla/5.0"):
    for i in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": ua}), timeout=60).read()
        except Exception:
            if i == 3: raise
            time.sleep(2 ** (i + 1))


def stahni():
    ted = int(time.time()); s = {}
    for k, t in YAHOO.items():
        j = json.loads(_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t.replace('^', '%5E')}?period1=1104537600&period2={ted}&interval=1d"))["chart"]["result"][0]
        q = j["indicators"]["quote"][0]; ix = (pd.to_datetime(j["timestamp"], unit="s", utc=True).tz_convert("America/New_York")).tz_localize(None).normalize()
        zav = j["indicators"].get("adjclose", [{}])[0].get("adjclose") or q["close"]
        s[k] = pd.Series(zav, ix, dtype=float)
        if k == "VIX": s["VIX_max"] = pd.Series(q["high"], ix, dtype=float)
    r = []
    for y in range(2005, pd.Timestamp.now().year + 1):
        a = pd.read_csv(io.BytesIO(_get(f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type=daily_treasury_yield_curve&field_tdr_date_value={y}&_format=csv")))
        r.append(pd.Series(a["10 Yr"].values, pd.to_datetime(a["Date"])))
    s["UST10"] = pd.concat(r).sort_index()
    s = {k: v.dropna()[lambda x: ~x.index.duplicated(keep="last")] for k, v in s.items()}
    d = pd.DataFrame(s); d = d[d.ES.notna() & d.NVDA.notna()]  # jen dny, kdy jede burza v New Yorku
    d.ffill(limit=3).to_csv(f"{DATA}/ceny.csv")
    vys = []
    for k, c in CIK.items():  # dny výsledků hospodaření = formulář 8-K, bod 2.02
        j = json.loads(_get(f"https://data.sec.gov/submissions/CIK{c}.json", "research-script")); casti = [j["filings"]["recent"]]
        casti += [json.loads(_get(f"https://data.sec.gov/submissions/{f['name']}", "research-script")) for f in j["filings"]["files"]]
        for f in casti:
            vys += [(k, a[:10]) for a, t, i in zip(f["acceptanceDateTime"], f["form"], f["items"]) if t == "8-K" and "2.02" in i]
    pd.DataFrame(sorted(set(vys)), columns=["firma", "den"]).to_csv(f"{DATA}/vysledky_firem.csv", index=False)


def nacti(do=None):
    d = pd.read_csv(f"{DATA}/ceny.csv", index_col=0, parse_dates=True); v = pd.read_csv(f"{DATA}/vysledky_firem.csv", parse_dates=["den"])
    return (d if do is None else d[:do]), v


def rada(d, v, jm):
    """x = denní změna, y = výsledek za H dní (NaN, když ještě není znám), p = známé vlastnosti v den předpovědi."""
    p = {"lvix": np.log(d.VIX)}
    if jm == "VIX":
        x = np.log(d.VIX).diff(); y = np.log(d.VIX_max[::-1].rolling(H).max()[::-1].shift(-1) / d.VIX)
    elif jm == "UST10":
        x = d.UST10.diff() * 100; y = (d.UST10.shift(-H) - d.UST10) * 100
    else:
        a, b = DVOJICE[jm]; x = (d[a].pct_change() - d[b].pct_change()) * 100
        y = ((d[a].shift(-H) / d[a]) - (d[b].shift(-H) / d[b])) * 100
        for f in (a, b):
            if f in CIK:  # výsledky vyjdou v období: vyhlášené ode dne předpovědi (po zavření) do předposledního dne
                e = v[v.firma == f].den.values; i = d.index.values
                # konec okna: H-tý obchodní den; pro budoucnost ~14 kalendářních dní
                k = np.r_[i[H - 1:], i[-(H - 1):] + np.timedelta64(13, "D")][:len(i)]
                p["vysl_" + f] = pd.Series((np.searchsorted(e, k, "right") - np.searchsorted(e, i, "left") > 0).astype(float), d.index)
    return x, y, pd.DataFrame(p)


def vlastnosti(x, p, okna=(5, 22, 250), vix=True):
    r = {f"h{n}": np.log((x.clip(-25, 25) ** 2).rolling(n).mean() + 1e-8) for n in okna}
    z = pd.DataFrame(r)
    return z.join(p if vix else p.drop(columns="lvix"))


def cdf_modelu(d, v, jm, t, mrizka, okna=(5, 22, 250), vix=True, h=0.3, mix=0.02):
    """Distribuční funkce výsledku na mřížce (jednotky y). t = pořadí dne předpovědi; používá jen výsledky známé do dne t."""
    x, y, p = rada(d, v, jm); znam = slice(260, t - H + 1); yk = y.values[znam]
    if jm == "VIX":  # podobné dny: váha podle blízkosti úrovně VIX, tvar bez předpokladů
        l = p.lvix.values; w = np.exp(-.5 * ((l[znam] - l[t]) / h) ** 2); ok = np.isfinite(yk); w = w[ok] / w[ok].sum(); yk = yk[ok]
        F = (w[:, None] * stats.norm.cdf((mrizka - yk[:, None]) / .03)).sum(0)
    else:
        X = vlastnosti(x, p, okna, vix).values; X = np.column_stack([np.ones(len(X)), X]); ok = np.isfinite(yk) & np.isfinite(X[znam]).all(1)
        # cíl regrese: ln součtu čtverců denních změn v budoucím okně, robustnější než y²
        ry = np.log((x.clip(-25, 25) ** 2)[::-1].rolling(H).sum()[::-1].shift(-1).values + 1e-8)[znam]; ok &= np.isfinite(ry)
        b = np.linalg.lstsq(X[znam][ok], ry[ok], rcond=None)[0]
        z = yk[ok] / np.exp(X[znam][ok] @ b / 2); s = np.exp(X[t] @ b / 2)
        df, _, sc = stats.t.fit(z[-2500:][::5], floc=0) if len(z) > 500 else (5, 0, z.std() * .77)
        F = stats.t.cdf(mrizka / (s * sc), max(df, 2.5))
    sir = mrizka[-1] - mrizka[0]
    return (1 - mix) * F + mix * np.clip((mrizka - mrizka[0]) / sir, 0, 1)


def mrizka(jm, posl):
    """Hranice 200 přihrádek jako na Metaculus (převedené na jednotky y) a přepočet zpět na jednotky otázky."""
    if jm == "VIX": g = np.linspace(10, 50, 201); return np.log(g / posl), g
    if jm == "UST10": g = np.linspace(-1, 1, 201) + round(posl, 2) + .005; return (g - posl) * 100, g
    m = {"NQ-ES": 5, "GC-ES": 10, "CL-ES": 25}.get(jm, 15); g = np.linspace(-m, m, 201); return g, g


def pro_otazku(jm, dolni, horni, d=None, v=None):
    """Pro bota: 201 hodnot distribuční funkce na mřížce otázky [dolni, horni] v jejích jednotkách (obě hranice otevřené)."""
    if d is None: d, v = nacti()
    g = np.linspace(dolni, horni, 201); y = np.log(g / d.VIX.iloc[-1]) if jm == "VIX" else (g - d.UST10.iloc[-1]) * 100 if jm == "UST10" else g
    return cdf_modelu(d, v, jm, len(d) - 1, y)


def predpoved():
    d, v = nacti(); t = len(d) - 1; print("poslední den dat:", d.index[-1].date(), "| výsledky firem v příštích 2 týdnech je nutné doplnit ručně do vysledky_firem.csv")
    for jm in RADY:
        gy, g = mrizka(jm, d["VIX" if jm == "VIX" else "UST10"].iloc[-1]); F = cdf_modelu(d, v, jm, t, gy)
        print(f"{jm:10}", {q: round(float(np.interp(q, F, g)), 2) for q in (.05, .25, .5, .75, .95)})


if __name__ == "__main__":
    {"stahni": stahni, "predpoved": predpoved}[sys.argv[1]]()
