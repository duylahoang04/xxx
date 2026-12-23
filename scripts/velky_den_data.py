"""Data pro test „bude dnes velký den?“ (docs/velky-den-prereg.md). Vše známé do 9:20 New York.

ceny()   … Nasdaq (noční pohyb do 9:20, pohyb 9:30–16:00), VIX z předchozího dne (Cboe), kalendář FOMC/CPI/NFP
zpravy() … titulky z GDELT GKG 2.1, soubory s razítkem 8:15–9:15 NY (GDELT je zapsal tehdy, zpětně se nemění)
"""
import concurrent.futures as cf, html, io, json, re, sys, urllib.request, zipfile
from pathlib import Path

import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent
DATA = Path("/mnt/project-files/data"); VYST = DATA / "velky_den"
PRAH = 0.01  # velký den = |zavírací / otevírací − 1| ≥ 1 %
CASY = ("08:15", "08:30", "08:45", "09:00", "09:15")
# dva stupně důležitosti: celý trh, pak velká témata; tickery typu (NASDAQ:XYZ) a právní reklamy ven
A = re.compile(r"(?i)stock futures|futures (rise|fall|slip|gain|drop|climb|edge|jump|tumble|slide|hover|steady|mixed|point|higher|lower)|wall street|nasdaq (futures|100|composite)|s&p 500|dow (jones|futures)|stock market today|premarket|pre-market|markets wrap|stocks to watch")
B = re.compile(r"(?i)\bfed\b|federal reserve|powell|inflation|\bcpi\b|\bpce\b|payrolls|jobs report|jobless|\bgdp\b|tariffs?|treasury yields?|nvidia|semiconductor|chip (stocks|export)|rate (cut|hike)")
NE = re.compile(r"(?i)\((nasdaq|nyse|otc|bats)[a-z]*:|etf \(|shares (of|in)|stake|holdings|investor alert|class action|law firm|sensex|nifty|dividend|price target|bitcoin treasury|analysts? (thinks|say|predict)|analysts predicting|buy ratings?|strong buy|wall street favorites|is it a buy")


def ceny():
    d = pd.read_parquet(DATA / "nq_1m_2010-2026_adj.parquet", columns=["o", "c"]).tz_convert("America/New_York")
    h = d.index.strftime("%H:%M"); den = d.index.normalize().tz_localize(None)
    rth = (h >= "09:30") & (h < "16:00")
    g = d[rth].groupby(den[rth]); t = pd.DataFrame({"o": g.o.first(), "c": g.c.last(), "n": g.size(), "konec": g.apply(lambda x: x.index[-1].strftime("%H:%M"))})
    m = h == "09:20"; t["pred"] = pd.Series(d.o[m].values, den[m])  # otevření minuty 9:20 = cena v 9:20
    t = t[(t.konec == "15:59") & (t.n > 380)].dropna()
    t["noc"] = t.pred / t.c.shift() - 1; t["pohyb"] = t.c / t.o - 1; t["velky"] = (t.pohyb.abs() >= PRAH).astype(int)
    a = t.pohyb.abs().shift(); t["m1"], t["m5"], t["m22"] = a, a.rolling(5).mean(), a.rolling(22).mean(); t["podil250"] = t.velky.shift().rolling(250).mean()
    v = pd.read_csv(io.StringIO(_get("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv").decode()), index_col=0, parse_dates=True).CLOSE
    t["vix"] = v.shift().reindex(t.index)  # zavírací VIX předchozího dne
    k = pd.read_csv(K / "config" / "kalendar_historie.csv", parse_dates=[0]); k.columns = ["den", "co", "cas"]
    u = k.groupby("den").co.apply(lambda s: ",".join(sorted(set(s)))); t["udalost"] = u.reindex(t.index).fillna("")
    return t.dropna()


def _get(u):
    for i in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
        except Exception as e:
            if getattr(e, "code", 0) == 404 or i == 3: raise


def titulky(den):
    s = {}; chybi = 0
    for cas in CASY:
        u = pd.Timestamp(f"{den:%Y-%m-%d} {cas}", tz="America/New_York").tz_convert("UTC")
        try: z = zipfile.ZipFile(io.BytesIO(_get(f"https://storage.googleapis.com/data.gdeltproject.org/gdeltv2/{u:%Y%m%d%H%M}00.gkg.csv.zip")))
        except Exception: chybi += 1; continue
        for l in z.open(z.namelist()[0]):
            c = l.decode("utf-8", "ignore").split("\t"); m = re.search("<PAGE_TITLE>(.*?)</PAGE_TITLE>", c[26]) if len(c) > 26 else None
            if not m: continue
            x = re.sub(r"\s+", " ", html.unescape(m[1])).strip()[:130]
            if NE.search(x) or len(x) < 25: continue
            b = 2 * bool(A.search(x)) + bool(B.search(x))
            if b: s.setdefault(re.sub(r"\W", "", x.lower())[:45], (b, x))
    return dict(den=f"{den:%Y-%m-%d}", chybi=chybi, titulky=[x for _, x in sorted(s.values(), key=lambda p: -p[0])[:25]])


def zpravy(dny, vystup, limit_s=None):
    import time
    vystup = Path(vystup); hot = {json.loads(l)["den"] for l in vystup.open()} if vystup.exists() else set(); t0 = time.time()
    todo = [d for d in dny if f"{d:%Y-%m-%d}" not in hot]
    with cf.ProcessPoolExecutor(8) as p, vystup.open("a") as f:
        for r in p.map(titulky, todo): f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()


if __name__ == "__main__":
    t = ceny(); t.to_csv(VYST / "dny.csv")
    zpravy(list(t[sys.argv[1]:sys.argv[2]].index), sys.argv[3])
