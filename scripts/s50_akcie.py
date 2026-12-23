"""S50: akciový model z více slabých signálů (docs/vyvoj-s50-plan.md).
python3 scripts/s50_akcie.py ADRESAR_DAT [DO_ROKU]   výběr na 2005-2018; roky 2019+ jen přes test_s50.py po zámku."""
import sys, glob, json
import numpy as np, pandas as pd
SEKT = ["XLK", "XLF", "XLE", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB"]; SIG = list("abcdef")
VAR = {"V1": "abcd", "V2": "abcdef", "V3": "cef", **{s: s for s in SIG}}
MRTVE_FONDY = set('TVIX VIIX XIV ZIV UVXY TYH TYP BGU BGZ FAS FAZ TNA TZA ERX ERY EDC EDZ LBJ DPK DXO DTO UYG SKF SRS URE DUG DIG SDS SSO QID QLD UWM TWM DXD DDM MZZ MVV SMN UYM FXP XPP EEV EET EFZ EFO QQQQ HHH OIH SMH BBH PPH RTH RKH UTH TTH IAH BHH MKH IWZ UWTI DWTI UGAZ DGAZ NUGT DUST JNUG JDST USLV DSLV GASL VXX VXZ RSX OIL GAZ MDY DIA EWJ IYR ITB GLD SLV USO UNG'.split())
POMERY = np.array([2, 3, 4, 5, 6, 7, 8, 10, 15, 20, 25, 30, 40, 50, 1.5, 4 / 3, 2.5, 5 / 4]); POMERY = np.r_[POMERY, 1 / POMERY]


def nacti(adr, od, do, etf):
    s = [f for f in sorted(glob.glob(f"{adr}/d_*.parquet")) if od <= int(f[-15:-11] if f[-15:-11].isdigit() else f.split("d_")[-1][:4]) <= do]
    d = pd.concat([pd.read_parquet(f, columns=["ticker", "den", "o", "c", "v", "usd", "p1000"]) for f in s]); d["den"] = pd.to_datetime(d.den)
    med = d.groupby("ticker").usd.max(); ok = set(med[med > 2e7].index) | set(SEKT) | {"SPY"}      # zmenšení paměti: nikdy nelikvidní akcie se do 500 nedostane
    d = d[d.ticker.isin(ok)]; T = {k: d.pivot_table(index="den", columns="ticker", values=k, aggfunc="last") for k in ("o", "c", "usd", "p1000")}; return T


def ocisti(T):
    """Zpětné očištění o splity: skok zavření->otevření blízko poměru splitu bez výbuchu obratu v USD."""
    c, o, u = T["c"], T["o"], T["usd"]; cp = c.ffill(limit=5).shift(); r = o / cp; um = u.rolling(60, min_periods=10).median().shift()
    lr = np.log(r.values); blizko = np.full(r.shape, np.nan)
    for q in POMERY:
        m = (np.abs(lr + np.log(q)) < (.06 if (q >= 1.9 or q <= .53) else .015)) & np.isnan(blizko); blizko[m] = q
    klid = (u / um).values < 3.5; f = np.where(np.isfinite(blizko) & klid & (np.abs(lr) > np.log(1.22)), blizko, 1.0)
    F = pd.DataFrame(f, r.index, r.columns); kum = F.cumprod(); return {k: T[k] * kum for k in ("o", "c", "p1000")}, F


def signaly(C, U, dny_seg):
    r = C.pct_change(fill_method=None); r = r.where(r.abs() < .8); m = r["SPY"]; S = {}
    lr = np.log1p(r); s21 = lr.rolling(21, min_periods=18).sum()
    return r, m, lr, s21


def poradi(x, maska): return x.where(maska).rank(axis=1, pct=True)


def priprav(T, etf):
    A, F = ocisti(T); C, P = A["c"], A["p1000"]; U = T["usd"]; r = C.pct_change(fill_method=None); vad = r.abs() > .8; r = r.mask(vad); lr = np.log1p(r)
    m = r["SPY"]; akcie = [k for k in C if k not in etf and k not in SEKT and k != "SPY"]; R = r[akcie]; dni = C.index
    hist = R.notna().rolling(252, min_periods=1).sum() >= 240; u60 = U[akcie].rolling(60, min_periods=50).median()
    ziv = C[akcie].notna(); maska0 = hist & ziv & (T["c"][akcie] > 5); rk = u60.where(maska0).rank(axis=1, ascending=False); M = rk <= 500
    s21 = lr[akcie].rolling(21, min_periods=19).sum(); sek21 = lr[SEKT].rolling(21, min_periods=19).sum(); idx = np.arange(260, len(dni) - 1, 5)
    X = {s: np.full((len(idx), len(akcie)), np.nan) for s in SIG}; B = X["a"].copy(); rv, sv, mv = R.values, r[SEKT].values, m.values
    mx = R.rolling(21, min_periods=19).max(); mom = lr[akcie].rolling(231, min_periods=210).sum().shift(21)
    ru = (U[akcie] / U[akcie].rolling(63, min_periods=40).median().shift()).values; ab = R.sub(m, axis=0).values; cum = lr[akcie].fillna(0).cumsum(); kdy = R.notna().cumsum()
    for j, i in enumerate(idx):
        k = np.where(M.values[i])[0]
        if len(k) < 100: continue
        W = np.nan_to_num(rv[i - 251:i + 1][:, k]); W0 = W - W.mean(0); mm = np.nan_to_num(mv[i - 251:i + 1]); B[j, k] = W0.T @ (mm - mm.mean()) / ((mm - mm.mean()) ** 2).sum()
        Z = np.nan_to_num(sv[i - 251:i + 1]); Z = (Z - Z.mean(0)) / (Z.std(0) + 1e-12); g = np.argmax(Z.T @ W0, axis=0) if False else np.argmax((Z.T @ W0) / (W0.std(0) + 1e-12), axis=0)
        X["b"][j, k] = sek21.values[i, g]; X["a"][j, k] = -(s21.values[i, k] - sek21.values[i, g]); X["c"][j, k] = -mx.values[i, k]; X["e"][j, k] = mom.values[i, k]
        w = ru[i - 62:i + 1][:, k]; q = np.argmax(np.nan_to_num(w, nan=-1), axis=0); X["f"][j, k] = ab[i - 62:i + 1][:, k][q, np.arange(len(k))]
        z = []                                                                      # stejné okno příštích 21 dní v minulých letech
        for y in range(1, 6):
            a = i - 252 * y
            if a >= 0: v = cum.values[a + 21, k] - cum.values[a, k]; z.append(np.where(kdy.values[a + 21, k] - kdy.values[a, k] >= 19, v, np.nan))
        if z: X["d"][j, k] = np.nanmean(np.vstack([np.full(len(k), np.nan)] + z), axis=0) if np.isfinite(z).any() else np.nan
    X = {s: pd.DataFrame(v, dni[idx], akcie) for s, v in X.items()}; B = pd.DataFrame(B, dni[idx], akcie)
    Mi = M.loc[dni[idx]]; Q = {s: poradi(X[s], Mi) .where(Mi).fillna(.5).where(Mi) for s in SIG}
    return dict(C=C, P=P, r=r, akcie=akcie, idx=idx, dni=dni, Q=Q, B=B, M=Mi, F=F)


def portfolio(D, sig, naklad=5., pujc=.005, cil=.10, maxhr=4., zpozd=1):
    dni, idx, ak = D["dni"], D["idx"], D["akcie"]; sk = sum(D["Q"][s] for s in sig) / len(sig); sk = sk.rank(axis=1, pct=True).values; n = len(ak)
    # výnosy z 10:00 na 10:00; když akcie zmizí, poslední známá cena
    P = D["P"]; Pn = P[ak].ffill(limit=5); y = Pn.pct_change(fill_method=None); y = y.mask(y.abs() > .8).fillna(0).values; spy = P["SPY"].pct_change(fill_method=None).fillna(0).values
    st = np.zeros(n); W = np.zeros((len(dni), n)); H = np.zeros(len(dni)); w = np.zeros(n); h = 0.; plan = {i + zpozd: j for j, i in enumerate(idx)}
    for t in range(len(dni)):
        if t in plan:
            j = plan[t]; s = sk[j]; ok = np.isfinite(s); st[~ok] = 0; st[(st > 0) & (s < .5)] = 0; st[(st < 0) & (s > .5)] = 0; st[ok & (s > .9)] = 1; st[ok & (s <= .1)] = -1
            L, K = (st > 0).sum(), (st < 0).sum(); w = np.where(st > 0, 1 / max(L, 1), 0) - np.where(st < 0, 1 / max(K, 1), 0); h = -np.nansum(w * D["B"].values[j])
        W[t] = w; H[t] = h                                                          # drženo od 10:00 dne t do 10:00 dne t+1
    g = np.r_[0, (W[:-1] * y[1:]).sum(1) + H[:-1] * spy[1:]]; ob = np.r_[0, np.abs(np.diff(W, axis=0)).sum(1)]; obh = np.r_[0, np.abs(np.diff(H))]; kr = np.r_[0, np.where(W[:-1] < 0, -W[:-1], 0).sum(1)]
    o = pd.DataFrame(dict(h=g, ob=ob, n=g - ob * naklad * 1e-4 - obh * 1e-4 - kr * pujc / 252, pocet=(W != 0).sum(1), hr=np.abs(W).sum(1) + np.abs(H)), dni).iloc[idx[0] + 2:]
    v = o.h.rolling(60, min_periods=40).std().shift() * np.sqrt(252); k = (cil / v).clip(upper=maxhr / 2).fillna(1.); o["paka"] = k; o["hv"] = o.h * k; o["nv"] = o.n * k; return o


sh = lambda x: float(x.mean() / x.std() * np.sqrt(252)) if len(x) and x.std() > 0 else 0.


def etf_seznam(adr):
    a = pd.read_csv(f"{adr}/../nasdaqlisted.txt", sep="|"); b = pd.read_csv(f"{adr}/../otherlisted.txt", sep="|"); return MRTVE_FONDY | set(a[a.ETF == "Y"].Symbol) | set(b[b.ETF == "Y"]["ACT Symbol"])
