"""Zdarma stažení krypto dat z data.binance.vision (perpetual futures USDT-M).

python scripts/data_krypto.py 5m <cíl> BTC ETH ...     svíčky 5 min -> <cíl>/5m_<MINCE>.parquet
python scripts/data_krypto.py funding <cíl> BTC ...    funding
python scripts/data_krypto.py metrics <cíl> BTC ...    otevřené pozice (OI) po 5 min, denní soubory
python scripts/data_krypto.py vesmir <cíl>              5min svíčky + OI jen pro měsíce, kdy mince byla v tehdejší top 10 (od 12/2021)
python scripts/data_krypto.py 1d <cíl> VSE             denní svíčky všech perpetualů včetně už stažených z burzy (bez survivorship biasu)
"""
import io, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd, requests

S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
B = "https://data.binance.vision/"
ses = requests.Session(); ses.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=90, max_retries=4))
SL = ["t", "o", "h", "l", "c", "v", "tc", "qv", "n", "tb", "tbq", "x"]


def seznam(prefix, delim=False):
    out, marker = [], ""
    while True:
        r = ses.get(S3, params={"prefix": prefix, "marker": marker, **({"delimiter": "/"} if delim else {})}, timeout=60).content.decode("utf-8")
        k = re.findall(r"<CommonPrefixes><Prefix>([^<]*)</Prefix>" if delim else r"<Key>([^<]*?\.zip)</Key>", r)
        out += k
        if "<IsTruncated>true" not in r: return out
        marker = re.search(r"<NextMarker>(.*?)</NextMarker>", r)
        marker = marker.group(1) if marker else re.findall(r"<Key>(.*?)</Key>", r)[-1]


def csv(key, names=None):
    b = ses.get(B + key, timeout=90); b.raise_for_status()
    raw = zipfile.ZipFile(io.BytesIO(b.content)); raw = raw.read(raw.namelist()[0])
    if names is None: return pd.read_csv(io.BytesIO(raw))
    return pd.read_csv(io.BytesIO(raw), header=0 if raw[:4] == b"open" else None, names=names)


def klice(druh, sym):
    if druh == "metrics": return seznam(f"data/futures/um/daily/metrics/{sym}/")
    if druh == "funding": return seznam(f"data/futures/um/monthly/fundingRate/{sym}/")
    m = seznam(f"data/futures/um/monthly/klines/{sym}/{druh}/")
    posl = max(re.findall(r"(\d{4}-\d\d)\.zip", " ".join(m)), default="0")
    d = [k for k in seznam(f"data/futures/um/daily/klines/{sym}/{druh}/") if k[-14:-7] > posl] if druh == "5m" else []  # denní panel končí posledním celým měsícem
    return m + d


def stahni(druh, sym, ex):
    ks = klice(druh, sym)
    if not ks: return None
    df = pd.concat(ex.map(lambda k: csv(k, SL if druh in ("5m", "1d") else None), ks), ignore_index=True)
    if druh in ("5m", "1d"):
        df = df.drop(columns=["tc", "x"]); df["t"] = pd.to_datetime(df.t, unit="ms", utc=True)
        return df.drop_duplicates("t").sort_values("t").reset_index(drop=True)
    return df


if __name__ == "__main__":
    druh, cil, *mince = sys.argv[1:]
    cil = Path(cil); cil.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(64) as ex, ThreadPoolExecutor(24) as sy:
        if druh == "vesmir":
            from krypto_vesmir import nacti, vesmir
            U = vesmir(*nacti(cil)[:2]); U = U[(U.index.day == 2) & (U.index >= "2021-12-01")]
            mm = [(s, t.strftime("%Y-%m")) for s in U.columns for t in U.index[U[s]]]
            km = sorted({(s, m) for s, x in mm for m in (x, str(pd.Period(x) - 1))})
            def bezp(k, n=None):
                try: return csv(k, n).assign(s=k.split("/")[5])
                except requests.HTTPError: return None
            sv = [x for x in ex.map(lambda a: bezp(f"data/futures/um/monthly/klines/{a[0]}/5m/{a[0]}-5m-{a[1]}.zip", SL), km) if x is not None]
            sv = pd.concat(sv, ignore_index=True); sv["t"] = pd.to_datetime(sv.t, unit="ms", utc=True)
            sv[["t", "s", "o", "h", "l", "c", "qv", "tbq"]].to_parquet(cil / "vesmir_5m.parquet"); print("svíčky", len(sv), flush=True)
            dny = [f"data/futures/um/daily/metrics/{s}/{s}-metrics-{d.date()}.zip" for s, x in mm for d in pd.date_range(x, pd.Period(x).end_time.normalize())]
            oi = [x[["create_time", "symbol", "sum_open_interest"]] for x in ex.map(bezp, dny) if x is not None]
            print("OI dní", len(oi), "z", len(dny)); pd.concat(oi, ignore_index=True).to_parquet(cil / "vesmir_oi.parquet")
        elif mince == ["VSE"]:
            syms = [p.split("/")[-2] for p in seznam(f"data/futures/um/monthly/klines/", True)]
            syms = [s for s in syms if s.endswith("USDT")]
            r = [d.assign(s=s) for s, d in zip(syms, sy.map(lambda s: stahni(druh, s, ex), syms)) if d is not None]
            pd.concat(r, ignore_index=True).to_parquet(cil / f"{druh}_vse.parquet"); print(len(r), "trhů")
        else:
            for m, d in zip(mince, sy.map(lambda m: stahni(druh, m + "USDT", ex), mince)):
                if d is None: print(m, "nic"); continue
                d.to_parquet(cil / f"{druh}_{m}.parquet"); print(m, len(d), flush=True)
