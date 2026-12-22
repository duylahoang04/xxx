"""Obecný motor „pásma šumu“ pro libovolný trh a seanci, s jedním členem (S14f) nebo radou členů (průměr hlasů). S29, S30.
Pravidla člena (hodiny h, okno L, šířka m): každých 30 min (posun h) porovná poslední cenu s pásmem max/min(open, včerejší zavření)·(1 ± m·σ_L)
a s VWAP; hlas +1 / −1 / 0. Pozice = průměr hlasů, plnění za otevření další minuty, na konci seance 0. Rozdíl pozice platí náklad.
Výstup po dnech: hrubý výnos, obrat (Σ|Δpozice|), obrat/cena (na náklad v bodech), nejhorší průběh. Vše při páce 1, v podílu otevření."""
import numpy as np, pandas as pd
from numba import njit

NY = dict(tz="America/New_York", start=570, konec=960)
XETRA = dict(tz="Europe/Berlin", start=540, konec=1050)


def matice(d, tz, start, konec, min_podil=0.97, tol_start=0):
    """Minutová data (UTC index; o,h,l,c,v,c_raw,kontrakt) -> matice platných seancí. Chybějící minuta = poslední cena, bez obchodu."""
    lo = d.index.tz_convert(tz); mn = np.asarray(lo.hour * 60 + lo.minute)
    k = (lo.dayofweek < 5) & (mn >= start) & (mn < konec); d = d[k]; mn = mn[k] - start
    den = lo[k].tz_localize(None).normalize(); u, ix = np.unique(den.values, return_inverse=True); n = konec - start
    M = {s: np.full((len(u), n), np.nan) for s in ("o", "h", "l", "c", "v", "c_raw", "kontrakt")}
    for s in M:
        M[s][ix, mn] = d[s].values.astype(float)
    tr = ~np.isnan(M["c"]); prvni = np.where(tr.any(1), tr.argmax(1), n)
    ok = (tr.sum(1) >= min_podil * n) & (prvni <= tol_start)
    ff = np.maximum.accumulate(np.where(tr, np.arange(n), -1), 1); ff = np.where(ff < 0, prvni[:, None].clip(max=n - 1), ff)
    r = np.arange(len(u))[:, None]; C = M["c"][r, ff]; CR = M["c_raw"][r, ff]; KO = M["kontrakt"][r, ff]
    out = {a: np.where(tr, M[a], C)[ok] for a in ("o", "h", "l")}
    return dict(dny=pd.DatetimeIndex(u[ok]), O=out["o"], H=out["h"], L=out["l"], C=C[ok], V=np.where(tr, M["v"], 0.0)[ok], CR=CR[ok],
                K0=KO[ok, 0], K1=KO[ok, -1], TR=tr[ok], start=start, n=n)


def vwap(D, objem=True):
    v = D["V"] if objem else np.ones_like(D["V"]) * D["TR"]
    tp = (D["H"] + D["L"] + D["C"]) / 3; cv = v.cumsum(1)
    return np.where(cv > 0, (tp * v).cumsum(1) / np.maximum(cv, 1e-12), D["C"])


def platne(D, okno=14):
    """Dny, kde je historie `okno` dní a včera ani dnes se nerolovalo (stejně jako S14)."""
    d = D["dny"]; nd = len(d); g = np.zeros(nd, bool)
    for i in range(okno + 1, nd):
        g[i] = D["K0"][i] == D["K1"][i - 1] and D["K0"][i - 1] == D["K1"][i - 1] and (d[i] - d[i - okno]).days <= 40 * okno / 14
    return g


def sigma(D, okno):
    """Průměr |C_t/O − 1| za předchozích `okno` dní pro každou minutu (bez dneška)."""
    rel = np.abs(D["C"] / D["O"][:, :1] - 1); s = np.full_like(rel, np.nan); cs = np.vstack([np.zeros(rel.shape[1]), rel.cumsum(0)])
    s[okno:] = (cs[okno:-1] - cs[:-1 - okno]) / okno
    return s


def sd14(D, okno=14):
    c = D["C"][:, -1]; r = np.r_[np.nan, c[1:] / c[:-1] - 1]; r[1:][np.diff(D["dny"].values) > np.timedelta64(10, "D")] = np.nan  # díra v datech
    return pd.Series(r).rolling(okno, min_periods=okno - 1).std().shift(1).values


@njit
def hlasy(C, O0, PC, S, W, TR, m, dec, pozdni, zavrit):
    """Hlas člena držený od minuty k+1 (int8 matice dny × minuty). pozdni[d]: od této minuty nic nového neotvírat; zavrit[d]: od této minuty 0.
    Bez obchodu v minutě rozhodnutí se pozice nemění (jako S20)."""
    nd, n = C.shape; P = np.zeros((nd, n), np.int8)
    for d in range(nd):
        if np.isnan(S[d, 0]) or np.isnan(PC[d]):
            continue
        a = max(O0[d], PC[d]); b = min(O0[d], PC[d]); p = 0; j = 0
        for t in range(n):
            P[d, t] = p
            if j < len(dec) and t == dec[j] - 1:
                if not TR[d, t] and dec[j] < zavrit[d]:
                    j += 1; continue
                x = C[d, t]; u = max(a * (1 + m * S[d, t]), W[d, t]); l = min(b * (1 - m * S[d, t]), W[d, t])
                c = 1 if x > u else (-1 if x < l else 0)
                if dec[j] >= zavrit[d]:
                    c = 0
                elif dec[j] >= pozdni[d] and c != p:
                    c = 0
                p = c; j += 1
    return P


@njit
def ucet(P, O, H, L, C, CR, npts, nbp):
    """P: pozice držená v minutě t (od otevření t). Vrací hrubý výnos, obrat, obrat/cena, nejhorší průběh po nákladech, čas v pozici."""
    nd, n = P.shape; R = np.zeros((nd, 5))
    for d in range(nd):
        o0 = O[d, 0]; g = 0.0; tu = 0.0; tp = 0.0; w = 0.0; q = 0.0; cas = 0
        for t in range(n):
            if P[d, t] != q:
                x = abs(P[d, t] - q); tu += x; tp += x / CR[d, t]; q = P[d, t]
            if q != 0:
                cas += 1; e = L[d, t] if q > 0 else H[d, t]
                w = min(w, g + q * (e - O[d, t]) / o0 - npts * tp - nbp * tu)
                k = O[d, t + 1] if t + 1 < n else C[d, t]
                g += q * (k - O[d, t]) / o0
        if q != 0:
            tu += abs(q); tp += abs(q) / CR[d, n - 1]
        R[d] = (g, tu, tp, min(w, g - npts * tp - nbp * tu), cas / n)
    return R


def rada(D, cleny, npts=0.0, nbp=0.0, objem=True, prvni=30, krok=30, posledni=None, pozdni=None, zavrit=None, pc=None):
    """cleny: seznam (posun_minut, okno, šířka) s váhou 1/N. pc: vlastní „včerejší zavření“ (jinak konec minulé stejné seance). Vrací DataFrame po platných dnech (páka 1) a průměrnou pozici."""
    n = D["n"]; posledni = posledni or n - 30; nd = len(D["dny"]); W = vwap(D, objem)
    PC = np.r_[np.nan, D["C"][:-1, -1]] if pc is None else np.asarray(pc, float); big = np.full(nd, 10 ** 6); pozdni = big if pozdni is None else pozdni; zavrit = big if zavrit is None else zavrit
    okna = {L for _, L, _ in cleny}; S = {L: sigma(D, L) for L in okna}; P = np.zeros(D["C"].shape)
    for h, L, m in cleny:
        P += hlasy(D["C"], D["O"][:, 0], PC, S[L], W, D["TR"], float(m), np.arange(prvni + h, posledni + h + 1, krok), pozdni, zavrit)
    P /= len(cleny); g = platne(D, max(okna | {14}))
    R = ucet(P[g], D["O"][g], D["H"][g], D["L"][g], D["C"][g], D["CR"][g], npts, nbp)
    r = pd.DataFrame(R, index=D["dny"][g], columns=["hrube", "obrat", "obrat_cena", "worst", "cas"])
    r["ciste"] = r.hrube - npts * r.obrat_cena - nbp * r.obrat; r["sd"] = sd14(D)[g]; r["lev"] = np.minimum(4.0, 0.02 / r.sd)
    return r, P[g]


def sh(x):
    x = np.asarray(x, float); x = x[~np.isnan(x)]; return float(x.mean() / x.std(ddof=1) * np.sqrt(252)) if len(x) > 2 and x.std() > 0 else float("nan")
