"""Test S15: IBS a Turnaround Tuesday na NQ 1m (Instagram @danielbuilds.ai).
Předregistrace docs/strategie-s15-prereg.md (commit efdee9b). Holdout 2025-12..2026-11 se NEČTE.
"""
import json, os, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_s14_noise_area import nacti, sharpe, tstat, dsr, mc_ftmo  # noqa: E402

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"
TICK = 0.25; TICKY = 1.5; SWAP = 0.085 / 365
IS_END = pd.Timestamp("2018-12-31"); HALF = pd.Timestamp("2022-06-30")
N_EFF = 109
rng = np.random.default_rng(1515)


def denni(m):
    rows = []
    for d, g in m.groupby("den", sort=True):
        mn = g.mn.values
        if len(g) < 380 or mn[0] != 570 or 955 not in set(mn) or 954 not in set(mn):
            continue
        do = g[mn <= 954]
        i955 = np.flatnonzero(mn == 955)[0]
        rows.append(dict(den=d, p=float(g.c.values[np.flatnonzero(mn == 954)[0]]), q=float(g.o.values[i955]),
                         H=float(do.h.max()), L=float(do.l.min()), cr=float(g.c_raw.values[i955]),
                         c16=float(g.c.values[-1]), g=g[(mn >= 575) & (mn <= 954)][["mn", "c", "o"]].values))
    return pd.DataFrame(rows).set_index("den")


def ibs(D):
    ibs = (D.p - D.L) / (D.H - D.L).replace(0, np.nan)
    pos = np.zeros(len(D)); inpos = False
    vst = []; vys = []
    for i, v in enumerate(ibs.values):
        if not inpos and v < 0.20:
            inpos = True; vst.append(i)
        elif inpos and v > 0.5:
            inpos = False; vys.append(i)
        pos[i] = 1.0 if inpos else 0.0   # pozice drženou PŘES noc po dni i
    return pos, vst, vys


def tt(D):
    sma = D.c16.rolling(40).mean().shift(1)  # průměr 40 předchozích close
    obch = []  # (den vstupu idx, cena vstupu, den výstupu idx)
    idx = D.index
    for i in range(len(D) - 1):
        if idx[i].dayofweek != 0 or np.isnan(sma.iloc[i]):
            continue
        g = D.g.iloc[i]
        pod = np.flatnonzero(g[:, 1] < sma.iloc[i])
        if len(pod) == 0:
            continue
        k = pod[0]
        if k + 1 >= len(g):
            continue
        e = g[k + 1, 2]
        j = i + 1
        if (idx[j] - idx[i]).days > 4:
            continue
        obch.append((i, e, j))
    return obch


def vynosy(D, drz, vstup_cena=None, swap=False):
    """drz: list (i_vstup, cena_vstupu, i_vystup). Denní výnos na 1× nominál, mark = q (15:55)."""
    q = D.q.values; n = len(D)
    r = np.zeros(n); rmin = np.zeros(n); akt = np.zeros(n, bool); gross = np.zeros(n)
    L = D.L.values
    idx = D.index
    for i, e, j in drz:
        r[i] += q[i] / e - 1; gross[i] += q[i] / e - 1
        akt[i] = True
        r[i] -= TICKY * TICK / D.cr.values[i]
        for t in range(i + 1, j + 1):
            rr = q[t] / q[t - 1] - 1
            r[t] += rr; gross[t] += rr; akt[t] = True
            rmin[t] = min(rmin[t], L[t] / q[t - 1] - 1)
            if swap:
                r[t] -= SWAP * (idx[t] - idx[t - 1]).days
        r[j] -= TICKY * TICK / D.cr.values[j]
    rmin = np.minimum(rmin, r)
    return r, gross, rmin, akt


def hodnot(D, drz, nm):
    res = {}
    r, g, rmin, akt = vynosy(D, drz)
    rs, _, _, _ = vynosy(D, drz, swap=True)
    bh = np.r_[0, D.q.values[1:] / D.q.values[:-1] - 1]
    idx = D.index
    for per, msk in (("IS", idx <= IS_END), ("OOS", idx > IS_END),
                     ("OOS_1", (idx > IS_END) & (idx <= HALF)), ("OOS_2", idx > HALF)):
        dr = [x for x in drz if msk[x[0]]]
        tr = np.array([(D.q.values[j] / e - 1) for i, e, j in dr])
        res[per] = dict(obchodu=len(dr), win=round(float((tr > 0).mean()), 4) if len(tr) else None,
                        bp_obchod_hrube=round(float(tr.mean() * 1e4), 1) if len(tr) else None,
                        expozice=round(float(akt[msk].mean()), 3),
                        sharpe_hrube=round(sharpe(g[msk]), 3), sharpe_ciste=round(sharpe(r[msk]), 3),
                        t_ciste=round(tstat(r[msk]), 2), sharpe_cfd_swap=round(sharpe(rs[msk]), 3),
                        rocne_ciste=round(float(r[msk].mean() * 252), 4),
                        roky_ziskove=None)
    o = idx > IS_END
    X = bh[o]; Y = r[o]
    sl = stats.linregress(X, Y)
    alfa = Y - sl.slope * X
    res["alfa_OOS"] = dict(beta=round(float(sl.slope), 3), alfa_rocne=round(float(alfa.mean() * 252), 4),
                           t=round(float(alfa.mean() / alfa.std(ddof=1) * np.sqrt(len(alfa))), 2))
    res["buy_hold_OOS_sharpe"] = round(sharpe(bh[o]), 3)
    # permutace načasování
    oi = np.flatnonzero(o)
    dl = [j - i for i, e, j in drz if o[i]]
    real = r[o].sum()
    q = D.q.values; cr = D.cr.values
    lo, hi = oi[0], oi[-1]
    perm = np.empty(5000)
    for p in range(5000):
        tot = 0.0
        for L_ in dl:
            s = rng.integers(lo, hi - L_ + 1)
            tot += q[s + L_] / q[s] - 1 - 2 * TICKY * TICK / cr[s]
        perm[p] = tot
    res["perm_p"] = float(((perm >= real).sum() + 1) / (len(perm) + 1))
    p_, sr0 = dsr(r[o], N_EFF)
    res["dsr"] = dict(dsr=round(p_, 4), lat_nahody_sharpe=round(sr0, 3))
    sd = r[o][akt[o]].std()
    lev = min(4.0, 0.01 / sd) if sd > 0 else 0
    rf = lev * rs[o]; rfm = lev * rmin[o]; ak = akt[o]
    sh = rf[ak].mean(); r0 = rf.copy(); r0[ak] -= sh; m0 = np.minimum(rfm, rf).copy(); m0[ak] -= sh
    res["ftmo_6m_cfd"] = dict(paka=round(lev, 2), pass_=mc_ftmo(rf, np.minimum(rfm, rf), ak, 50000, 20, 126, 1),
                              pass_bez_vyhody=mc_ftmo(r0, m0, ak, 50000, 20, 126, 2))
    yr = pd.Series(r, index=idx).groupby(idx.year).sum()
    res["roky"] = {int(k): round(float(v), 4) for k, v in yr.items()}
    s = res
    kr = {
        "1 OOS Sharpe>=0,5 a t>=2": s["OOS"]["sharpe_ciste"] >= 0.5 and s["OOS"]["t_ciste"] >= 2,
        "2 CFD se swapem >0": s["OOS"]["sharpe_cfd_swap"] > 0,
        "3 alfa t>=2": s["alfa_OOS"]["t"] >= 2,
        "4 obe poloviny >0": s["OOS_1"]["sharpe_ciste"] > 0 and s["OOS_2"]["sharpe_ciste"] > 0,
        "5 permutace p<0,05": s["perm_p"] < 0.05,
        "6 DSR>=0,95": s["dsr"]["dsr"] >= 0.95,
        "7 FTMO +10 p.b.": s["ftmo_6m_cfd"]["pass_"] >= s["ftmo_6m_cfd"]["pass_bez_vyhody"] + 0.10,
    }
    res["kriteria"] = kr; res["proslo"] = f"{sum(kr.values())}/{len(kr)}"
    return res


def main():
    m = nacti()
    D = denni(m); del m
    pos, vst, vys = ibs(D)
    drz_ibs = []
    for k, i in enumerate(vst):
        if k < len(vys):
            drz_ibs.append((i, D.q.values[i], vys[k]))
    drz_tt = tt(D)
    res = {"IBS": hodnot(D, drz_ibs, "IBS"), "TT": hodnot(D, drz_tt, "TT")}
    (OUT / "s15_vysledky.json").write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False))
    print(json.dumps(res, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
