"""VD2: S14f s poloviční velikostí ve dnech, které bot čeká klidné (docs/velky-den-s14f-prereg.md).
Spuštění: python3 scripts/test_velky_den_s14f.py odpovedi.jsonl zpravy.jsonl"""
import json, sys
from pathlib import Path

import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
OD, DO = "2025-06-01", "2026-11-30"


def nasobek(p):
    """0,5 když je odhad pod mediánem předchozích 60 odhadů, jinak 1."""
    return pd.Series(np.where(p < p.shift().rolling(60).median(), .5, 1.0), p.index)


def sharpe(r): return float(r.mean() / r.std(ddof=1) * np.sqrt(252))


def srovnej(r, m, losu=5000):
    r, m = r.values, m.values; x = r * m; g = np.random.default_rng(1); n = len(r); D, P = [], []
    for _ in range(losu):
        i = np.concatenate([np.arange(k, k + 20) % n for k in g.integers(0, n, n // 20 + 1)])[:n]
        D.append(sharpe(x[i]) - sharpe(r[i])); P.append(sharpe(r * g.permutation(m)))
    rozdil = sharpe(x) - sharpe(r)
    return dict(sharpe_bez=round(sharpe(r), 2), sharpe_s=round(sharpe(x), 2), rozdil=round(rozdil, 2), interval90=[round(float(q), 2) for q in np.percentile(D, [5, 95])],
                boot_kladne=round(float(np.mean(np.array(D) > 0)), 3), lepsi_nez_nahoda=round(float(np.mean(np.array(P) < sharpe(x))), 3), polovicnich=int((m < 1).sum()), dni=n)


def propad(r): e = (1 + r).cumprod(); return round(float((e / e.cummax().clip(lower=1) - 1).min() * 100), 2)


def s14f():
    import test_s14f as F
    S = F.S; S.OOS_END = pd.Timestamp(DO); d = S.beh(S.matice(S.nacti()), naklad_x=2.6)[0]; return d.ciste * d.lev  # lev = vlastní velikost S14f podle kolísání (oprava 23. 12., docs/test-velky-den.md)


if __name__ == "__main__":
    import strazce_dat as SD, test_velky_den as T
    PREREG = "docs/velky-den-s14f-prereg.md"
    for zona in ("OOS", "HOLDOUT"): SD.otevri("nq_1m", zona, PREREG, "VD2")
    SD.navrh("VD2", 2, "S14f s poloviční velikostí podle odhadu bota: starší AI a číselný model")
    t = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True, keep_default_na=False)
    bez = {j["den"] for l in open(sys.argv[2]) if (j := json.loads(l))["chybi"] == 5}
    ai = pd.Series({pd.Timestamp(j["den"]): j["p"] for l in open(sys.argv[1]) if (j := json.loads(l))["p"] is not None and j["den"] not in bez})
    u = t["2012":"2025-05-31"]; num = pd.Series(T.lr(T.cisla(u), u.velky.values)(T.cisla(t)), t.index)["2024-08-01":]
    r = s14f()[OD:DO]; ven = {}; mes = {"s14f": r}
    for jm, p in (("ai", ai), ("cisla", num)):
        m = nasobek(p).reindex(r.index).fillna(1.0); ven[jm] = srovnej(r, m); x = r * m; x = x * r.std() / x.std(); mes[jm] = x
        ven[jm] |= dict(soucet_bez=round(float(r.sum() * 100), 2), soucet_s=round(float(x.sum() * 100), 2), propad_bez=propad(r), propad_s=propad(x))
    a = ven["ai"]; ven["prosla"] = bool(a["rozdil"] > 0 and a["boot_kladne"] >= .95 and a["lepsi_nez_nahoda"] >= .95)
    ven["mesice_pct"] = {n: {str(k): round(float(v) * 100, 2) for k, v in x.groupby(x.index.to_period("M")).sum().items()} for n, x in mes.items()}
    (K / "vysledky" / "velky_den_s14f.json").write_text(json.dumps(ven, indent=1, ensure_ascii=False) + "\n"); print(json.dumps(ven, indent=1, ensure_ascii=False))
