"""HistData ropa (WTIUSD, BCOUSD), minutové nabídkové ceny, zdarma. Ceny se do repa nedávají (jen výzkum).
python3 scripts/data_histdata_ropa.py <složka> <par> <rok_od> <rok_do>   (rok 2026 po měsících 1–11)"""
import http.cookiejar, re, sys, time, urllib.parse, urllib.request, zipfile
from pathlib import Path
import pandas as pd
Z = "https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/"; UA = {"User-Agent": "Mozilla/5.0 (research script)"}; ZLOM = pd.Timestamp("2019-01-01")


def stahni(slozka, par, od, do):
    Path(slozka).mkdir(parents=True, exist_ok=True); op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    for r, m in [(r, None) for r in range(od, min(do, 2025) + 1)] + ([(2026, m) for m in range(1, 12)] if do >= 2026 else []):
        f = Path(slozka) / f"{par}_{r}{f'_{m:02d}' if m else ''}.zip"
        if f.exists() and f.stat().st_size > 5000: continue
        for pokus in range(3):
            try:
                u = f"{Z}{par}/{r}{f'/{m}' if m else ''}"; h = op.open(urllib.request.Request(u, headers=UA), timeout=60).read().decode("utf-8", "ignore")
                tk, dm = (re.search(rf'name="{k}"[^>]*value="([^"]+)"', h).group(1) for k in ("tk", "datemonth"))
                b = op.open(urllib.request.Request("https://www.histdata.com/get.php", data=urllib.parse.urlencode(dict(tk=tk, date=r, datemonth=dm, platform="ASCII", timeframe="M1", fxpair=par.upper())).encode(), headers={**UA, "Referer": u}), timeout=120).read()
                f.write_bytes(b); print(f.name, len(b), flush=True); break
            except Exception as e: print("znovu", par, r, m, repr(e)[:100], flush=True); time.sleep(4)  # noqa: BLE001
        time.sleep(1.5)


def do_utc(x):
    """Do 2018 letní čas podle USA, od 2019 podle Evropy (stejné zjištění jako u indexů a měn HistData)."""
    k = dict(ambiguous="NaT", nonexistent="NaT"); s = x < ZLOM
    return x[s].tz_localize("America/New_York", **k).tz_convert("UTC").append((x[~s] + pd.Timedelta(hours=5)).tz_localize("Europe/London", **k).tz_convert("UTC"))


def nacti(slozka, par, od, do):
    o = []
    for p in sorted(Path(slozka).glob(f"{par}_*.zip")):
        if not int(od[:4]) <= int(p.stem.split("_")[1]) <= int(do[:4]): continue
        z = zipfile.ZipFile(p); n = [x for x in z.namelist() if x.endswith(".csv")][0]; o.append(pd.read_csv(z.open(n), sep=";", header=None, usecols=range(5), names=["t", "o", "h", "l", "c"]))
    d = pd.concat(o); d.index = pd.DatetimeIndex(pd.to_datetime(d.pop("t"), format="%Y%m%d %H%M%S")); d = d.sort_index(); d.index = do_utc(d.index); d = d[d.index.notna()]
    d = d[~d.index.duplicated()].sort_index()[od:do]; d["v"] = 1.0; d["c_raw"] = d.c; d["kontrakt"] = 1.0; return d


if __name__ == "__main__":
    stahni(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
