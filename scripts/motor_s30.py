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
def hlasy(C, O0, PC, S, W, TR, m, dec, nov_od, nov_do, zav_od, zav_do):
    """Hlas člena držený od minuty k+1 (int8 matice dny × minuty). nov_od–nov_do: v těchto minutách nic nového neotvírat; zav_od–zav_do: pozice 0.
    Bez obchodu v minutě rozhodnutí se pozice nemění (jako S20)."""
    nd, n = C.shape; P = np.zeros((nd, n), np.int8)
    for d in range(nd):
        if np.isnan(S[d, 0]) or np.isnan(PC[d]):
            continue
        a = max(O0[d], PC[d]); b = min(O0[d], PC[d]); p = 0; j = 0
        for t in range(n):
            P[d, t] = p
            if j < len(dec) and t == dec[j] - 1:
                if not TR[d, t] and not (zav_od[d] <= dec[j] <= zav_do[d]):
                    j += 1; continue
                x = C[d, t]; u = max(a * (1 + m * S[d, t]), W[d, t]); l = min(b * (1 - m * S[d, t]), W[d, t])
                c = 1 if x > u else (-1 if x < l else 0)
                if zav_od[d] <= dec[j] <= zav_do[d]:
                    c = 0
                elif nov_od[d] <= dec[j] <= nov_do[d] and c != p:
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


def rada(D, cleny, npts=0.0, nbp=0.0, objem=True, prvni=30, krok=30, posledni=None, nove=None, zavrit=None, pc=None):
    """cleny: seznam (posun_minut, okno, šířka) s váhou 1/N. nove, zavrit: pole dny × (od, do) v minutách od otevření (pravidla FTMO). pc: vlastní „včerejší zavření“ (jinak konec minulé stejné seance). Vrací DataFrame po platných dnech (páka 1) a průměrnou pozici."""
    n = D["n"]; posledni = posledni or n - 30; nd = len(D["dny"]); W = vwap(D, objem)
    PC = np.r_[np.nan, D["C"][:-1, -1]] if pc is None else np.asarray(pc, float); nic = np.tile([10 ** 6, -1], (nd, 1)); nove = nic if nove is None else nove; zavrit = nic if zavrit is None else zavrit
    okna = {L for _, L, _ in cleny}; S = {L: sigma(D, L) for L in okna}; P = np.zeros(D["C"].shape)
    for h, L, m in cleny:
        P += hlasy(D["C"], D["O"][:, 0], PC, S[L], W, D["TR"], float(m), np.arange(prvni + h, posledni + h + 1, krok), nove[:, 0], nove[:, 1], zavrit[:, 0], zavrit[:, 1])
    P /= len(cleny); g = platne(D, max(okna | {14}))
    R = ucet(P[g], D["O"][g], D["H"][g], D["L"][g], D["C"][g], D["CR"][g], npts, nbp)
    r = pd.DataFrame(R, index=D["dny"][g], columns=["hrube", "obrat", "obrat_cena", "worst", "cas"])
    r["ciste"] = r.hrube - npts * r.obrat_cena - nbp * r.obrat; r["sd"] = sd14(D)[g]; r["lev"] = np.minimum(4.0, 0.02 / r.sd)
    return r, P[g]


@njit
def spolecna_cesta(P1, O1, H1, L1, C1, k1, n1, P2, O2, H2, L2, C2, k2, n2, posun):
    """Dvě nohy v jednom dni na společné ose minut. k = váha·páka (podíl účtu), n = náklad na jednotku obratu, posun[d] = o kolik minut začíná noha 2 později.
    Vrací (výnos dne, nejhorší průběh dne); v každé minutě se bere nejhorší cena obou nohou zároveň (přísnější)."""
    nd = len(posun); R = np.zeros((nd, 2)); T1 = P1.shape[1]; T2 = P2.shape[1]
    for d in range(nd):
        g1 = g2 = w = 0.0; q1 = q2 = 0.0; po = posun[d]
        for t in range(po + T2):
            a = b = 0.0
            if t < T1 and k1[d] > 0:
                if P1[d, t] != q1: g1 -= abs(P1[d, t] - q1) * n1[d] * k1[d]; q1 = P1[d, t]
                if q1 != 0: a = k1[d] * q1 * ((L1[d, t] if q1 > 0 else H1[d, t]) - O1[d, t]) / O1[d, 0]
            j = t - po
            if j >= 0 and k2[d] > 0:
                if P2[d, j] != q2: g2 -= abs(P2[d, j] - q2) * n2[d] * k2[d]; q2 = P2[d, j]
                if q2 != 0: b = k2[d] * q2 * ((L2[d, j] if q2 > 0 else H2[d, j]) - O2[d, j]) / O2[d, 0]
            w = min(w, g1 + g2 + a + b)
            if t < T1 and k1[d] > 0:
                g1 += k1[d] * q1 * ((O1[d, t + 1] if t + 1 < T1 else C1[d, t]) - O1[d, t]) / O1[d, 0]
                if t == T1 - 1: g1 -= abs(q1) * n1[d] * k1[d]; q1 = 0.0
            if j >= 0 and k2[d] > 0:
                g2 += k2[d] * q2 * ((O2[d, j + 1] if j + 1 < T2 else C2[d, j]) - O2[d, j]) / O2[d, 0]
                if j == T2 - 1: g2 -= abs(q2) * n2[d] * k2[d]; q2 = 0.0
        R[d] = (g1 + g2, min(w, g1 + g2))
    return R


def sh(x):
    x = np.asarray(x, float); x = x[~np.isnan(x)]; return float(x.mean() / x.std(ddof=1) * np.sqrt(252)) if len(x) > 2 and x.std() > 0 else float("nan")
