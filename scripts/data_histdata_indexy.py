"""HistData indexy (M1 bid, zdarma; GRXEUR = GER40/DAX, UKXGBP, FRXEUR, ETXEUR, JPXJPY, HKXHKD, AUXAUD) -> parquet. Stáhne roky 2010–2025 a měsíce 1–11/2026 (formulář webu, pauza mezi soubory).
Čas: HistData = „EST“, ve skutečnosti s letním časem (do 2018 podle USA, od 2019 podle Evropy) – ověřit přes otevření burzy.
Převod na UTC a vyřazení cizích dat: scripts/data_indexy_cisti.py.
python3 scripts/data_histdata_indexy.py <složka na zipy> [grxeur ukxgbp …]
"""
import http.cookiejar, re, sys, time, urllib.parse, urllib.request, zipfile
from pathlib import Path
import pandas as pd

CIL = Path("/mnt/project-files/data/s29")
ZAKL = "https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/"
UA = {"User-Agent": "Mozilla/5.0 (research script)"}


def stahni(slozka, par):
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    ukoly = [(str(r), None) for r in range(2010, 2026)] + [("2026", str(k)) for k in range(1, 12)]
    for rok, mes in ukoly:
        f = Path(slozka) / f"{par}_{rok}{('_' + mes.zfill(2)) if mes else ''}.zip"
        if f.exists() and f.stat().st_size > 10000:
            continue
        url = ZAKL + par + "/" + rok + ("/" + mes if mes else "")
        try:
            h = op.open(urllib.request.Request(url, headers=UA), timeout=60).read().decode("utf-8", "ignore")
            tk = re.search(r'name="tk"[^>]*value="([^"]+)"', h).group(1)
            dm = re.search(r'name="datemonth"[^>]*value="([^"]+)"', h).group(1)
            data = urllib.parse.urlencode(dict(tk=tk, date=rok, datemonth=dm, platform="ASCII", timeframe="M1", fxpair=par.upper())).encode()
            b = op.open(urllib.request.Request("https://www.histdata.com/get.php", data=data, headers={**UA, "Referer": url}), timeout=120).read()
            f.write_bytes(b); print(f.name, len(b), flush=True)
        except Exception as e:  # noqa: BLE001
            print("CHYBA", rok, mes, repr(e)[:200], flush=True)
        time.sleep(4)


def preved(slozka, par):
    fr = []
    for f in sorted(Path(slozka).glob(f"{par}_*.zip")):
        z = zipfile.ZipFile(f); n = [x for x in z.namelist() if x.endswith(".csv")][0]
        fr.append(pd.read_csv(z.open(n), sep=";", header=None, usecols=range(5), names=["t", "o", "h", "l", "c"]))
    d = pd.concat(fr); x = pd.DatetimeIndex(pd.to_datetime(d.pop("t"), format="%Y%m%d %H%M%S"))
    d.index = x; d = d[~d.index.duplicated()].sort_index()
    return d


if __name__ == "__main__":
    s = sys.argv[1]; Path(s).mkdir(parents=True, exist_ok=True)
    CIL.mkdir(exist_ok=True, parents=True)
    for par in sys.argv[2:] or ["grxeur"]:
        stahni(s, par); d = preved(s, par)
        d.to_parquet(CIL / f"{par}_1m_2010_2026_puvodni_cas.parquet"); print(par, len(d), d.index[0], d.index[-1], flush=True)
