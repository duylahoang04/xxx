"""Test číselného modelu Market Pulse: ladeni (2008-2018) | selftest | test (2019+, jen jednou po zámku)."""
import os, sys, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "prognozy"))
import ciselny_model as M


def zaklady(d, v, jm, t, g):
    """Dva soupeři: (1) prostá historie: všechny výsledky za 5 let; (2) Studentovo t(5), vol posledních 60 dní x odmocnina z H (u VIX historie 1 rok)."""
    x, y, _ = M.rada(d, v, jm); a = y.values[max(0, t - M.H + 1 - 1260):t - M.H + 1]; a = a[np.isfinite(a)]
    bw = max(1.06 * min(a.std(), stats.iqr(a) / 1.34) * (len(a) / 5) ** -.2, 1e-6); m = np.clip((g - g[0]) / (g[-1] - g[0]), 0, 1) * .02
    f = lambda a: stats.norm.cdf((g - a[:, None]) / bw).mean(0)
    s = x.clip(-25, 25).values[t - 59:t + 1].std() * M.H ** .5
    return {"historie 5 let": .98 * f(a) + m, "vol 60 dní": (.98 * f(a[-252:]) + m) if jm == "VIX" else .98 * stats.t.cdf(g / (s * (3 / 5) ** .5), 5) + m}


def body(F, g, y):
    P = np.r_[F[0], np.diff(F), 1 - F[-1]]; k = np.searchsorted(g, y); pit = np.interp(y, g, F) if g[0] < y < g[-1] else (F[0] / 2 if y <= g[0] else 1 - (1 - F[-1]) / 2)
    return np.log(max(P[k], 1e-4)), -np.trapezoid((F - (g >= y)) ** 2, g), pit


def beh(d, v, od, do, varianty):
    dny = [i for i in range(260 + 500, len(d) - M.H) if d.index[i] >= pd.Timestamp(od) and d.index[i] <= pd.Timestamp(do)]
    patky = [i for i in dny if d.index[i + 1].weekofyear != d.index[i].weekofyear] if hasattr(d.index[0], "weekofyear") else [i for i in dny if d.index[i + 1].isocalendar()[1] != d.index[i].isocalendar()[1]]
    R = []
    for i in patky[::2]:
        for jm in M.RADY:
            y = M.rada(d.iloc[:i + M.H + 1], v, jm)[1].values[i]; g, _ = M.mrizka(jm, d["VIX" if jm == "VIX" else "UST10"].iloc[i]); dd = d.iloc[:i + 1]
            if not np.isfinite(y): continue
            for n, F in {**{n: M.cdf_modelu(dd, v, jm, i, g, **k) for n, k in varianty.items()}, **zaklady(dd, v, jm, i, g)}.items():
                l, c, p = body(F, g, y); R.append((d.index[i], jm, n, l, c, p))
    return pd.DataFrame(R, columns="den rada model log crps pit".split())


def nw(x, L=4):
    e = x - x.mean(); s = e @ e / len(e) + sum(2 * (1 - k / (L + 1)) * (e[k:] @ e[:-k]) / len(e) for k in range(1, L + 1)); return x.mean() / (s / len(e)) ** .5


def souhrn(R, hlavni):
    T = R.pivot_table(index="model", columns="rada", values="log")[M.RADY]; T["PRŮMĚR"] = T.mean(axis=1); print("Průměr ln p přihrádky (víc = líp)\n", T.round(3).to_string())
    C = R.pivot_table(index="model", columns="rada", values="crps")[M.RADY]; print("CRPS proti modelu (víc než 1 = model lepší)\n", (C / C.loc[hlavni]).round(3).to_string())
    W = R.pivot_table(index="den", columns="model", values="log")
    for n in W.columns.drop(hlavni): x = (W[hlavni] - W[n]).dropna().values; print(f"{hlavni} − {n}: {x.mean():+.3f}, t {nw(x):+.2f}, {len(x)} období")
    q = R[R.model == hlavni].groupby("rada").pit.agg(v80=lambda p: ((p > .1) & (p < .9)).mean(), v50=lambda p: ((p > .25) & (p < .75)).mean()); print(q.round(2).T.to_string()); a = R[R.model == hlavni].pit; print("v pásmu 80 %:", round(((a > .1) & (a < .9)).mean(), 3))


V = {"HAR+VIX": {}, "HAR bez VIX": {"vix": False}, "okna 22+250": {"okna": (22, 250)}, "VIX jádro 0,3": {"h": .3}}
if __name__ == "__main__":
    r = sys.argv[1]
    if r == "ladeni": d, v = M.nacti("2018-12-31"); souhrn(beh(d, v, "2008-06-01", "2018-12-31", V), "HAR+VIX")
    if r == "test":
        d, v = M.nacti(); R = beh(d, v, "2019-01-01", "2026-12-31", {"model": {}}); R.to_csv("vysledky/market_pulse_test.csv", index=False); souhrn(R, "model")
        R["rok"] = R.den.dt.year; print(R.pivot_table(index="model", columns="rok", values="log").round(3).to_string())
    if r == "selftest":
        d, v = M.nacti("2015-12-31"); t = len(d) - 60; e = d.copy(); e.iloc[t + 1:] *= 3
        for jm in M.RADY:
            g, _ = M.mrizka(jm, d["VIX" if jm == "VIX" else "UST10"].iloc[t]); a, b = M.cdf_modelu(d, v, jm, t, g), M.cdf_modelu(e, v, jm, t, g)
            assert np.allclose(a, b), jm; assert (np.diff(a) > 0).all() and 0 <= a[0] < a[-1] <= 1, jm
        print("ok: budoucnost nevidí, rozdělení je platné")
