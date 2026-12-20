"""Test S10: ORB 9:30–10:00 (1:1, stop druhá strana OR) jen ve dnech s velkým nočním gapem, NQ 1m.
Předregistrace docs/strategie-s10-prereg.md (commit 1f699a1). Holdout 2025-12..2026-11 se NEČTE.
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
TICK = 0.25; TICKY_STRANA = 1.5; TICKY_STOP = 2.0; RIZ = 0.01
IS_END = pd.Timestamp("2018-12-31"); OOS_END = pd.Timestamp("2025-11-30")
rng = np.random.default_rng(1010)


def nacti():
    m = pd.read_parquet(K / "data" / "nq_1m_adj.parquet")
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    m = m[keep]; ny = ny[keep]; mins = mins[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins))
    m = m[m.den <= OOS_END]  # holdout zamčený
    return m


def dny(m):
    out = []
    for d, g in m.groupby("den", sort=True):
        out.append(dict(den=d, n=len(g), g=g))
    return out


def obchod(g, zpozdeni=0):
    """Vrátí (smer, R_hrube, R_cisty, MAE_R) nebo None."""
    mn = g.mn.values
    o, h, l, c, cr = (g[x].values for x in ("o", "h", "l", "c", "c_raw"))
    orr = (mn >= 570) & (mn < 600)
    if orr.sum() < 25 or mn[0] != 570:
        return None
    hi, lo = h[orr].max(), l[orr].min()
    kand = np.flatnonzero((mn >= 600) & (mn <= 930))
    for i in kand:
        if c[i] > hi or c[i] < lo:
            smer = 1 if c[i] > hi else -1
            j = i + 1 + zpozdeni
            if j >= len(c) or mn[j] > 959:
                return None
            vst = o[j]; stop = lo if smer == 1 else hi
            r1 = (vst - stop) * smer
            if r1 <= 0:
                return None  # cena už za stopem
            cil = vst + smer * r1
            f = cr[j] / c[j]
            nak_r = TICKY_STRANA * TICK / (r1 * f)
            mae = 0.0
            for k in range(j, len(c)):
                adv = ((l[k] - vst) if smer == 1 else (vst - h[k])) / r1
                mae = min(mae, adv)
                hit_s = (l[k] <= stop) if smer == 1 else (h[k] >= stop)
                hit_t = (h[k] >= cil) if smer == 1 else (l[k] <= cil)
                if hit_s:
                    return smer, -1.0, -1.0 - 2 * nak_r - TICKY_STOP * TICK / (r1 * f), max(mae, -1.0)
                if hit_t:
                    return smer, 1.0, 1.0 - 2 * nak_r, mae
            rr = (c[-1] - vst) * smer / r1
            return smer, rr, rr - 2 * nak_r, mae
    return None


@njit(cache=False)
def mc_ftmo(r, rmin, akt, paths, blok, okno, seed):
    np.random.seed(seed)
    nd = len(r); ok = 0
    for p in range(paths):
        den = 0; prosel = False; konec = False
        for faze in range(2):
            cil = 1.10 if faze == 0 else 1.05
            E = 1.0; obch = 0; hotovo = False
            while den < okno and not hotovo and not konec:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    mn = E * (1 + rmin[i])
                    if mn <= E - 0.05 or mn <= 0.90:
                        konec = True; break
                    E = E * (1 + r[i])
                    if akt[i]:
                        obch += 1
                    den += 1
                    if E >= cil and obch >= 4:
                        hotovo = True; break
                    if den >= okno:
                        break
            if not hotovo:
                break
            if faze == 1:
                prosel = True
        if prosel:
            ok += 1
    return ok / paths


def sharpe(x):
    x = np.asarray(x); s = x.std(ddof=1)
    return float(x.mean() / s * np.sqrt(252)) if s > 0 else 0.0


def main():
    m = nacti()
    D = dny(m)
    rows = []
    prev_c = None; prev_k = None
    for d in D:
        g = d["g"]
        r = dict(den=d["den"], n=d["n"], o=g.o.values[0] if g.mn.values[0] == 570 else np.nan,
                 h=g.h.max(), l=g.l.min(), c=g.c.values[-1], k0=g.kontrakt.values[0],
                 prev_c=prev_c, prev_k=prev_k)
        prev_c = r["c"]; prev_k = g.kontrakt.values[-1]
        rows.append(r)
    den = pd.DataFrame(rows).set_index("den")
    tr = np.maximum(den.h - den.l, np.maximum((den.h - den.c.shift()).abs(), (den.l - den.c.shift()).abs()))
    den["atr"] = tr.rolling(20).mean().shift(1)
    den["gap"] = (den.o - den.prev_c).abs() / den.atr
    den["pct"] = den.gap.rolling(251, min_periods=120).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
    den["ok"] = (den.n >= 380) & (den.k0 == den.prev_k) & den.gap.notna() & den.pct.notna()

    vys = {}
    for zp in (0, 1, 5):
        t = []
        for d in D:
            if not den.at[d["den"], "ok"]:
                continue
            x = obchod(d["g"], zp)
            if x:
                t.append(dict(den=d["den"], smer=x[0], Rh=x[1], R=x[2], mae=x[3]))
        t = pd.DataFrame(t).set_index("den")
        t = t.join(den[["gap", "pct"]])
        t["obd"] = np.where(t.index <= IS_END, "IS", "OOS")
        vys[zp] = t
    t = vys[0]
    t.to_csv(OUT / "s10_obchody.csv")
    t["H1"] = t.pct >= 0.60
    res = {}
    # 1) IS kvintily
    IS = t[t.obd == "IS"]; OOS = t[t.obd == "OOS"]
    hran = np.quantile(IS.gap, [0.2, 0.4, 0.6, 0.8])
    for nm, s in (("IS", IS), ("OOS", OOS)):
        q = np.searchsorted(hran, s.gap.values)
        tab = s.assign(q=q).groupby("q").agg(n=("R", "size"), win=("Rh", lambda x: (x > 0).mean()),
                                              Rh=("Rh", "mean"), R=("R", "mean"))
        res[f"kvintily_{nm}"] = tab.round(4).reset_index().to_dict("records")
        rho, p = stats.spearmanr(q, s.R.values)
        res[f"spearman_{nm}"] = dict(rho=round(float(rho), 4), p=float(p))
    res["long_short_IS"] = IS.groupby("smer").R.agg(["size", "mean"]).round(4).reset_index().to_dict("records")

    # 2–3) H0/H1 per období
    oos_days = den[(den.index > IS_END) & den.ok].index
    for nm, s in (("IS", IS), ("OOS", OOS)):
        for var, ss in (("H0", s), ("H1", s[s.H1])):
            R = ss.R.values
            bs = rng.choice(R, (10000, len(R))).mean(1)
            dret = pd.Series(0.0, index=den[den.ok & ((den.index <= IS_END) if nm == "IS" else (den.index > IS_END))].index)
            dret.loc[ss.index] = RIZ * R
            dret2 = dret.copy(); dret2.loc[ss.index] = RIZ * (R - (ss.Rh.values - R))  # 2× náklady
            res[f"{var}_{nm}"] = dict(n=len(R), win=round(float((ss.Rh > 0).mean()), 4),
                                      Rh=round(float(ss.Rh.mean()), 4), R=round(float(R.mean()), 4),
                                      t=round(float(R.mean() / R.std(ddof=1) * np.sqrt(len(R))), 3),
                                      ci95=[round(float(np.quantile(bs, .025)), 4), round(float(np.quantile(bs, .975)), 4)],
                                      sharpe=round(sharpe(dret), 3), sharpe_2x=round(sharpe(dret2), 3),
                                      cagr=round(float((1 + dret).prod() ** (252 / len(dret)) - 1), 4))
    # 4) permutace filtru v OOS
    nH1 = int(OOS.H1.sum()); R0 = OOS.R.values; real = OOS[OOS.H1].R.mean()
    perm = np.array([R0[rng.choice(len(R0), nH1, replace=False)].mean() for _ in range(10000)])
    res["perm_p_OOS"] = float(((perm >= real).sum() + 1) / (len(perm) + 1))
    # 5) zpoždění
    for zp in (1, 5):
        z = vys[zp]; z = z[(z.obd == "OOS") & (z.pct >= 0.60)]
        res[f"zpozdeni_{zp}_OOS_R"] = round(float(z.R.mean()), 4)
    # 6) FTMO MC na OOS
    s = OOS[OOS.H1]
    d = pd.DataFrame(0.0, index=oos_days, columns=["r", "rmin", "akt"])
    d.loc[s.index, "r"] = RIZ * s.R.values
    d.loc[s.index, "rmin"] = np.minimum(RIZ * s.mae.values, d.loc[s.index, "r"].values)
    d.loc[s.index, "akt"] = 1.0
    r = d.r.values; rmin = d.rmin.values; akt = d.akt.values.astype(np.bool_)
    shift = r[akt].mean()
    r0 = r.copy(); r0[akt] -= shift; rmin0 = rmin.copy(); rmin0[akt] -= shift
    for okno, nm in ((126, "6m"), (1260, "5let")):
        res[f"ftmo_{nm}"] = dict(pass_=mc_ftmo(r, rmin, akt, 100000, 20, okno, 1),
                                 pass_bez_vyhody=mc_ftmo(r0, rmin0, akt, 100000, 20, okno, 2))
    (OUT / "s10_vysledky.json").write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False))
    print(json.dumps(res, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
