"""Test S11: momentum poslední půlhodiny NQ (Baltussen et al. 2021).
Předregistrace docs/strategie-s11-prereg.md (commit 6dca05c, zamčeno po soudu). Holdout 2025-12..2026-11 se NEČTE.
"""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
TICK = 0.25; TS = 1.5; CIL = 0.01; STROP = 10.0; N_POKUSU = 107
IS_END = pd.Timestamp("2018-12-31"); A_END = pd.Timestamp("2020-05-31"); OOS_END = pd.Timestamp("2025-11-30")
rng = np.random.default_rng(1111)


def nacti():
    m = pd.read_parquet(K / "data" / "nq_1m_adj.parquet")
    ny = m.index.tz_convert("America/New_York")
    mins = np.asarray(ny.hour * 60 + ny.minute)
    keep = (np.asarray(ny.dayofweek) < 5) & (mins >= 570) & (mins <= 960)
    m = m[keep]; mins = mins[keep]
    m = m.assign(den=ny[keep].tz_localize(None).normalize(), mn=mins)
    m = m[m.den <= OOS_END]
    rth = m[m.mn < 960]
    t = pd.DataFrame({"n": rth.groupby("den").size(), "k0": rth.groupby("den").kontrakt.first(),
                      "k1": rth.groupby("den").kontrakt.last()})
    P = {nm: m.pivot_table(index="den", columns="mn", values=nm, aggfunc="first") for nm in ("o", "h", "l", "c", "c_raw")}
    return t, P


def sestav(t, P, vst=930, vyst=959, nasob=1.0, cfd=False, patky=False):
    c, o, h, l = P["c"], P["o"], P["h"], P["l"]
    x = t.copy()
    x["c1529"] = c.get(929); x["c1559"] = c.get(959); x["vst"] = o.get(vst); x["vyst"] = c.get(vyst)
    x["craw"] = P["c_raw"].get(930)
    plat = (x.n >= 380) & (x.k0 == x.k1) & x.c1529.notna() & o.get(930).notna() & x.c1559.notna()
    plat &= plat.shift(1, fill_value=False) & (x.k0 == x.k1.shift(1))  # předchozí den platný, bez rolu
    x["prev_c"] = x.c1559.shift(1)
    x["plat"] = plat & x.vst.notna() & x.vyst.notna()
    # sigma jen z minulých platných dnů (základní okno 15:30→15:59)
    zr = (x.c1559 / o.get(930) - 1).where(plat)
    sd = zr.dropna().rolling(60, min_periods=40).std().shift(1).reindex(x.index).ffill()
    x["lev"] = np.minimum(CIL / sd, STROP)
    x["rrod"] = x.c1529 / x.prev_c - 1
    x["smer"] = np.sign(x.rrod)
    x["rlh"] = x.vyst / x.vst - 1
    sl = slice(vst, vyst)
    hh = h.loc[:, vst:vyst].max(axis=1); ll = l.loc[:, vst:vyst].min(axis=1)
    x["mae_c"] = np.where(x.smer > 0, ll / x.vst - 1, -(hh / x.vst - 1))
    obch = x.plat & x.lev.notna() & (x.smer != 0) & (patky | (x.index.dayofweek < 4))
    nak = (nasob * 2 * TS + (3 if cfd else 0)) * TICK / x.craw
    x["nak_bp"] = nak * 1e4
    x["hr_bp"] = x.smer * x.rlh * 1e4
    x["r"] = np.where(obch, x.lev * (x.smer * x.rlh - nak), 0.0)
    x["rmin"] = np.where(obch, np.minimum(x.lev * (x.mae_c - nak), x.r), 0.0)
    x["obch"] = obch
    x["obd"] = np.select([x.index <= IS_END, x.index <= A_END], ["IS", "A"], "B")
    return x


def tst(v):
    v = np.asarray(v); return float(v.mean() / v.std(ddof=1) * np.sqrt(len(v))) if len(v) > 2 else float("nan")


def sharpe(d):
    d = np.asarray(d); return float(d.mean() / d.std(ddof=1) * np.sqrt(252))


def dsr(r, N):
    T = len(r); sr = r.mean() / r.std()
    g3 = stats.skew(r); g4 = stats.kurtosis(r, fisher=False); em = 0.5772156649
    sr_var = (1 + 0.5 * sr * sr) / T
    sr0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    return float(stats.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr)))


@njit(cache=False)
def mc_ftmo(r, rmin, akt, paths, blok, okno, limit, seed):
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
                    if mn <= E - limit or mn <= 0.90:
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


def souhrn(x, obd):
    s = x[x.obd.isin(obd)]; o = s[s.obch]
    return dict(n=int(len(o)), cisty_bp_ceny=round(float((o.r / o.lev).mean() * 1e4), 3), hruby_bp=round(float(o.hr_bp.mean()), 3),
                naklad_bp=round(float(o.nak_bp.mean()), 3), prum_r_pct=round(float(o.r.mean() * 100), 4), t=round(tst(o.r), 3),
                win=round(float((o.r > 0).mean()), 4), sharpe=round(sharpe(s.r), 3),
                cagr=round(float((1 + s.r).prod() ** (252 / len(s)) - 1), 4))


def main():
    t, P = nacti()
    x = sestav(t, P); x.to_csv(OUT / "s11_dny.csv")
    res = {"IS": souhrn(x, ["IS"]), "A": souhrn(x, ["A"]), "B": souhrn(x, ["B"])}
    B = x[(x.obd == "B") & x.obch]
    res["B_ci95_r_pct"] = [round(float(q * 100), 4) for q in np.quantile(rng.choice(B.r.values, (10000, len(B))).mean(1), [.025, .975])]
    pol = B.index[len(B) // 2]
    res["B_poloviny_prum_r_pct"] = [round(float(B[B.index < pol].r.mean() * 100), 4), round(float(B[B.index >= pol].r.mean() * 100), 4)]
    oos = x[(x.obd != "IS") & x.obch]; oos = oos[~((oos.index.year == 2020) & (oos.index.month == 3))]
    res["OOS_bez_brezen2020_t"] = round(tst(oos.r), 3)
    x2 = sestav(t, P, nasob=2.0); res["B_sharpe_2x"] = round(sharpe(x2[x2.obd == "B"].r), 3)
    xc = sestav(t, P, cfd=True); res["B_cfd_prum_r_pct"] = round(float(xc[(xc.obd == "B") & xc.obch].r.mean() * 100), 4)
    res["B_breakeven_naklad_bp"] = res["B"]["hruby_bp"]
    for nm, kw in (("vst1531", dict(vst=931)), ("vst1535", dict(vst=935)), ("vyst1558", dict(vyst=958)), ("vyst1600", dict(vyst=960))):
        z = sestav(t, P, **kw); zb = z[(z.obd == "B") & z.obch]
        res[f"zpozdeni_{nm}"] = dict(prum_r_pct=round(float(zb.r.mean() * 100), 4), t=round(tst(zb.r), 3))
    # permutace znamének v B
    a = (B.lev * B.rlh).values; nk = (B.lev * B.nak_bp / 1e4).values; sg = B.smer.values; real = B.r.mean()
    perm = np.array([(rng.permutation(sg) * a - nk).mean() for _ in range(10000)])
    res["perm_p_B"] = float(((perm >= real).sum() + 1) / 10001)
    # FTMO MC na denní řadě B
    d = x[x.obd == "B"]; r = d.r.values.copy(); rmin = d.rmin.values.copy(); akt = d.obch.values.astype(np.bool_)
    sh = r[akt].mean(); r0 = r.copy(); r0[akt] -= sh; rm0 = rmin.copy(); rm0[akt] -= sh
    for lim in (0.05, 0.03):
        res[f"ftmo_6m_limit{int(lim*100)}"] = dict(pass_=mc_ftmo(r, rmin, akt, 100000, 20, 126, lim, 1),
                                                   pass_bez_vyhody=mc_ftmo(r0, rm0, akt, 100000, 20, 126, lim, 2))
    res["nejhorsi_obchod_pct"] = round(float(B.r.min() * 100), 3)
    res["mae_p99_pct"] = round(float(np.quantile(B.rmin, 0.01) * 100), 3)
    res["dsr_B"] = round(dsr(d.r.values, N_POKUSU), 4)
    # diagnostika
    IS = x[(x.obd == "IS") & x.obch]
    sl = stats.linregress(IS.rrod.values, (IS.rlh).values)
    res["diag_beta_IS"] = dict(beta=round(float(sl.slope), 3), t=round(float(sl.slope / sl.stderr), 2))
    res["diag_vzdy_long_B_hruby_bp"] = round(float((B.rlh * 1e4).mean()), 3)
    xp = sestav(t, P, patky=True); res["diag_s_patky_B"] = souhrn(xp, ["B"])
    (OUT / "s11_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
