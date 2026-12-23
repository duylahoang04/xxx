"""10 signálů z TikToku na 10 největších kryptech, Nasdaqu, zlatu, DAX, Dow a EUR/USD (15 min, výstup po 2 h). Popisné, nic se neladí.
python scripts/krypto_10_signalu_trhy.py <složka s krypto 5m>"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from krypto_10_signalu import JM, signaly, svicky, vysledek

K = Path(sys.argv[1]); P = Path("/mnt/project-files/data")
# náklady tam i zpět v bp: krypto 2×0,05 % taker (autor); ostatní řádově podle docs/ftmo-spready.md (ODHAD)
T = [(m, K / f"5m_{m}.parquet", 10.0) for m in "BTC ETH BNB XRP SOL TRX HYPE ZEC DOGE XMR".split()] + [
    ("Nasdaq", P / "nq_1m_2010-2026_adj.parquet", 1.0), ("Zlato", P / "s17/gc_1m.parquet", 1.5), ("DAX", P / "s31/ger40_plny_1m_utc.parquet", 1.0),
    ("Dow", P / "s24/ym_1m.parquet", 1.0), ("EURUSD", P / "s28/eurusd_1m_2012_2026.parquet", 1.0)]


def jeden(a):
    jm, f, nak = a; d = pd.read_parquet(f)
    if "t" not in d:
        d = d.reset_index(drop=not isinstance(d.index, pd.DatetimeIndex)); d.columns = [str(c).lower() for c in d.columns]
        cas = next(c for c in d.columns if c in ("t", "ts", "ts_event", "time", "datetime", "cas", "index", "timestamp", "date"))
        d = d.rename(columns={cas: "t", "open": "o", "high": "h", "low": "l", "close": "c"})
    d["t"] = pd.to_datetime(d.t, utc=True); d = svicky(d[d.t >= "2020-01-01"][["t", "o", "h", "l", "c"]], 15); S = signaly(d)
    return [(jm, j, *vysledek(d, S[j], 8, 15), nak) for j in JM]


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex: r = pd.DataFrame([x for y in ex.map(jeden, T) for x in y], columns="trh signal n uspesnost hrube_bp t naklady".split())
    r["ciste_bp"] = r.hrube_bp - r.naklady; r.round(2).to_csv("vysledky/krypto_10_signalu_trhy.csv", index=False)
    for c in ("uspesnost", "hrube_bp", "t"): print(c); print(r.pivot(index="trh", columns="signal", values=c).loc[[x[0] for x in T], JM].round(1).to_string())
    print("čistě kladné s t čistého > 2:"); r["t_c"] = r.t * r.ciste_bp / r.hrube_bp; print(r[(r.ciste_bp > 0) & (r.t_c > 2)].to_string())
