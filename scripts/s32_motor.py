"""Motor S32: S14f s volitelným výstupem na VWAP a násobkem velikosti určeným při vstupu. S mult=None a vystup_vwap=False dává přesně S14f (motor_s30)."""
import numpy as np, pandas as pd
from numba import njit
import motor_s30 as M


@njit
def pozice(C, O0, PC, S, W, TR, X, dec, nov_od, nov_do, zav_od, zav_do, vwap_exit):
    """Pozice držená od minuty k+1. X: násobek velikosti (dny × rozhodnutí), platí při vstupu a drží se do výstupu."""
    nd, n = C.shape; P = np.zeros((nd, n))
    for d in range(nd):
        if np.isnan(S[d, 0]) or np.isnan(PC[d]):
            continue
        a = max(O0[d], PC[d]); b = min(O0[d], PC[d]); p = 0; q = 0.0; j = 0
        for t in range(n):
            P[d, t] = q
            if j < len(dec) and t == dec[j] - 1:
                zav = zav_od[d] <= dec[j] <= zav_do[d]
                if not TR[d, t] and not zav:
                    j += 1; continue
                x = C[d, t]; u = max(a * (1 + S[d, t]), W[d, t]); l = min(b * (1 - S[d, t]), W[d, t])
                c = 1 if x > u else (-1 if x < l else 0)
                if vwap_exit and p == 1 and x > W[d, t]: c = 1
                if vwap_exit and p == -1 and x < W[d, t]: c = -1
                if zav: c = 0
                elif nov_od[d] <= dec[j] <= nov_do[d] and c != p: c = 0
                if c != p:
                    p = c; q = c * X[d, j]
                j += 1
    return P


def nasobky(D, kod, dec, W=None):
    """Násobek velikosti pro kód varianty; jen data známá v okamžiku rozhodnutí."""
    C, O, H, L = D["C"], D["O"], D["H"], D["L"]; nd = len(C); PC = np.r_[np.nan, C[:-1, -1]]; X = np.ones((nd, len(dec))); k = np.asarray(dec) - 1
    if kod == "V2":
        X = np.clip(np.abs(C[:, k] / PC[:, None] - 1) / M.sd14(D)[:, None], 0.5, 1.5)
    elif kod == "V3":
        r = pd.Series(np.r_[np.nan, C[1:, -1] / C[:-1, -1] - 1]); X = np.where(r.rolling(5).sum().shift(1).values[:, None] < 0, 1.5, 0.5) * X
    elif kod == "V4":
        z = pd.Series((H.max(1) - L.min(1)) / O[:, 0]); X = np.where((z <= z.rolling(4).min()).shift(1).fillna(False).values[:, None], 1.5, 1.0) * X
    elif kod == "V5":
        z = pd.Series((H[:, :30].max(1) - L[:, :30].min(1)) / O[:, 0]); X = np.clip((z / z.rolling(14).mean().shift(1)).values, 0.5, 1.5)[:, None] * X
    elif kod == "V6":
        u = np.maximum(O[:, 0], PC)[:, None]; s = np.where(C[:, k] > u, 1, -1); X = np.where(s == np.sign(O[:, 0] / PC - 1)[:, None], 1.5, 0.5)
    return np.where(np.isfinite(X), X, 1.0)


def beh(D, kody=(), objem=True, nove=None, zavrit=None, zpozdit=0):
    """Vrací (tabulka dnů jako motor_s30.rada, pozice). kody: podmnožina V1–V8."""
    n = D["n"]; nd = len(D["dny"]); W = M.vwap(D, objem); PC = np.r_[np.nan, D["C"][:-1, -1]]; S = M.sigma(D, 14); g = M.platne(D, 14)
    krok = 15 if "V7" in kody else 60 if "V8" in kody else 30; dec = np.arange(30, n - 30 + 1, krok); nic = np.tile([10 ** 6, -1], (nd, 1)); nove = nic if nove is None else nove; zavrit = nic if zavrit is None else zavrit
    lev = np.minimum(4.0, 0.02 / M.sd14(D)); X = np.ones((nd, len(dec)))
    for k in kody: X = X * nasobky(D, k, dec)
    if "C" in kody: X = np.clip(X, 0.5, 1.5)   # souhrnný násobek kvůli pravidlu FTMO o velikostech
    X = np.minimum(X, 4.0 / np.where(np.isfinite(lev), lev, 4.0)[:, None])
    P = pozice(D["C"], D["O"][:, 0], PC, S, W, D["TR"], X, dec, nove[:, 0], nove[:, 1], zavrit[:, 0], zavrit[:, 1], "V1" in kody)
    if zpozdit: P = np.concatenate([np.zeros((nd, zpozdit)), P[:, :-zpozdit]], 1)
    R = M.ucet(P[g], D["O"][g], D["H"][g], D["L"][g], D["C"][g], D["CR"][g], 0.0, 0.0)
    r = pd.DataFrame(R, index=D["dny"][g], columns=["hrube", "obrat", "obrat_cena", "worst", "cas"]); r["lev"] = lev[g]; r["expo"] = np.abs(P[g]).mean(1); return r, P[g]
