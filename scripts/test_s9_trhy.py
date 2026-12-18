"""Test S9: varianta A (pravidla S6) a B (TSMOM, Moskowitz-Ooi-Pedersen 2012) na 30 futures trzích, verdikt podle portfolia.
Předregistrace docs/strategie-s9-prereg.md (commit d3bbd9b). Zamčený rok se otevře jen pro variantu, která splní kritéria 1–4.
"""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
TICK = {"ES": .25, "NQ": .25, "YM": 1, "RTY": .1, "NKD": 5, "6E": .00005, "6J": .0000005, "6B": .0001, "6A": .00005,
        "6C": .00005, "6S": .00005, "6N": .00005, "6M": .00001, "6Z": .000025, "6L": .00005, "CL": .01, "HO": .0001,
        "RB": .0001, "NG": .001, "GC": .1, "SI": .005, "HG": .0005, "PL": .1, "ZT": 1 / 256, "ZF": 1 / 128, "ZN": 1 / 64,
        "ZB": 1 / 32, "ZC": .25, "ZW": .25, "ZS": .25}
PRIRAZKA = 0.025; ZAC, KON, HOLD_KON = "2011-07-01", "2025-11-30", "2026-12-17"
rng = np.random.default_rng(909)


@njit(cache=False)
def sim_a(o, h, l, c, cr, nad, pod, atr, tick, ts, tstop, riz0, prir):
    n = len(c); eqc = np.ones(n); eqm = np.ones(n); akt = np.zeros(n, np.bool_)
    eq = 1.0; pos = 0; qty = 0.0; P = 0.0; st = 0.0; eqv = 0.0; cash = 1.0; riz = riz0; ztr = 0
    for d in range(1, n):
        p = d - 1; eq0 = eq
        if pos != 0 and ((pos == 1 and pod[p]) or (pos == -1 and nad[p])):
            x = o[d]; eq = cash + qty * pos * (x - P) - qty * x * ts * tick / cr[d]
            akt[d] = True
            if eq < eqv:
                ztr += 1; riz = riz0 / 2
            else:
                ztr = 0; riz = riz0
            pos = 0; cash = eq
        if pos == 0 and atr[p] > 0 and ztr < 2:
            sm = 1 if nad[p] else (-1 if pod[p] else 0)
            if sm != 0:
                P = o[d]; st = P - sm * 2.0 * atr[p]
                notional = min(eq * riz / (2.0 * atr[p] / P), 2.0 * eq); qty = notional / P
                eqv = eq; cash = eq - notional * ts * tick / cr[d]; eq = cash; pos = sm; akt[d] = True
        if ztr >= 2:
            ztr = 0  # blok platí jen pro tento den
        mn = eq
        if pos != 0:
            cash -= qty * o[d] * prir / 252.0
            akt[d] = True
            if (pos == 1 and l[d] <= st) or (pos == -1 and h[d] >= st):
                x = min(st, o[d]) if pos == 1 else max(st, o[d])
                eq = cash + qty * pos * (x - P) - qty * x * (ts + tstop) * tick / cr[d]
                mn = min(mn, eq)
                if eq < eqv:
                    ztr += 1; riz = riz0 / 2
                else:
                    ztr = 0; riz = riz0
                pos = 0; cash = eq
            else:
                w = l[d] if pos == 1 else h[d]
                mn = min(mn, cash + qty * pos * (w - P))
                eq = cash + qty * pos * (c[d] - P)
        eqc[d] = eq; eqm[d] = min(mn, eq, eq0)
    return eqc, eqm, akt


@njit(cache=False)
def mc_ftmo(r, rmin, akt, paths, blok, okno, seed):
    np.random.seed(seed)
    nd = len(r); ok = 0
    for p in range(paths):
        den = 0; konec = False; prosel = False
        for faze in range(2):
            cil = 1.10 if faze == 0 else 1.05
            E = 1.0; obch = 0; hotovo = False
            while den < okno and not hotovo and not konec:
                s0 = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = s0 + j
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


def nacti():
    d = pd.read_parquet(K / "data" / "s9_upravene.parquet")
    trhy = {}
    for t, g in d.groupby("trh"):
        g = g.set_index("date").sort_index()
        c = g.c; trr = np.maximum(g.h - g.l, np.maximum((g.h - c.shift()).abs(), (g.l - c.shift()).abs()))
        ma = c.rolling(50).mean()
        g["atr"] = trr.rolling(20).mean().fillna(0); g["nad"] = (c > ma); g["pod"] = (c < ma)
        trhy[t] = g
    return trhy


def beh_a(g, t, posun=0, ts=1.5):
    nad, pod = g.nad.values, g.pod.values
    if posun:
        nad, pod = np.roll(nad, posun), np.roll(pod, posun)
    eqc, eqm, akt = sim_a(*(g[x].values.astype(float) for x in ("o", "h", "l", "c", "c_raw")), nad, pod,
                          g.atr.values, TICK[t], ts, 2.0, 0.01, PRIRAZKA)
    prev = np.r_[1.0, eqc[:-1]]
    r = eqc / prev - 1; rm = np.minimum(eqm / prev - 1, r)
    ok = np.arange(len(r)) >= 60
    return pd.DataFrame({"r": np.where(ok, r, np.nan), "rmin": np.where(ok, rm, np.nan), "akt": akt & ok}, index=g.index)


_BC = {}


def _b_zaklad(g, t):
    if t in _BC:
        return _BC[t]
    r = g.r.values; n = len(r)
    var = np.zeros(n); dl = 60 / 61; v = r[1:61].var() if n > 61 else 1e-4
    for i in range(n):
        var[i] = v
        v = dl * v + (1 - dl) * r[i] ** 2  # var[i] = info do i-1 včetně; na konci dne i aktualizujeme
    sig_ann = np.sqrt(np.r_[var[1:], v] * 261)  # σ známé na close dne i (včetně r[i])
    me = g.index.to_series().groupby(g.index.to_period("M")).transform("max").values == g.index.values
    c = g.c.values
    w = np.zeros(n); cur_s = 0.0; cur_m = 0.0; sgn = np.zeros(n)
    for i in range(n):
        if me[i] and i >= 252 and sig_ann[i] > 0:
            cur_s = np.sign(c[i] / c[i - 252] - 1); cur_m = 0.40 / sig_ann[i]
        sgn[i] = cur_s; w[i] = cur_m  # platí od dne i+1
    _BC[t] = (r, n, c, w, sgn)
    return _BC[t]


def beh_b(g, t, posun=0, ts=1.5):
    r, n, c, w, sgn = _b_zaklad(g, t)
    if posun:
        sgn = np.roll(sgn, posun)
    pw = np.r_[0.0, (sgn * w)[:-1]]  # váha držená během dne i
    zm = np.abs(np.diff(np.r_[0.0, pw]))
    cr = g.c_raw.values; crp = np.r_[cr[0], cr[:-1]]
    naklad = zm * ts * TICK[t] / crp
    cprev = np.r_[c[0], c[:-1]]
    wl = np.where(pw > 0, g.l.values / cprev - 1, g.h.values / cprev - 1) * pw
    ret = pw * r - np.abs(pw) * PRIRAZKA / 252 - naklad
    rmin = np.minimum(wl - np.abs(pw) * PRIRAZKA / 252 - naklad, ret)
    ok = (np.arange(n) >= 253) & (np.abs(np.r_[0.0, pw[1:]]) >= 0)
    return pd.DataFrame({"r": np.where(ok, ret, np.nan), "rmin": np.where(ok, rmin, np.nan), "akt": (pw != 0) & ok},
                        index=g.index)


def portfolio(per):
    R = pd.DataFrame({t: x.r for t, x in per.items()}); M = pd.DataFrame({t: x.rmin for t, x in per.items()})
    A = pd.DataFrame({t: x.akt for t, x in per.items()}).fillna(False)
    return pd.DataFrame({"r": R.mean(axis=1), "rmin": M.mean(axis=1), "akt": A.any(axis=1)}).dropna()


def sh(r):
    r = np.asarray(r); return float(r.mean() / r.std() * math.sqrt(252)) if len(r) > 20 and r.std() > 0 else float("nan")


def dsr(r, sr_var, N):
    T = len(r); s = r.mean() / r.std(); g3 = stats.skew(r); g4 = stats.kurtosis(r, fisher=False); em = 0.5772156649
    s0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    return float(stats.norm.cdf((s - s0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * s + (g4 - 1) / 4 * s * s)))


def metr(p):
    r = p.r.values; eq = np.cumprod(1 + r); pk = np.maximum.accumulate(np.r_[1, eq])[:-1]
    eqmn = np.r_[1, eq[:-1]] * (1 + p.rmin.values)
    roky = len(r) / 252
    return dict(sharpe=sh(r), vol=float(r.std() * math.sqrt(252) * 100), cagr=float((eq[-1] ** (1 / roky) - 1) * 100),
                maxdd=float(np.max(1 - np.minimum(eq, eqmn) / pk) * 100), dni=len(r))


def vyhodnot(nazev, fn, trhy):
    per = {t: fn(g, t) for t, g in trhy.items()}
    P = portfolio(per); E = P.loc[ZAC:KON]
    h1, h2 = E.loc[:"2018-06-30"], E.loc["2018-07-01":]
    res = dict(varianta=nazev, **{f"celé_{k}": v for k, v in metr(E).items()}, sharpe_h1=sh(h1.r), sharpe_h2=sh(h2.r))
    res["dsr"] = dsr(E.r.values, (0.5 / math.sqrt(252)) ** 2, 104)
    # stres 3 ticky
    per3 = {t: fn(g, t, 0, 3.0) for t, g in trhy.items()}
    res["sharpe_3ticky"] = sh(portfolio(per3).loc[ZAC:KON].r)
    # jednotlivé trhy
    rows = []
    for t, x in per.items():
        e = x.loc[ZAC:KON].dropna()
        if len(e) < 252:
            continue
        s = sh(e.r); roky = len(e) / 252
        rows.append(dict(varianta=nazev, trh=t, sharpe=s, let=roky, p=float(1 - stats.norm.cdf(s * math.sqrt(roky))),
                         h1=sh(e.loc[:"2018-06-30"].r), h2=sh(e.loc["2018-07-01":].r)))
    tr = pd.DataFrame(rows).sort_values("p")
    m = len(tr); tr["bh_prah"] = 0.10 * np.arange(1, m + 1) / m
    ok = tr.p.values <= tr.bh_prah.values; kmax = np.flatnonzero(ok).max() + 1 if ok.any() else 0
    tr["bh_projde"] = np.arange(m) < kmax; tr["obe_poloviny"] = (tr.h1 > 0) & (tr.h2 > 0)
    # permutace (stejný posun všech trhů)
    s0 = res["celé_sharpe"]; nmin = min(len(g) for g in trhy.values()); perm = []
    for _ in range(1000):
        k = int(rng.integers(60, nmin - 60))
        perm.append(sh(portfolio({t: fn(g, t, k) for t, g in trhy.items()}).loc[ZAC:KON].r))
    perm = np.array(perm); res["p_perm"] = float((perm >= s0).mean()); res["perm_median"] = float(np.median(perm))
    # FTMO
    mc = []; r = E.r.values; rm = E.rmin.values; akt = E.akt.values
    sd = r.std() * math.sqrt(252)
    for vol in (0.05, 0.10, 0.15, 0.20, 0.25):
        kf = vol / sd; rs, rms = r * kf, rm * kf; mu = rs.mean()
        for okno in (126, 1260):
            pp = mc_ftmo(rs, rms, akt, 100_000, 20, okno, 1)
            p0 = mc_ftmo(rs - mu, np.minimum(rms - mu, 0.0), akt, 100_000, 20, okno, 2)
            mc.append(dict(varianta=nazev, vol=vol, okno=okno, projiti=pp * 100, bez_vyhody=p0 * 100, rozdil=(pp - p0) * 100))
    mc = pd.DataFrame(mc); b = mc[mc.okno == 126].sort_values("projiti").iloc[-1]
    res.update(ftmo126_nej=float(b.projiti), ftmo126_bez=float(b.bez_vyhody), ftmo126_vol=float(b.vol))
    k = [res["celé_sharpe"] >= 0.8 and res["sharpe_h1"] > 0 and res["sharpe_h2"] > 0, res["dsr"] >= 0.9,
         res["p_perm"] < 0.05, b.projiti >= 40 and b.projiti - b.bez_vyhody >= 15]
    res["kriteria"] = [bool(x) for x in k]; res["kriteria_1_4"] = bool(all(k))
    if all(k):  # zamčený rok – otevírá se jen pro vítěze
        res["zamceny_rok_sharpe"] = sh(P.loc["2025-12-01":HOLD_KON].r)
    P.to_csv(OUT / f"s9_portfolio_{nazev}.csv")
    return res, tr, mc


def main():
    trhy = nacti()
    vs = []; trs = []; mcs = []
    for nazev, fn in (("A", beh_a), ("B", beh_b)):
        res, tr, mc = vyhodnot(nazev, fn, trhy)
        print(json.dumps(res, ensure_ascii=False, indent=1), flush=True)
        vs.append(res); trs.append(tr); mcs.append(mc)
    pd.set_option("display.width", 250)
    T = pd.concat(trs); print(T.round(3).to_string(index=False))
    M = pd.concat(mcs); print(M.round(2).to_string(index=False))
    T.to_csv(OUT / "s9_trhy.csv", index=False); M.to_csv(OUT / "s9_mc_ftmo.csv", index=False)
    json.dump(vs, open(OUT / "s9_souhrn.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
