"""S40: předpověď počasí → zemní plyn. Pravidla docs/strategie-s40-prereg.md. python3 scripts/test_s40.py IS|OOS"""
import sys, json, hashlib, numpy as np, pandas as pd
from pathlib import Path
K = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD
D = Path("/mnt/project-files/data"); PR = "docs/strategie-s40-prereg.md"; NAK = 0.0005


SHA = {"s40/denostupne_refc.parquet": "1d0cab9265796ede8bfe64ea4b06e5baf9cf81ca9137bd9d5a148b3dd5a593ee", "s40/denostupne_op.parquet": "106e740be0f59ca90e8933f2c7abee5dea64701ce87d83723d90bf99e641d15b", "s9/s9_upravene.parquet": "23d83fe69f1946071a8f60d7298da22a3d858b54811e6fe72c4782cf85e7e66e"}


def over_data():
    """Data musí být přesně ta, která byla zamčená, a bez děr."""
    for f, h in SHA.items():
        if hashlib.sha256((D / f).read_bytes()).hexdigest() != h: raise SystemExit(f"Data {f} se od zámku změnila.")
    for m in ("refc", "op"):
        x = pd.read_parquet(D / f"s40/denostupne_{m}.parquet")
        if x.shape[1] != 14 or x.isna().any().any() or (x.index.to_series().diff().dropna() != pd.Timedelta("1D")).any(): raise SystemExit("Díra v předpovědích.")


def revize(den):
    """Změna součtu denostupňů pro stejných 13 platných dnů mezi běhy po 24 hodinách."""
    vcera = den.shift(1).where(den.index.to_series().diff() == pd.Timedelta("1D"), axis=0)
    return pd.Series((den.iloc[:, 0:13].to_numpy() - vcera.iloc[:, 1:14].to_numpy()).sum(1), den.index)


def signal(v, k=5, zpozdeni=0):
    c = v.fillna(0).cumsum(); sd = v.rolling(250, min_periods=60).std().shift(1)
    return ((c - c.shift(k)) / (sd * k ** .5)).clip(-2, 2).shift(zpozdeni)


def pozice(z, r):
    return (z.reindex(r.index) * .01 / r.rolling(20).std()).clip(-3, 3)


def vynos(w, r, roll, nak):
    """Pozice z konce dne t drží do konce t+1. Náklady: změna pozice + obě strany přechodu mezi kontrakty."""
    dr = w.shift(1); hrube = dr * r
    return hrube, hrube - nak * dr.diff().abs() - nak * 2 * dr.abs() * roll


def sh(x): x = x.dropna(); return float(x.mean() / x.std() * 252 ** .5)
def t(x): x = x.dropna(); return float(x.mean() / x.std() * len(x) ** .5)


def main(zona):
    over_data(); od, do = SD.otevri("ng_1d", zona, None if zona == "IS" else PR, "S40")
    den = pd.read_parquet(D / "s40" / f"denostupne_{'refc' if zona == 'IS' else 'op'}.parquet"); v = revize(den)
    u = pd.read_parquet(D / "s9/s9_upravene.parquet"); u = u[u.trh == "NG"].copy(); u.index = pd.to_datetime(u.date)
    u = u[:do]; r, roll = u.r, u.roll.astype(float).fillna(0)
    f = lambda z, nak=NAK: tuple(x[od:do].dropna() for x in vynos(pozice(z, r), r, roll, nak))
    z = signal(v); h, c = f(z); c2 = f(z, 2 * NAK)[1]; pul = "2023-11-30" if zona != "IS" else "2014-12-31"
    zz = z.reindex(r.index)[od:do].to_numpy(); rr = r[od:do]; s20 = r.rolling(20).std()[od:do]; ro = roll[od:do]; rng = np.random.default_rng(1); n = len(zz)
    zz = np.nan_to_num(zz); X = (.01 / s20).to_numpy(); R = rr.to_numpy(); RO = ro.to_numpy(); pl = []
    for k in rng.integers(60, n - 60, 10000):
        w = np.clip(np.roll(zz, k) * X, -3, 3); q = w[:-1] * R[1:] - NAK * np.abs(np.diff(w, prepend=0))[:-1] - NAK * 2 * np.abs(w[:-1]) * RO[1:]
        q = q[~np.isnan(q)]; pl.append(q.mean() / q.std() * 252 ** .5)
    p = float((np.array(pl) >= sh(c)).mean()); bez10 = float(c.sort_values()[:-10].sum())
    rok = c.groupby(c.index.year).sum()
    k = {"1 čistý Sharpe ≥ 0,5 a poloviny > 0": bool(sh(c) >= .5 and sh(c[:pul]) > 0 and sh(c[pul:]) > 0), "2 hrubé t ≥ 2": t(h) >= 2,
         "3 2× náklady > 0": sh(c2) > 0, "4 mechanismus p < 0,05": p < .05, "5 bez 10 nejlepších dnů i bez nejlepšího roku > 0": bez10 > 0 and rok.sum() - rok.max() > 0}
    o = dict(zona=zona, od=str(c.index[0].date()), do=str(c.index[-1].date()), dni=len(c), sharpe=sh(c), hruby=sh(h), t_hrube=t(h), dva_x=sh(c2), poloviny=[sh(c[:pul]), sh(c[pul:])],
             p_posun=p, posun_median=float(np.median(pl)), bez10=bez10, propad=float((c.cumsum() - c.cumsum().cummax()).min()), rocni_vynos=float(c.mean() * 252),
             roky={int(a): round(b * 100, 1) for a, b in c.groupby(c.index.year).sum().items()})
    zi = c.index.month.isin([10, 11, 12, 1, 2, 3]); w = pozice(z, r).shift(1)[od:do]
    swap = np.where(w > 0, -.0047 * w, -.0011 * w); ft = vynos(pozice(z, r), r, roll * 0, .0014)[1][od:do] + swap
    o["info"] = dict(zima=sh(c[zi]), leto=sh(c[~zi]), tri_dny=sh(f(signal(v, 3))[1]), o_den_pozdeji=sh(f(signal(v, 5, 1))[1]), ftmo_se_swapem=sh(ft),
                     korelace_cena_revize=float(r.corr(v.reindex(r.index))), jen_long=sh(f(z.clip(lower=0))[1]), jen_short=sh(f(z.clip(upper=0))[1]))
    mz = (r.rolling(5).sum() / (r.rolling(250, min_periods=60).std().shift(1) * 5 ** .5)).clip(-2, 2); m = f(mz)[0]; a = pd.concat([h, m], axis=1).dropna()
    b = a.cov().iloc[0, 1] / a.iloc[:, 1].var(); e = a.iloc[:, 0] - b * a.iloc[:, 1]; o["info"] |= dict(hybnost_5d_hruby=sh(m), korelace_s_hybnosti=float(a.corr().iloc[0, 1]), t_hrube_po_odecteni_hybnosti=t(e))
    if zona != "IS":
        g = SD.zapis("S40", "ng_1d", zona, PR, c.to_numpy()); k["6 DSR ≥ 0,95"] = g["dsr"] >= .95; o["strazce"] = g; o["dsr_N300"] = SD.dsr(c.to_numpy(), 300)[0]
    o["kriteria"] = {a: bool(b) for a, b in k.items()}
    (K / f"vysledky/s40_{zona.lower()}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n"); print(json.dumps(o, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
