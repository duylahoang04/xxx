"""S14f s cílem zisku. Prereg docs/test-s14x-vystup-prereg.md.  python3 scripts/test_s14x.py -> vysledky/s14x.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import ftmo_soulad_s14f as fs, risk_challenge as rc, strazce_dat as sd  # noqa: E402
S = fs.S; PREREG = "docs/test-s14x-vystup-prereg.md"; NAS = .8564; STOP = .015; SKL = .0002; INF = 1e9
CENA = [.25, .5, .75, 1, 1.5, 2, 3, 5, 10]; UCET = [.5, 1, 1.5, 2, 3, 5, 10]
VERZE = [("bez", 0)] + [("cena", x) for x in CENA] + [("ucet", x) for x in UCET]; JM = [f"{a}_{b}" if a != "bez" else "bez" for a, b in VERZE]
sh = S.sharpe


def den(o, h, l, c, v, sig, pc, zak, flat, nakl, L, druh, cil_, stop):
    """Jeden den po minutách. Vrací (výsledek účtu, nejhorší okamžik, obchody, zásah stopu). Obchod: směr, minuta vstupu, výstupu, vstup, výstup, výnos v ceně čistě, nejlepší bod v ceně, důvod."""
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig); cv = np.cumsum(v); vw = np.where(cv > 0, np.cumsum((h + l + c) / 3 * v) / np.maximum(cv, 1e-9), c)
    p = 0; kn = 0.; w = 0.; ob = []; vs = vi = 0; rozh = {T - 570: T for T in S.DEC}; cil = {"bez": INF, "cena": cil_ / 100, "ucet": cil_ / 100 / L if L else INF}[druh]; nej = 0.

    def zavri(m, px, duvod):
        nonlocal p, kn
        g = (px / vs - 1) * p - nakl; kn += g; ob.append((p, vi, m, vs, px, g, nej, duvod)); p = 0
    for m in range(390):
        if m in rozh:  # rozhodnutí z ceny minuty m-1, plnění na otevření minuty m
            T = rozh[m]; x = c[m - 1]; a = 1 if x > max(ub[m - 1], vw[m - 1]) else (-1 if x < min(lb[m - 1], vw[m - 1]) else 0)
            if T in zak: a = 0 if (flat is not None and T >= flat) or a != p else a
            if a != p:
                if p:
                    bad = ((l[m] if p > 0 else h[m]) / vs - 1) * p; w = min(w, kn + bad - nakl / 2)
                    zavri(m, o[m], "signál")
                if a: p, vs, vi, nej = a, o[m], m, 0.
        if p:
            bad = ((l[m] if p > 0 else h[m]) / vs - 1) * p; w = min(w, kn + bad - nakl / 2)
            if stop and (kn + bad - nakl / 2) * L <= -STOP:
                g = (-STOP - SKL) / L - kn; kn += g; ob.append((p, vi, m, vs, vs * (1 + p * (g + nakl)), g, nej, "stop")); return -STOP - SKL, -STOP - SKL, ob, True
            dob = ((h[m] if p > 0 else l[m]) / vs - 1) * p; nej = max(nej, dob)
            if dob * vs >= cil * vs + S.TICK: zavri(m, vs * (1 + p * cil), "cíl"); break
    if p: zavri(389, c[389], "konec")
    return kn * L, min(w, kn) * L, ob, False


def beh(D, druh, cil, x=1., stop=True, L1=False, bp=True):
    dny, O, H, Lo, C, V, CR, KON = D; rel = np.abs(C / O[:, :1] - 1); dr = np.r_[np.nan, C[1:, -1] / C[:-1, -1] - 1]; R = []; Q = []
    for i in range(15, len(dny)):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1] or (dny[i] - dny[i - 14]).days > 40: continue
        s = np.nanstd(dr[i - 14:i], ddof=1); L = 1. if L1 else min(4., .02 / s) * NAS; zak, fl = ZAK[i]
        n = (.78e-4 if bp and dny[i].year < 2019 else 1.95 / CR[i][0]) * x; r, w, ob, st = den(O[i], H[i], Lo[i], C[i], V[i], rel[i - 14:i].mean(0), C[i - 1, -1], zak, fl, n, L, druh, cil, stop)
        R.append((dny[i], r, w, len(ob), st, L)); Q += [(dny[i], *t, L) for t in ob]
    return pd.DataFrame(R, columns=["den", "r", "w", "n", "stop", "L"]).set_index("den"), pd.DataFrame(Q, columns="den smer i j vstup vystup g nej duvod L".split())


def boot(a, b, n=4000):
    g = np.random.default_rng(14); T = len(a); d = []
    for _ in range(n): ix = (g.integers(0, T - 20, T // 20 + 1)[:, None] + np.arange(20)).ravel()[:T]; d.append(sh(a[ix]) - sh(b[ix]))
    return float((np.array(d) <= 0).mean())


def ftmo(d):
    r, w = d.r.values / .0075, np.minimum(d.w, d.r).values / .0075; return round(float((rc.mc(r, w, .0075, .0075, 1, 0, .015, SKL, 756, 1, 20000, 11)[:, 0] > 0).mean()) * 100, 1)


def main():
    global ZAK
    sd.zamek(PREREG); D = S.matice(S.nacti()); ds = [x.date() for x in D[0]]; ZAK = [fs.zakaz_dne(d) for d in ds]
    # kontrola kódu proti stroji paperu: bez cíle, bez stopu, pevný náklad 1,95 b
    S.TICKY = .975 / S.TICK; a, _ = beh(D, "bez", 0, stop=False, L1=True, bp=False); o = []
    for i, d in enumerate(D[0]):
        if d in a.index: rel = np.abs(D[4][i - 14:i] / D[1][i - 14:i, :1] - 1).mean(0); o.append(fs.den_obchody_den(ds[i], D[1][i], D[2][i], D[3][i], D[4][i], D[5][i], np.full(390, D[6][i][0]), rel, D[4][i - 1, -1], 0, 0.)[1])
    print("kontrola: dnů", len(a), "největší rozdíl", np.abs(a.r.values - np.array(o)).max()); assert np.abs(a.r.values - np.array(o)).max() < 1e-9
    V = {j: beh(D, *v) for j, v in zip(JM, VERZE)}; V2 = {j: beh(D, *v, x=2.)[0] for j, v in zip(JM, VERZE)}; I = slice(None, "2018"); T = slice("2019", "2026-11-30")
    sd.navrh("S14x", 16, "cíl zisku na S14f, 16 verzí"); res = {}
    def popis(d, t):
        y = d.r; e = y.cumsum(); z, q = t.g[t.g > 0] * t.L[t.g > 0], t.g[t.g <= 0] * t.L[t.g <= 0]
        return dict(sharpe=round(sh(y), 2), rocne=round(float(y.mean() * 25200), 1), propad=round(float((e - np.maximum(e.cummax(), 0)).min() * 100), 1), obchodu=len(t), uspesnost=round(len(z) / len(t) * 100, 1), zisk=round(float(z.mean() * 100), 2), ztrata=round(float(q.mean() * 100), 2), cil_pct=round(float((t.duvod == "cíl").mean() * 100), 1), cil_n=int((t.duvod == "cíl").sum()))
    for j in JM:
        d, t = V[j]; res[j] = {n: popis(d[s], t[t.den.isin(d[s].index)]) | {"sharpe_2x": round(sh(V2[j].r[s]), 2)} for n, s in (("2010–2018", I), ("2019–2026", T))}; print(j, res[j], flush=True)
    sous = {}
    for rada in (JM[1:10], JM[10:]):
        for k, j in enumerate(rada): sous[j] = [rada[q] for q in (k - 1, k + 1) if 0 <= q < len(rada)]
    skore = {j: np.mean([sh(V[q][0].r[I]) for q in [j] + sous[j]]) for j in sous}; vyb = max(skore, key=skore.get); zakl = sh(V["bez"][0].r[I]); print("výběr", vyb, round(skore[vyb], 3), "základ", round(zakl, 3))
    vysl = dict(vybrano=vyb, skore=round(skore[vyb], 3), zaklad=round(zakl, 3), vyber_ok=bool(skore[vyb] > zakl)); sd.otevri("nq_1m", "OOS", PREREG, "S14x"); sd.otevri("nq_1m", "HOLDOUT", PREREG, "S14x")
    a, b = V[vyb][0].r[T].values, V["bez"][0].r[T].values; z = sd.zapis("S14x", "nq_1m", "OOS", PREREG, V[vyb][0].r["2019":"2025-11-30"].values); f = [ftmo(V[q][0][T]) for q in (vyb, "bez")]; p = boot(a, b)
    vysl |= dict(rozdil=round(sh(a) - sh(b), 2), p=round(p, 3), ftmo=f, strazce=z, body=[bool(sh(a) - sh(b) >= .1 and p < .1), bool(sh(V2[vyb].r[T]) > sh(V2["bez"].r[T])), all(sh(V[q][0].r[T]) > sh(b) for q in sous[vyb]), bool(f[0] - f[1] >= 3), bool(z["dsr"] >= .95)])
    print(vysl); res_f = {j: ftmo(V[j][0][T]) for j in JM}; print("FTMO do 3 let", res_f)
    t = V["bez"][1]; t = t[t.den >= "2019"]; dosah = {str(x): [int((t.nej >= x / 100).sum()), int((t.nej * t.L >= x / 100).sum())] for x in sorted(set(CENA + UCET))}; kon = {str(x): [round(float((t.g[t.nej >= x / 100] + 1.95 / t.vstup[t.nej >= x / 100]).mean() * 100), 2)] for x in CENA if (t.nej >= x / 100).any()}; print("dosah", dosah, "průměrný konec obchodů, které cíl potkaly", kon)
    (K / "vysledky/s14x.json").write_text(json.dumps(dict(verze=res, vysledek=vysl, ftmo=res_f, obchodu=len(t), dosah=dosah, konec=kon), ensure_ascii=False, indent=1))
    pd.to_pickle({j: V[j] for j in JM}, "/tmp/s14x.pkl")


if __name__ == "__main__": main()
