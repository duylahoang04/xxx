"""Kronos vs. log-HAR: předpověď volatility seance NQ. Prereg: docs/kronos-volatilita-prereg.md
Použití: kronos_volatilita.py predpoved|vyhodnot|selftest  (KRONOS = složka s kódem, KRONOS_MODELY = složka s vahami)"""
import os, sys, numpy as np, pandas as pd
DATA = "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"
OUT = os.environ.get("KRONOS_OUT", "vysledky")
START, VSTUP, H, SEED = "2024-07-01", 276, 13, 20261223
MODELY = {"mini": ("Kronos-mini", "Kronos-Tokenizer-2k", 2048, 16), "small": ("Kronos-small", "Kronos-Tokenizer-base", 512, 6)}


def nacti():
    d = pd.read_parquet(DATA, columns=["o", "h", "l", "c", "v"])
    d.index = d.index.tz_convert("America/New_York").tz_localize(None)
    return d[~d.index.duplicated()]


def dny(d):
    """Na den: ln RV seance (30min) a ln rozpětí noci 18:00-9:30; jen plné seance."""
    r = d.between_time("09:30", "15:59")
    plne = r.groupby(r.index.normalize()).size()
    plne = plne[plne >= 380].index
    b = r.resample("30min").agg({"o": "first", "c": "last"}).dropna()
    b["den"] = b.index.normalize()
    pred = b.groupby("den").c.shift().fillna(b.o)
    rv = np.log((np.log(b.c / pred) ** 2).groupby(b.den).sum())
    n = d[(d.index.time >= pd.Timestamp("18:00").time()) | (d.index.time < pd.Timestamp("09:30").time())]
    g = n.groupby((n.index + pd.Timedelta(hours=6)).normalize())
    noc = np.log(np.log(g.h.max() / g.l.min()))
    return pd.DataFrame({"rv": rv, "noc": noc}).loc[lambda x: x.index.isin(plne)].dropna()


def ols_dopredu(y, X, start):
    """Předpověď dne t jen z dnů < t."""
    X = np.column_stack([np.ones(len(y)), X]); p = np.full(len(y), np.nan)
    for t in range(start, len(y)):
        ok = np.isfinite(X[:t]).all(1)
        if np.isfinite(X[t]).all():
            p[t] = X[t] @ np.linalg.lstsq(X[:t][ok], y[:t][ok], rcond=None)[0]
    return p


def har(t):
    l = t.rv.shift()
    return ols_dopredu(t.rv.values, np.column_stack([l, l.rolling(5).mean(), l.rolling(22).mean(), t.noc]), 500)


def predpoved():
    import torch
    sys.path.insert(0, os.environ["KRONOS"])
    from model import Kronos, KronosPredictor, KronosTokenizer
    M = os.environ["KRONOS_MODELY"]; torch.set_num_threads(4)
    d = nacti(); t = dny(d)
    b = d[d.index >= "2024-05-01"].resample("30min").agg({"o": "first", "h": "max", "l": "min", "c": "last", "v": "sum"}).dropna()
    b.columns = ["open", "high", "low", "close", "volume"]
    D = [x for x in t.index if x >= pd.Timestamp(START)]
    for jm, (mod, tok, ctx, cest) in MODELY.items():
        torch.manual_seed(SEED); f = f"{OUT}/kronos_vol_{jm}.csv"; radky = []
        p = KronosPredictor(Kronos.from_pretrained(f"{M}/{mod}"), KronosTokenizer.from_pretrained(f"{M}/{tok}"), device="cpu", max_context=ctx)
        for i in range(0, len(D), 4):
            blok = D[i:i + 4]; xs = [b[b.index < x + pd.Timedelta(hours=9.5)].tail(VSTUP) for x in blok]
            assert all(len(x) == VSTUP for x in xs)
            ys = [pd.Series(pd.date_range(x + pd.Timedelta(hours=9.5), periods=H, freq="30min")) for x in blok]
            r = p.predict_batch([x for x in xs for _ in range(cest)], [pd.Series(x.index) for x in xs for _ in range(cest)],
                                [y for y in ys for _ in range(cest)], pred_len=H, T=1.0, top_p=0.9, sample_count=1, verbose=False)
            for k, den in enumerate(blok):
                c0 = xs[k].close.iloc[-1]
                l = [np.log((np.diff(np.log(np.r_[c0, q.close.values])) ** 2).sum()) for q in r[k * cest:(k + 1) * cest]]
                radky.append((den.date(), np.mean(l)))
            pd.DataFrame(radky, columns=["den", "lnrv"]).to_csv(f, index=False)
            if i % 80 == 0: print(jm, i, len(D), flush=True)


def nw_t(x, L=21):
    e = x - x.mean(); s = e @ e / len(e)
    for k in range(1, L + 1): s += 2 * (1 - k / (L + 1)) * (e[k:] @ e[:-k]) / len(e)
    return x.mean() / np.sqrt(s / len(e))


def vyhodnot():
    t = dny(nacti()); t["har"] = har(t); t = t[t.index >= START]
    for jm in MODELY:
        k = pd.read_csv(f"{OUT}/kronos_vol_{jm}.csv", parse_dates=["den"]).set_index("den").lnrv
        z = t.join(k.rename("k"), how="inner").dropna(); y = z.rv.values
        P = {n: ols_dopredu(y, z[s].values, 120) for n, s in (("HAR", ["har"]), ("Kronos", ["k"]), ("HAR+Kronos", ["har", "k"]))}
        ok = np.isfinite(P["HAR"]); L = {}
        print(f"\n== {jm}: {ok.sum()} dní")
        for n, p in P.items():
            q = np.exp(y[ok] - p[ok]); s = q.mean(); L[n] = q / s - np.log(q / s) - 1  # poměr srovnán na 1, stejné pro všechny
            print(f"{n:11} QLIKE {L[n].mean():.4f}  R2 {np.corrcoef(y[ok], p[ok])[0, 1] ** 2:.3f}")
        for n in ("Kronos", "HAR+Kronos"):
            print(f"{n} vs HAR: {L[n].mean() / L['HAR'].mean() - 1:+.1%}, t = {nw_t(L[n] - L['HAR']):+.2f}")


def selftest():
    g = np.random.default_rng(0); x = g.normal(size=400); y = 2 + 3 * x + g.normal(size=400) * .1
    p = ols_dopredu(y, x[:, None], 50); assert np.nanmax(abs(p[50:] - y[50:])) < .6
    y2 = y.copy(); y2[300:] = 99; assert np.allclose(ols_dopredu(y2, x[:, None], 50)[50:301], p[50:301])  # budoucnost nevidí
    print("ok")


if __name__ == "__main__":
    {"predpoved": predpoved, "vyhodnot": vyhodnot, "selftest": selftest}[sys.argv[1]]()
