"""Vývoj S32 podle docs/vyvoj-s32-plan.md. python3 scripts/s32_vyvoj.py   (stupeň 1 a 2, žádný Nasdaq od 2019)"""
import json, sys, warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, s32_motor as E, strazce_dat as SD, data_indexy_cisti as DC  # noqa: E402

PLAN = "docs/vyvoj-s32-plan.md"; BP = 0.35e-4; OD, DO, IS = pd.Timestamp("2010-12-01"), pd.Timestamp("2025-11-30"), pd.Timestamp("2018-12-31")
F = "/mnt/project-files/data/"; KODY = [f"V{i}" for i in range(1, 9)]
CIZI = ["GER40", "FRA40", "UK100", "HK50", "AUS200", "NKD", "GC"]; USA = ["NQ", "ES", "YM"]


def dbn(*f):
    m = pd.concat([pd.read_parquet(F + x).set_index("ts_event") for x in f]); m.index = pd.DatetimeIndex(m.index); m = m[~m.index.duplicated()].sort_index()
    d = m.rename(columns=dict(open="o", high="h", low="l", close="c", volume="v", instrument_id="kontrakt")); d["c_raw"] = d.c; return d


def matice(t):
    if t in DC.TRHY:
        _, _, tz, a, b = DC.TRHY[t]; d = pd.read_parquet(F + ("s31/ger40_plny_1m_utc.parquet" if t == "GER40" else f"s29/{t.lower()}_1m_utc.parquet")); d = d[d.index < "2025-12-01"]
        return M.matice(d, tz, a, b, min_podil=0.75 if t == "HK50" else 0.9, tol_start=5), False
    if t == "NKD": d = dbn("s20/nkd_1m_2010_2026.parquet"); return M.matice(d[d.index < "2025-11-30"], "Asia/Tokyo", 540, 900, min_podil=0.42, tol_start=5), True
    if t == "GC": d = dbn("s17/gc_1m_2010_2019.parquet", "s17/gc_1m.parquet"); return M.matice(d[d.index < "2025-12-01"], "America/New_York", 500, 810, min_podil=0.5, tol_start=5), True
    d = pd.read_parquet(F + "nq_1m_2010-2026_adj.parquet") if t == "NQ" else dbn({"ES": "s14b/es_1m.parquet", "YM": "s24/ym_1m.parquet"}[t]); return M.matice(d[d.index < "2019-01-01"], **M.NY, min_podil=380 / 390), True


def trh(a):
    t, sady = a; D, obj = matice(t); o = {}
    for s in sady:
        r, _ = E.beh(D, s, obj); r = r[(r.index >= OD) & (r.index <= (IS if t in USA else DO))]; o["+".join(s) or "S14f"] = r.lev * (r.hrube - BP * r.obrat)
        o["obrat " + ("+".join(s) or "S14f")] = r.obrat
    return t, pd.DataFrame(o)


def kos(X):
    v = X.apply(lambda s: s.dropna().rolling(60).std().shift(1)).reindex(X.index); return (X / v * 0.01).mean(axis=1).dropna()


def boot(a, b, L=20, n=4000):
    rng = np.random.default_rng(3); m = len(a); q = []
    for _ in range(n):
        i = (rng.integers(0, m, m // L + 1)[:, None] + np.arange(L)).ravel()[:m] % m; q.append(M.sh(a[i]) - M.sh(b[i]))
    return round(float(np.mean(q)), 3), round(float(np.mean(np.array(q) <= 0)), 4)


def main(sady):
    sady = [()] + [tuple(s) for s in sady]; jm = ["+".join(s) or "S14f" for s in sady]
    for t in ("ger40_1m", "fra40_1m", "uk100_1m", "hk50_1m", "aus200_1m", "nkd_1m", "gc_1m"): SD.otevri(t, "OOS", PLAN, "S32-vyvoj")
    with ProcessPoolExecutor(4) as p: R = dict(p.map(trh, [(t, sady) for t in USA + CIZI]))
    ks = {j: kos(pd.concat({t: R[t][j] for t in CIZI}, axis=1).sort_index()) for j in jm}; z = ks["S14f"]; tab = []
    for j in jm:
        s = {t: round(M.sh(R[t][j].dropna()), 2) for t in CIZI + USA}; l = sum(s[t] > round(M.sh(R[t]["S14f"].dropna()), 2) for t in CIZI); d, p = boot(ks[j].reindex(z.index).fillna(0).values, z.values) if j != "S14f" else (0, 1)
        tab.append(dict(v=j, kos=round(M.sh(ks[j]), 3), do2018=round(M.sh(ks[j][:IS]), 2), od2019=round(M.sh(ks[j]["2019":]), 2), rozdil=d, p=p, lepsich_trhu=l, obrat=round(np.mean([R[t]["obrat " + j].mean() for t in CIZI]), 2), **s))
    T = pd.DataFrame(tab); print(T.to_string(index=False)); return T


if __name__ == "__main__":
    s = [a.split("+") for a in sys.argv[1:]] or [[k] for k in KODY]; T = main(s); f = K / f"vysledky/s32_vyvoj{'_slozeni' if sys.argv[1:] else ''}.csv"; T.to_csv(f, index=False)
