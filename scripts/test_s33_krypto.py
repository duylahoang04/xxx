"""Test S33 podle docs/strategie-s33-prereg.md. python scripts/test_s33_krypto.py <složka dat> OOS|HOLDOUT [nohy]"""
import sys
import numpy as np, pandas as pd
import strazce_dat as SD
from krypto_strategie import FEE, likvidace_denne, likvidace_priprav, likvidace_udalosti, nacti, novacci, sharpe, trend, vesmir
from krypto_vesmir import je_krypto

PR = "docs/strategie-s33-prereg.md"; SK = dict(T=.421, L=1.277, N=.187)


def placebo_t(O, Q, F, od, do, n=1000):
    U = vesmir(O, Q); L = np.log(O); v = L.diff().rolling(30).std(); R = (O.shift(-1) / O - 1 - F); s = sum(np.sign(L.diff(k)) for k in (7, 14, 28)) / 3
    a = (.02 / v / 10).where(U).where(R.notna()).fillna(0)[od:do].values; r = R.fillna(0)[od:do].values; sm = s.fillna(0)[od:do].values
    g = lambda q: (a * q * r).sum(1); sr = lambda x: x.mean() / x.std(); rng = np.random.default_rng(1); z = sr(g(sm))
    return (1 + sum(sr(g(np.roll(sm, k, 0))) >= z for k in rng.integers(20, len(sm) - 20, n))) / (n + 1)


def placebo_l(x, e, n=1000):
    rng = np.random.default_rng(1); p = {s: g.v4.values for s, g in x.groupby("s")}; m = e.hrube.mean()
    return (1 + sum(np.mean(np.concatenate([rng.choice(p[s], k) for s, k in e.s.value_counts().items()])) >= m for _ in range(n))) / (n + 1)


def shluky_t(e):
    d = e.hrube.groupby(e.t.dt.floor("D")).sum(); return d.mean() / d.std() * len(d) ** .5


def starsi(O, Q, F, od, do, n=300):
    p = O.apply(lambda x: x.first_valid_index()); s = [c for c in je_krypto(O) if c != "BTCUSDT"]; X = (O.shift(-1) / O - 1 - F)[od:do]; R = X[s]
    vek = pd.DataFrame({c: (X.index - p[c]).days for c in s}, index=X.index); q = (Q[s].shift(1) > 5e6).loc[od:do]
    novy = ((vek >= 7) & (vek < 90) & R.notna() & q & (p[s] > pd.Timestamp("2020-06-01", tz="UTC"))).sum(axis=1).values
    star = ((vek >= 180) & (vek < 700) & R.notna() & q).values; r = -(R.values - X[["BTCUSDT"]].values); rng = np.random.default_rng(1); out = []
    for _ in range(n):
        por = rng.random(len(s)); g = []  # pevné náhodné pořadí mincí = držené týdny, ne každý den jiné
        for i in range(len(r)):
            j = np.flatnonzero(star[i]); j = j[np.argsort(por[j])][:novy[i]]; g.append(np.nansum(r[i, j]) / max(10, len(j)))
        out.append(sharpe(np.array(g)))
    return np.array(out)


if __name__ == "__main__":
    sl, zona = sys.argv[1:3]; nohy = sys.argv[3] if len(sys.argv) > 3 else "TLNK"
    dny = {}
    for j in nohy: dny[j] = SD.otevri("krypto_top10", zona, PR, f"S33{j}")
    od, do = next(iter(dny.values())); konec = pd.Timestamp(do, tz="UTC") + pd.Timedelta("1D"); O, Q, F = nacti(sl, konec + pd.Timedelta("1D") if zona == "OOS" else None); U = vesmir(O, Q)
    x = likvidace_priprav(sl, U, od, konec.tz_localize(None), okna=(1, 4)); e = likvidace_udalosti(x)
    f = lambda nas: pd.DataFrame(dict(T=trend(O, Q, F, nas=nas)[od:do], N=novacci(O, Q, F, nas=nas)[od:do], L=likvidace_denne(e, od, konec.tz_localize(None), naklady=16e-4 * nas)))
    D, D2, D0 = f(1), f(2), f(0)
    for d in (D, D2, D0): d["K"] = sum(d[j] * SK[j] for j in SK)
    print("korelace\n", D.corr().round(2)); D.to_csv(f"vysledky/s33_denne_{zona}.csv")
    pl = dict(T=placebo_t(O, Q, F, od, do), L=placebo_l(x, e)) if zona == "OOS" else {}
    if zona == "OOS": st = starsi(O, Q, F, od, do); pl["N"] = (1 + (st >= sharpe(D0.N)).sum()) / (1 + len(st)); print("starší mince Sharpe medián", np.median(st).round(2))
    print("L událostí", len(e), "dní", e.t.dt.date.nunique(), "hrubě bp", round(1e4 * e.hrube.mean(), 1), "úspěšnost", round((e.hrube > 0).mean(), 3), "t po dnech", round(shluky_t(e), 2))
    for j in nohy:
        g = D[j]; c = g.cumsum(); v = SD.zapis(f"S33{j}", "krypto_top10", zona, PR, g.values)
        print(f"{j}: čistě {sharpe(g):.2f} hrubě {sharpe(D0[j]):.2f} 2×nákl {sharpe(D2[j]):.2f} roky {g.groupby(g.index.year).apply(sharpe).round(2).to_dict()} výnos/rok {g.mean()*36500:.1f} % vol {g.std()*365**.5*100:.1f} % propad {(c-c.cummax()).min()*100:.1f} % nejhorší den {g.min()*100:.1f} % placebo p {pl.get(j)} DSR {v['dsr']} laťka {v['latka_nahody']} → {v['verdikt']}")
