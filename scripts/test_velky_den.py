"""Vyhodnocení VD1 podle docs/velky-den-prereg.md. Spuštění: python3 scripts/test_velky_den.py odpovedi.jsonl zpravy.jsonl"""
import json, sys
from pathlib import Path

import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import expit, logit
from scipy.stats import rankdata

K = Path(__file__).resolve().parent.parent
PREREG = "docs/velky-den-prereg.md"


def lr(X, y):
    """Logistická regrese bez postihu; vrací funkci pravděpodobnosti."""
    m, s = X.mean(0), X.std(0); Z = lambda A: np.c_[np.ones(len(A)), (A - m) / s]; A = Z(X)
    b = minimize(lambda b: np.logaddexp(0, A @ b).sum() - y @ (A @ b), np.zeros(A.shape[1]), jac=lambda b: A.T @ (expit(A @ b) - y), method="BFGS").x
    return lambda Q: expit(Z(Q) @ b)


def skore(p, y): return np.where(y == 1, np.log(p), np.log(1 - p))


def nw_t(x, L=5):
    e = x - x.mean(); n = len(x); v = e @ e / n + 2 * sum((1 - k / (L + 1)) * (e[k:] @ e[:-k]) / n for k in range(1, L + 1))
    return float(x.mean() / np.sqrt(v / n))


def auc(p, y): r = rankdata(p); n = y.sum(); return float((r[y == 1].sum() - n * (n + 1) / 2) / (n * (len(y) - n)))


def cisla(t): return np.c_[np.log(t.vix), t.noc.abs(), np.log(t.m5), np.log(t.m22), (t.udalost != "").astype(float)]


def srovnej(a, b, y):
    d = skore(a, y) - skore(b, y); h = len(d) // 2
    return dict(zlepseni=round(float(d.mean()), 4), t=round(nw_t(d), 2), pul1=round(float(d[:h].mean()), 4), pul2=round(float(d[h:].mean()), 4))


def vyhodnot(t, ai):
    """t = tabulka dnů, ai = řada pravděpodobností od AI (index den). Vrací slovník výsledků."""
    u = t["2012":"2025-05-31"]; y = u.velky.values
    num, vix = lr(cisla(u), y), lr(np.log(u[["vix"]].values), y)
    t = t.join(ai.rename("ai"), how="inner"); t["num"], t["jenvix"] = num(cisla(t)), vix(np.log(t[["vix"]].values))
    k, z = t[:"2025-05-31"], t["2025-06-01":"2026-11-30"]
    f = np.polyfit(logit(k.num), logit(k.ai), 1); nav = lambda q: logit(q.ai).values - np.polyval(f, logit(q.num).values)
    c = minimize(lambda c: -skore(expit(logit(k.num.values) + c[0] * nav(k)), k.velky.values).sum(), [0.0], method="BFGS").x[0]
    y = z.velky.values; p = expit(logit(z.num.values) + c * nav(z))
    A, B = srovnej(z.num.values, z.jenvix.values, y), srovnej(p, z.num.values, y)
    au = {n: round(auc(z[n].values, y), 3) for n in ("jenvix", "num", "ai")} | {"num_ai": round(auc(p, y), 3)}
    ok = lambda s: bool(s["t"] >= 2 and s["pul1"] > 0 and s["pul2"] > 0)
    return dict(dni_vaha=len(k), dni_test=len(z), podil_velkych=round(float(y.mean()), 3), c=round(float(c), 3), auc=au, A_cisla_vs_vix=A, B_ai_navic=B,
                A_prosla=ok(A), B_prosla=ok(B) and au["ai"] >= au["jenvix"]), z.assign(p=p)


if __name__ == "__main__":
    sys.path.insert(0, str(K / "scripts")); import strazce_dat as SD
    t = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True, keep_default_na=False)
    o = [json.loads(l) for l in open(sys.argv[1])]; bez = {j["den"] for l in open(sys.argv[2]) if (j := json.loads(l))["chybi"] == 5}
    spatne = [j["den"] for j in o if j["p"] is None]; ai = pd.Series({pd.Timestamp(j["den"]): j["p"] for j in o if j["p"] is not None and j["den"] not in bez})
    cekam = {f"{d:%Y-%m-%d}" for d in t["2024-08-01":"2026-11-30"].index}; assert cekam <= {j["den"] for j in o}, "chybí odpovědi AI"
    for zona in ("OOS", "HOLDOUT"): SD.otevri("nq_1m", zona, PREREG, "VD1")
    r, z = vyhodnot(t, ai[ai.index >= "2024-08-01"]); r["bez_zprav"], r["bez_cisla"] = len(bez), spatne
    (K / "vysledky" / "velky_den.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(r, indent=1, ensure_ascii=False))
