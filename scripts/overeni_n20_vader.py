"""Ověření N20: Instagram/TikTok @astongilltrading, „7 strategií Vader bez ztrátového roku“ (Duy 23. 12. 2026 11:00).
Otázka: jak snadno vznikne tabulka „každý rok zelený“ 2020–2026 z pravidel, která autor popsal, a co ta samá pravidla dělala 2010–2019, které neukazuje?
Autor čísla stopů, cílů a prahů netají jen částečně, proto mřížka. Je to audit cizího tvrzení, ne hledání modelu: kdyby se z něj něco bralo, všech variant se počítá do N.
Náklad jako u něj: 1 tick skluzu na stranu + poplatek, z jeho čísel 2,36 USD na obchod MNQ = 1,18 bodu tam a zpět. V jedné minutě má přednost stop."""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s42 as Z  # noqa: E402
NAKLAD = 1.18; NAN = np.nan


def dny():
    x = Z.nacti("nq_1m", "2010-07-01", "2026-11-30"); loc = x.index.tz_localize(None); S = np.asarray((loc + pd.Timedelta(hours=6)).normalize())
    m = np.asarray(loc.hour * 60 + loc.minute); vw = ((x.c * x.v).groupby(S).cumsum() / x.v.groupby(S).cumsum()).values
    M = np.full((6, len(np.unique(S)), 390), NAN); D = pd.DatetimeIndex(np.unique(S)); i = np.searchsorted(D.values, S); r = (m >= 570) & (m < 960)
    for k, s in enumerate("ohlc"): M[k, i[r], m[r] - 570] = x[s].values[r]
    M[4, i[r], m[r] - 570] = vw[r]; n = ~r & ((m >= 1080) | (m < 570)); q = x[n].groupby(i[n]).agg(h=("h", "max"), l=("l", "min")); on = np.full((len(D), 2), NAN); on[q.index] = q.values
    sk = (x.groupby(S).kon.nunique() == 1).values; ok = (np.isfinite(M[0]).sum(1) >= 380) & np.isfinite(M[0, :, 0]) & sk
    for d in np.flatnonzero(ok):
        c = pd.Series(M[3, d]).ffill().values; M[4, d] = pd.Series(M[4, d]).ffill().values
        for k in (0, 1, 2, 3): M[k, d] = np.where(np.isfinite(M[k, d]), M[k, d], c)
    rng = np.nanmax(M[1][ok], 1) - np.nanmin(M[2][ok], 1); return D[ok], M[:5, ok], on[ok], np.r_[NAN, rng[:-1]]


@njit
def obchod(o, h, l, j, e, d, risk, cil, be, T):
    """Od minuty j drží směr d ze vstupu e; stop risk, cíl cil (0 = žádný), be = zisk v bodech, po kterém jde stop na vstup (0 = nikdy)."""
    sl = e - d * risk
    for q in range(j, T):
        a = l[q] if d > 0 else h[q]; b = h[q] if d > 0 else l[q]
        if d * (a - sl) <= 0: return d * ((sl if q == j or d * (o[q] - sl) > 0 else o[q]) - e), q
        if cil > 0 and d * (b - e) > cil: return cil, q
        if be > 0 and d * (b - e) >= be and d * (sl - e) < 0: sl = e
    return d * (o[T] - e), T


@njit
def prulom(M, on, nk, R, polovina, cilR, be, zaver, T, okoli, vwap, hod, jen_long):
    """Průlom prvních R minut, jeden obchod denně. okoli > 0: jen směr podle polohy 9:29 v nočním rozpětí (Havoc). hod: nejdéle minut v obchodě (Reaper)."""
    N = M.shape[1]; out = np.zeros(N)
    for i in range(N):
        o, h, l, c, v = M[0, i], M[1, i], M[2, i], M[3, i], M[4, i]; H = h[:R].max(); L = l[:R].min(); w = H - L
        if w <= 0: continue
        sm = 0
        if okoli > 0:
            p = (o[0] - on[i, 1]) / max(on[i, 0] - on[i, 1], .25)
            if p >= 1 - okoli: sm = 1
            elif p <= okoli: sm = -1
            else: continue
        for q in range(R, T - 5):
            d = 0
            if zaver:
                if (q + 1) % 5: continue
                if c[q] > H: d = 1
                elif c[q] < L: d = -1
                e = c[q]; j = q + 1
            else:
                if h[q] > H and l[q] < L: break
                if h[q] > H: d = 1; e = max(H, o[q])
                elif l[q] < L: d = -1; e = min(L, o[q])
                j = q
            if d == 0: continue
            if sm and d != sm: break
            if (vwap and d * (e - v[q]) <= 0) or (jen_long and d < 0): break
            risk = (w / 2 if polovina else w) + (abs(e - (H if d > 0 else L)) if zaver else 0); t = min(T, j + hod) if hod else T
            out[i] = obchod(o, h, l, j, e, d, risk, cilR * risk, risk if be else 0, t)[0] - nk[i]; break
    return out


@njit
def blackout(M, vr, nk, k, st, ci, maxn):
    """Bariéra k × včerejší rozpětí od otevření, vstup na závěru 30min svíčky za ní na správné straně VWAP, pevný stop a cíl."""
    N = M.shape[1]; out = np.zeros(N)
    for i in range(N):
        A = vr[i]; o, h, l, c, v = M[0, i], M[1, i], M[2, i], M[3, i], M[4, i]
        if not A > 0: continue
        n = 0; volno = 0
        for q in range(29, 359, 30):
            if q < volno or n >= maxn: continue
            d = 1 if c[q] > o[0] + k * A else (-1 if c[q] < o[0] - k * A else 0)
            if d == 0 or d * (c[q] - v[q]) <= 0: continue
            x, volno = obchod(o, h, l, q + 1, c[q], d, st * A, ci * A, 0., 385); out[i] += x - nk[i]; n += 1
    return out


def mrizka(M, on, vr, nk):
    V = {}; F, T = False, True
    for R, pol, ci, be, z in itertools.product((5, 15, 30), (F, T), (1., 1.5, 2., 3., 4.), (F, T), (F, T)): V["Sovereign", R, pol, ci, be, z] = prulom(M, on, nk, R, pol, ci, be, z, 360, 0., F, 0, F)
    for R, pol, ci, ok, vw, t in itertools.product((5, 15, 30), (F, T), (0., 1., 2., 3.), (.2, .33), (F, T), (150, 360)): V["Havoc", R, pol, ci, ok, vw, t] = prulom(M, on, nk, R, pol, ci, F, T, t, ok, vw, 0, F)
    for pol, ci, hod, z, jl in itertools.product((F, T), (0., .5, 1., 2.), (120, 180), (F, T), (F, T)): V["Reaper", 60, pol, ci, hod, z, jl] = prulom(M, on, nk, 60, pol, ci, F, z, 385, 0., F, hod, jl)
    for k, st, ci, n in itertools.product((.2, .3, .4, .5, .6), (.2, .35, .5), (.2, .35, .5, .75, 1.), (1, 3)): V["Blackout", k, st, ci, n] = blackout(M, vr, nk, k, st, ci, n)
    return V


def main():
    D, M, on, vr = dny(); cena = M[0, :, 0]
    def tab(nk): t = pd.DataFrame(mrizka(M, on, vr, nk), index=D); t.columns = pd.Index([tuple(c) for c in t.columns.to_flat_index()], tupleize_cols=False); return t
    X = tab(np.full(len(D), NAKLAD))
    sh = lambda x: x.mean() / x.std() * 252 ** .5; A, B = X["2020":], X[:"2019"]; zel = (A.groupby(A.index.year).sum() > 0).all(); s1, s0 = sh(A), sh(B); fam = pd.Series([c[0] for c in X.columns], X.columns); o = {}
    o["variant"] = X.shape[1]; o["vsech_7_let_zelenych"] = {f: f"{int(zel[fam == f].sum())} z {int((fam == f).sum())}" for f in fam.unique()}; o["Sharpe_2020_26_stred"] = {f: round(float(s1[fam == f].median()), 2) for f in fam.unique()}
    o["Sharpe_2010_19_stred"] = {f: round(float(s0[fam == f].median()), 2) for f in fam.unique()}; z = zel[zel].index
    if len(z): o["zelene_varianty"] = dict(pocet=len(z), sharpe_2020_26=round(float(s1[z].median()), 2), nejlepsi=round(float(s1[z].max()), 2), sharpe_2010_19=round(float(s0[z].median()), 2), zisk_2010_19_podil=round(float((B[z].sum() > 0).mean()), 2))
    n = lambda q: {str(c): [round(float(s1[c]), 2), round(float(s0[c]), 2), round(float(A[c].sum() * 2)), round(float(B[c].sum() * 2))] for c in q}
    top = [s1[(fam == f)].idxmax() for f in fam.unique()]; o["nejlepsi_z_rodiny [Sharpe 20–26, Sharpe 10–19, USD na 1 MNQ 20–26, 10–19]"] = n(top)
    def sml(q):
        a, b = A[q].div(A[q].std()).mean(axis=1), B[q].div(A[q].std()).mean(axis=1); ms = lambda x: round(float((x.resample("ME").sum() > 0).mean() * 100)); return dict(sharpe_20_26=round(float(sh(a)), 2), zelene_mesice=ms(a), sharpe_10_19=round(float(sh(b)), 2), zelene_mesice_10_19=ms(b))
    o["smes_17_nejlepsich"] = sml(list(s1.nlargest(17).index)); i, u = A[:"2023"], A["2024":]; v = list(sh(i).nlargest(17).index); w = u[v].div(i[v].std()).mean(axis=1); y = i[v].div(i[v].std()).mean(axis=1)
    o["poctive: 17 vybranych jen na 2020–23"] = dict(sharpe_2020_23=round(float(sh(y)), 2), sharpe_2024_26=round(float(sh(w)), 2), **{k: x for k, x in sml(v).items() if "10_19" in k})
    # starší roky: pevné body jsou při nízké ceně Nasdaqu nepoměrně drahé, proto i náklad jako stálý podíl z ceny; výsledek v % ceny
    OBD = {"2010-14": ("2010", "2014"), "2015-19": ("2015", "2019"), "2020-23": ("2020", "2023"), "2024-26": ("2024", "2026")}; s14 = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True).a
    for nm, nk in {"0,7 bp z ceny": cena * .7e-4, "FTMO 1,95 bodu": np.full(len(D), 1.95)}.items():
        R = tab(nk).div(cena, axis=0); o["stredni Sharpe rodiny, naklad " + nm] = {f: {k: round(float(sh(R[a:b]).loc[fam == f].median()), 2) for k, (a, b) in OBD.items()} for f in fam.unique()}
    J = R.loc[R.index.intersection(s14.index)]["2020":]; o["korelace se S14f 2020+ (stred rodiny)"] = {f: round(float(J.loc[:, fam == f].corrwith(s14).median()), 2) for f in fam.unique()}; o["S14f Sharpe 2020+"] = round(float(sh(s14["2020":])), 2)
    # štěstí: dny bez výhody (průměr odečten), bloky 5 dní společné všem variantám
    rng = np.random.default_rng(19); Q = (A - A.mean()).values; L = A.index.year.values; P = []; nej = []
    for _ in range(300):
        j = ((rng.integers(0, len(Q), len(Q) // 5 + 1)[:, None] + np.arange(5)).ravel()[:len(Q)]) % len(Q); q = Q[j]; P.append(int(np.all([q[L == r].sum(0) > 0 for r in np.unique(L)], axis=0).sum())); nej.append(float((q.mean(0) / q.std(0)).max() * 252 ** .5))
    o["stesti_bez_vyhody"] = dict(prumer_zelenych=round(float(np.mean(P)), 1), aspon_jedna=round(float(np.mean(np.array(P) > 0)), 2), nejlepsi_sharpe_median=round(float(np.median(nej)), 2), nejlepsi_sharpe_95=round(float(np.percentile(nej, 95)), 2))
    (K / "vysledky/n20_vader.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1)); return X


if __name__ == "__main__":
    main()
