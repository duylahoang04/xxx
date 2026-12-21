"""Nezávislý audit S14f (21. 12. 2026, jiný model než autor). Vlastní implementace od nuly z minutových dat, bez importu z test_s14*.
Rozdíly proti autorovi: skutečný předchozí close (i po zkráceném dni), náklady v bodech US100, žádné globální proměnné.
Diagnostika na už viděných datech, žádný výběr varianty -> N se nemění. Spuštění: python3 scripts/audit_nezavisly_s14f.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent
NQ = "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"
R = {}


def sharpe(x): return float(np.mean(x) / np.std(x, ddof=1) * np.sqrt(252))
def tt(x): return float(np.mean(x) / np.std(x, ddof=1) * np.sqrt(len(x)))


def dny_z_dat():
    m = pd.read_parquet(NQ)
    ny = m.index.tz_convert("America/New_York").tz_localize(None)
    m = m.assign(d=ny.normalize(), mn=ny.hour * 60 + ny.minute)
    m = m[(m.mn >= 570) & (m.mn < 960) & (ny.dayofweek < 5)]
    out = []
    for d, g in m.groupby("d", sort=True):
        out.append(dict(d=d, n=len(g), g=g.set_index("mn")[["o", "h", "l", "c", "v", "c_raw"]], k0=g.kontrakt.iloc[0], k1=g.kontrakt.iloc[-1]))
    return out


def signaly(dny, stary_close=False):
    """Vrátí seznam (den, páka, [(směr, vstup, výstup, surová cena, min. průběh)])"""
    T = np.arange(600, 931, 30); hist = []; closes = []; vys = []; pred = None; pred_plny = None
    for D in dny:
        g = D["g"]; plny = D["n"] >= 380 and g.index[0] == 570
        if plny:
            g = g.reindex(range(570, 960)); g["c"] = g.c.ffill(); g["c_raw"] = g.c_raw.ffill(); g["v"] = g.v.fillna(0)
            for s in "ohl": g[s] = g[s].fillna(g.c)
            o, h, l, c, v, cr = (g[s].to_numpy(float) for s in ("o", "h", "l", "c", "v", "c_raw"))
            p = pred_plny if stary_close else pred
            if len(hist) >= 14 and p is not None and p["k1"] == D["k0"] == D["k1"] and len(closes) >= 15:
                sig = np.mean(hist[-14:], axis=0); r14 = np.diff(closes[-15:]) / np.array(closes[-15:-1]); sd = r14.std(ddof=1)
                vw = np.cumsum((h + l + c) / 3 * v) / np.maximum(np.cumsum(v), 1e-9)
                ub = max(o[0], p["c"]) * (1 + sig); lb = min(o[0], p["c"]) * (1 - sig)
                poz = 0; ob = []; i0 = None
                def konec(j, px):
                    seg = (l if poz == 1 else h)[i0:j + 1]
                    ob.append((poz, o[i0], px, cr[i0], float(((seg / o[i0] - 1) * poz).min()), i0, j))
                for t in T:
                    q = t - 571; cil = int(c[q] > max(ub[q], vw[q])) - int(c[q] < min(lb[q], vw[q]))
                    if cil != poz:
                        if poz: konec(q + 1, o[q + 1])
                        poz = cil; i0 = q + 1
                if poz: konec(389, c[389])
                vys.append((D["d"], min(4.0, 0.02 / sd), ob, c[-1] / o[0] - 1, c[-1] / p["c"] - 1))
            hist.append(np.abs(c / o[0] - 1)); closes.append(c[-1])
            pred_plny = dict(c=c[-1], k1=D["k1"])
        pred = dict(c=float(D["g"].c.iloc[-1]), k1=D["k1"])
    return vys


def rada(vys, body):
    """Denní výnos (páka studie) při nákladu 'body' indexových bodů na stranu."""
    r, w = [], []
    for _, lev, ob, *_ in vys:
        s = 0.0; m = 0.0
        for p, a, b, cr, adv, *_ in ob:
            m = min(m, s + adv - body / cr); s += (b / a - 1) * p - 2 * body / cr
        r.append(lev * s); w.append(lev * min(m, s))
    ix = pd.DatetimeIndex([v[0] for v in vys]); return pd.Series(r, ix), pd.Series(w, ix)


def main():
    dny = dny_z_dat(); A = signaly(dny, True); B = signaly(dny, False)
    obd = {"2010-18": ("2010", "2018"), "2019-11/2025": ("2019", "2025-11"), "holdout": ("2025-12", "2026-11"),
           "vse": ("2010", "2026-11"), "2010-19": ("2010", "2019"), "2019+": ("2019", "2026-11"),
           "pred zverejnenim 2010-5/2024": ("2010", "2024-05"), "po zverejneni 6/2024-11/2026": ("2024-06", "2026-11")}
    xa = rada(A, 0.375)[0]
    R["reprodukce (stara logika close, 0,375 b)"] = {k: round(sharpe(xa[a:b]), 3) for k, (a, b) in obd.items()}
    R["pocet_dni"] = [len(A), len(B)]
    for nm, b_ in (("0,00 hrube", 0), ("0,375 model autora", .375), ("0,725 spread FTMO bez skluzu", .725), ("0,975 +0,25 skluz", .975), ("1,225 +0,5 skluz", 1.225), ("1,725 +1 bod skluz", 1.725)):
        x = rada(B, b_)[0]
        R["body/stranu " + nm] = {k: [round(sharpe(x[a:b]), 2), round(tt(x[a:b]), 2)] for k, (a, b) in obd.items()}
    x, w = rada(B, .975)
    x.to_frame("r").assign(w=w).to_csv("/tmp/claude-0/audit/s14f_nez.csv")
    x19 = x["2019":]
    den = pd.Series([v[4] for v in B], x.index); rth = pd.Series([v[3] for v in B], x.index)
    for nm, f in (("den", den), ("seance", rth)):
        X = np.column_stack([np.ones(len(x19)), f["2019":]]); bt, *_ = np.linalg.lstsq(X, x19, rcond=None)
        e = x19 - X @ bt; se = np.sqrt((e @ e) / (len(e) - 2) * np.linalg.inv(X.T @ X)[0, 0])
        R[f"alfa 2019+ vs NQ {nm}"] = dict(beta=round(float(bt[1]), 3), alfa_rok_pct=round(bt[0] * 25200, 1), t=round(float(bt[0] / se), 2))
    R["roky (0,975 b)"] = {int(y): round(sharpe(s), 2) for y, s in x.groupby(x.index.year)}
    R["roky vynos % (0,975 b)"] = {int(y): round(((1 + s).prod() - 1) * 100, 1) for y, s in x.groupby(x.index.year)}
    E = (1 + x).cumprod(); dd = E / E.cummax() - 1; R["max propad % / nejdelsi dni"] = [round(dd.min() * 100, 1), int((dd < 0).astype(int).groupby((dd == 0).cumsum()).sum().max())]
    s = x19.sort_values(ascending=False); R["2019+: podil zisku 10/20 nejlepsich dni %"] = [round(s[:n].sum() / s.sum() * 100) for n in (10, 20)]
    ob = pd.DataFrame([(v[0], v[1], *t[:6]) for v in B for t in v[2]], columns="d lev p a b cr adv i0".split()).set_index("d")
    ob["g"] = (ob.b / ob.a - 1) * ob.p; o19 = ob["2019":]
    R["obchody 2019+"] = dict(n=len(o19), hrube_bp=round(o19.g.mean() * 1e4, 2), naklad_bp_0975=round((1.95 / o19.cr).mean() * 1e4, 2), bod_zlomu_bodu_na_stranu=round(float((o19.lev * o19.g).sum() / (2 * o19.lev / o19.cr).sum()), 2),
                              long=round(o19.g[o19.p == 1].mean() * 1e4, 2), short=round(o19.g[o19.p == -1].mean() * 1e4, 2))
    rng = np.random.default_rng(0); pz = x["2024-06":].to_numpy(); bs = []
    for _ in range(5000):
        i = (rng.integers(0, len(pz), len(pz) // 10 + 1)[:, None] + np.arange(10)).ravel()[:len(pz)] % len(pz); bs.append(sharpe(pz[i]))
    R["po zverejneni 90% interval (0,975 b)"] = [round(float(np.percentile(bs, q)), 2) for q in (5, 95)]
    # odlišnost dnů stará/nová logika close
    a = pd.Series([len(v[2]) for v in A], [v[0] for v in A]); 
    ya = rada(A, .375)[0]; yb = rada(B, .375)[0]; j = ya.index.intersection(yb.index); R["dny lisici se kvuli stare zaviraci cene"] = int((abs(ya[j] - yb[j]) > 1e-9).sum())
    (K / "vysledky/audit_nezavisly_s14f.json").write_text(json.dumps(R, indent=1, ensure_ascii=False)); print(json.dumps(R, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
