"""Ceny SPY a QQQ minutu po signálu (pro zpožděné plnění v testu J1). python3 scripts/data_etf_zpozdeni.py ADRESAR OD_ROK DO_ROK
Stejný zdroj a stejné pravidlo jako data_akcie_denni.py: poslední cena PŘED časem t."""
import sys, os, time, subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import time as T
import polars as pl
OUT, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])


def mesic(ym):
    y, m = ym; o = f"{OUT}/e_{y}-{m:02d}.parquet"; raw = f"{OUT}/raw_{y}-{m:02d}.parquet"
    if os.path.exists(o): return
    try:
        u = f"https://huggingface.co/datasets/mito0o852/OHLCV-1m/resolve/main/data/ohlcv_{y}-{m:02d}.parquet"
        for k in range(5):
            if subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", raw, u]).returncode == 0: break
            time.sleep(10 * (k + 1))
        c = lambda t: pl.col("close").filter(pl.col("h") < t).last()
        d = (pl.scan_parquet(raw).filter(pl.col("ticker").is_in(["SPY", "QQQ", "QQQQ"])).with_columns(t=pl.col("timestamp").dt.convert_time_zone("America/New_York"))
             .with_columns(den=pl.col("t").dt.date(), h=pl.col("t").dt.time()).filter((pl.col("h") >= T(9, 30)) & (pl.col("h") < T(16, 0)) & (pl.col("close") > 0)).sort("timestamp")
             .group_by("ticker", "den").agg(n=pl.len(), z1000=c(T(10, 1)), z1200=c(T(12, 1)), z1530=c(T(15, 31)), z1005=c(T(10, 6)), z1205=c(T(12, 6)), z1535=c(T(15, 36)), z1558=c(T(15, 58)))
             .sort("ticker", "den").collect(engine="streaming")); d.write_parquet(o)
    except Exception as e: print("CHYBA", y, m, str(e)[:200], flush=True)
    if os.path.exists(raw): os.remove(raw)


with ThreadPoolExecutor(3) as ex: list(ex.map(mesic, [(y, m) for y in range(A, B + 1) for m in range(1, 13) if (y, m) <= (2026, 3)]))
