"""Minutové ceny všech US akcií (Hugging Face mito0o852/OHLCV-1m, licence neuvedena -> jen výzkum, data nedávat do repa)
-> denní tabulka s cenami v pevných časech New Yorku. Zahrnuje i zaniklé firmy. Ceny NEJSOU očištěné o splity.
python3 scripts/data_akcie_denni.py VYSTUP OD_ROK DO_ROK  (stahuje měsíc po měsíci a surová data maže)"""
import sys, os, time, subprocess
import polars as pl
from datetime import time as T
OUT, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for y in range(A, B + 1):
    for m in range(1, 13):
        if (y, m) > (2026, 3): break
        o = f"{OUT}/d_{y}-{m:02d}.parquet"
        if os.path.exists(o): continue
        raw = f"{OUT}/raw_{y}-{m:02d}.parquet"; u = f"https://huggingface.co/datasets/mito0o852/OHLCV-1m/resolve/main/data/ohlcv_{y}-{m:02d}.parquet"
        for k in range(5):
            if subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", raw, u]).returncode == 0: break
            time.sleep(10 * (k + 1))
        try:
            q = (pl.scan_parquet(raw).with_columns(t=pl.col("timestamp").dt.convert_time_zone("America/New_York"))
                 .with_columns(den=pl.col("t").dt.date(), h=pl.col("t").dt.time()).filter((pl.col("h") >= T(9, 30)) & (pl.col("h") < T(16, 0)) & (pl.col("close") > 0)).sort("timestamp"))
            c = lambda t: pl.col("close").filter(pl.col("h") < t).last()      # poslední cena PŘED časem t
            g = q.group_by("ticker", "den").agg(o=pl.col("open").first(), hi=pl.col("high").max(), lo=pl.col("low").min(), c=pl.col("close").last(), v=pl.col("volume").sum(),
                usd=(pl.col("volume") * pl.col("close")).sum(), n=pl.len(), v5=pl.col("volume").filter(pl.col("h") < T(9, 35)).sum(), v30=pl.col("volume").filter(pl.col("h") < T(10, 0)).sum(),
                p0935=c(T(9, 35)), p1000=c(T(10, 0)), p1200=c(T(12, 0)), p1530=c(T(15, 30)), p1550=c(T(15, 50)), t_posl=pl.col("h").last())
            d = g.filter((pl.col("usd") > 1e6) & (pl.col("n") > 100)).sort("ticker", "den").collect(engine="streaming"); d.write_parquet(o); print(y, m, d.shape, d["ticker"].n_unique(), d["den"].n_unique(), flush=True)
        except Exception as e: print("CHYBA", y, m, str(e)[:200], flush=True)
        if os.path.exists(raw): os.remove(raw)
