"""Jak často má S14f kontrolovat trh: každou 1 až 60 minut, všechny posuny začátku. Jen popis známých dat, nic se podle něj nevybírá (docs/mapa-casu-s14f.md).
python3 scripts/mapa_casu_s14f.py -> vysledky/s14f_casy.json. Řádek „oboje“: vstup i výstup po k minutách. „jen výstup“: vstup po 30 minutách, zavírat se smí po k minutách."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import ftmo_soulad_s14f as fs, test_s14x as X  # noqa: E402
KROKY = [1, 2, 3, 5, 10, 15, 20, 30, 60]; OBD = {"2010–2018": slice(None, "2018"), "2019–2026": slice("2019", "2026-11-30")}
OD, DO = 600, 930  # 10:00 až 15:30 New York, jako robot


def zakaz(d):
    """Stejný zákaz jako robot, jen platí pro celé úseky, ne jen pro půlhodiny: před volnem od 15:00 nic nového, den Fedu 13:30–14:29 bez pozice."""
    zak, fl = X.fs.zakaz_dne(d); m = set()
    for T in zak: m |= set(range(T, T + 30))
    return m, fl


def den(o, h, l, c, v, sig, pc, zak, flat, nakl, L, vstupy, vystupy):
    """Jako test_s14x.den bez cíle, ale s oddělenými minutami pro vstup a pro výstup."""
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig); cv = np.cumsum(v); vw = np.where(cv > 0, np.cumsum((h + l + c) / 3 * v) / np.maximum(cv, 1e-9), c)
    cil = np.zeros(391, int); cil[1:] = np.where(c > np.maximum(ub, vw), 1, np.where(c < np.minimum(lb, vw), -1, 0)); p = 0; kn = w = 0.; n = 0; vs = 0.
    for m in range(390):
        T = m + 570; ve, vy = T in vstupy, T in vystupy
        if ve or vy:
            a = cil[m]
            if T in zak: a = 0 if (flat is not None and T >= flat) or a != p else a
            if a != p:
                if p: w = min(w, kn + ((l[m] if p > 0 else h[m]) / vs - 1) * p - nakl / 2); kn += (o[m] / vs - 1) * p - nakl; p = 0
                if a and ve: p, vs = a, o[m]; n += 1
        if p:
            b = kn + ((l[m] if p > 0 else h[m]) / vs - 1) * p - nakl / 2; w = min(w, b)
            if b * L <= -X.STOP: return -X.STOP - X.SKL, n
    if p: kn += (c[389] / vs - 1) * p - nakl
    return kn * L, n


def beh(a):
    druh, k, pos, x = a; dny, O, H, Lo, C, V, CR, KON = D; cs = set(range(OD + pos, DO + 1, k)); vst = cs if druh == "oboje" else set(range(OD, DO + 1, 30)); R = []
    rel = np.abs(C / O[:, :1] - 1); dr = np.r_[np.nan, C[1:, -1] / C[:-1, -1] - 1]
    for i in range(15, len(dny)):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1] or (dny[i] - dny[i - 14]).days > 40: continue
        L = min(4., .02 / np.nanstd(dr[i - 14:i], ddof=1)) * X.NAS; nk = (.78e-4 if dny[i].year < 2019 else 1.95 / CR[i][0]) * x
        R.append((dny[i], *den(O[i], H[i], Lo[i], C[i], V[i], rel[i - 14:i].mean(0), C[i - 1, -1], *ZAK[i], nk, L, vst, cs)))
    return a, X.pd.DataFrame(R, columns=["den", "r", "n"]).set_index("den")


if __name__ == "__main__":
    D = X.S.matice(X.S.nacti()); ZAK = [zakaz(d.date()) for d in D[0]]
    # kontrola: po 30 minutách od 10:00 musí vyjít totéž jako test S14x bez cíle
    X.ZAK = [fs.zakaz_dne(d.date()) for d in D[0]]; z = X.beh(D, "bez", 0)[0].r; m = np.abs(beh(("oboje", 30, 0, 1.))[1].r.values - z.values).max(); print("kontrola proti S14x:", m); assert m < 1e-9
    U = [(d, k, p, x) for d in ("oboje", "vystup") for k in KROKY for p in ((0, k // 3, 2 * k // 3) if k >= 3 else (0,)) for x in ((1., 0.) if d == "oboje" else (1.,))]
    with Pool() as P: V = dict(P.imap_unordered(beh, U))
    o = {}
    for d in ("oboje", "vystup"):
        for k in KROKY:
            for n, s in OBD.items():
                A = [V[(d, k, p, 1.)][s] for (e, q, p, x) in U if (e, q, x) == (d, k, 1.)]; hr = [round(float(X.sh(V[(d, k, p, 0.)].r[s])), 2) for (e, q, p, x) in U if (e, q, x) == (d, k, 0.)]
                c = A[0].r.cumsum(); o.setdefault(f"{d}_{k}", {})[n] = dict(sharpe=round(float(X.sh(A[0].r)), 2), posuny=[round(float(X.sh(a.r)), 2) for a in A], bez_nakladu=hr, rocne=round(float(A[0].r.mean() * 25200), 1), propad=round(float((c - np.maximum(c.cummax(), 0)).min() * 100), 1), obchodu_rok=round(float(A[0].n.mean() * 252)))
            print(d, k, o[f"{d}_{k}"], flush=True)
    (K / "vysledky/s14f_casy.json").write_text(json.dumps(o, ensure_ascii=False, indent=1))
