"""S14f a S32 podle pravidel futures prop firem vs. FTMO 2-Step 100k. Plán docs/futures-prop-plan.md, pravidla se zdroji docs/futures-prop-pravidla.md (22. 12. 2026).
Vše v USD. Denní výsledek se počítá z pozic po minutách, na celé kontrakty MNQ při dnešní ceně NQ. Spuštění: python3 scripts/sim_futures_prop.py"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, s32_motor as E, test_s30 as T, test_s32 as Q  # noqa: E402

CENA = T.NQ_CENA; MNQ = 2 * CENA                 # USD na 1 MNQ
EUR = 1.17                                       # USD za EUR, ODHAD (jen poplatek FTMO 540 EUR)
SK_MED, SK_SIG = 0.065, 0.90                     # skluz přes denní stop jako v politika_s30.py
TRH = 0.5                                        # půl spreadu 0,25 + skluz 0,25 bodu/stranu, ODHAD
CFD = 0.975


def fut(cil, dd, konz, dni, cena, reset, mesicne, vyp_dni, vyp_min, podil, strop, popl, denni=0., zamek=0., max_vyplat=999, uctu=1, po_vyplate_dno=False):
    return dict(typ=0, cil=cil, dd=dd, konz=konz, dni=dni, cena=cena, reset=reset, mesicne=mesicne, vyp_dni=vyp_dni, vyp_min=vyp_min, podil=podil, strop=strop, popl=popl,
                denni=denni, zamek=zamek, max_vyplat=max_vyplat, uctu=uctu, dno=po_vyplate_dno, split=0.9)


U = {}
for i, s in enumerate(("50K", "100K", "150K")):
    c = (3000, 6000, 9000)[i]; d = (2000, 3000, 4500)[i]
    U["Topstep " + s] = fut(c, d, .55, 2, (85, 129, 199)[i], (85, 129, 199)[i], True, 5, 150, .5, (4000, 6000, 10000)[i], .305, uctu=5, po_vyplate_dno=True)
    U["LucidFlex " + s] = fut(c, d, .40, 3, (150, 295, 345)[i], (150, 295, 345)[i], False, 5, (150, 200, 250)[i], .5, (2000, 2500, 3000)[i], .25, zamek=100., max_vyplat=5, uctu=5, po_vyplate_dno=True)
    U["FTMO Futures Growth " + s] = fut(c, d, .40, 1, (119, 169, 229)[i], (109, 159, 219)[i], True, 4, (150, 300, 450)[i], .5, (2500, 3000, 4000)[i], .305, uctu=3)
    U["FTMO Futures Pro " + s] = fut(c, (3000, 4500, 6000)[i], .50, 1, (139, 199, 269)[i], (129, 189, 259)[i], True, 5, (200, 300, 500)[i], 1., (5000, 6000, 8000)[i], .305, denni=(1000, 1500, 2000)[i], uctu=3)
U["FTMO 2-Step 100k"] = dict(typ=1, cil=10000., dd=10000., konz=1e9, dni=4, cena=540 * EUR, reset=540 * EUR, mesicne=False, vyp_dni=10, vyp_min=0., podil=1., strop=1e9, popl=0., denni=3000., zamek=0., max_vyplat=999, uctu=4, dno=False, split=.8)


@njit(cache=True)
def sim(A, W, Z, V, typ, cil1, cil2, dd, konz, min_dni, cena, reset, mesicne, vd, vmin, podil, strop, split, denni, zamek, max_vyp, dno_po, stop, od_zust, nech, cesty, dny, blok, seed, pauza, konec):
    """A, W, Z [úroveň, den]: zisk, nejhorší průběh, obchod. V: cílová denní vol úrovně (jen pro skluz). Úrovně: 0/1 zkouška plná/půl, 2/3 druhá fáze, 4/5 funded."""
    np.random.seed(seed); nd = A.shape[1]; vyp = np.zeros((cesty, 2)); fee = np.zeros((cesty, 2)); t1 = np.full(cesty, 10 ** 6); tf = np.full(cesty, 10 ** 6); prv = np.zeros(cesty, np.int64); pok = np.zeros(cesty); poc = np.zeros(cesty); H = dny // 2
    for p in range(cesty):
        den = 0; i = 0; zb = 0; n = 0; predpl = 0
        while den < dny:
            if n > 0 and dny - den < konec: break
            n += 1; f = cena if n == 1 or not mesicne else reset; fee[p, 1] += f
            if den < H: fee[p, 0] += f
            if n == 1 or not mesicne: predpl = den + 21
            faze = 1; B = 0.0; dno = -dd; best = 0.0; od = 0; vb = 0.0; nv = 0; zpet = 0.0; ztr = False
            while den < dny:
                if zb == 0: i = np.random.randint(0, nd); zb = blok
                if mesicne and faze == 1 and den >= predpl:
                    fee[p, 1] += cena; predpl += 21
                    if den < H: fee[p, 0] += cena
                if faze == 1: c = cil1; u = 1 if c - B <= .2 * cil1 else 0
                elif faze == 2: c = cil2; u = 3 if c - B <= .2 * cil1 else 2
                else: c = 1e18; u = 5 if B - dno < .5 * dd else 4
                a = A[u, i]; m = W[u, i]; s = min(stop, max(B - dno - .05 * dd, .01 * dd))
                if faze < 3 and B >= c and typ == 1: a *= .1; m *= .1
                if m <= -s and Z[u, i] > 0:
                    m = -s - V[u] * SK_MED * np.exp(SK_SIG * np.random.randn()); a = m
                den += 1; od += Z[u, i]; i = (i + 1) % nd; zb -= 1
                if B + m <= dno or (denni > 0 and m <= -denni):
                    ztr = True; break
                B += a; best = max(best, a)
                if typ == 0 and dno < zamek:
                    x = B - dd; dno = max(dno, zamek if x >= zamek else x)
                if faze < 3:
                    if B >= c and od >= min_dni and best <= konz * B + 1e-9:
                        if typ == 1 and faze == 1: faze = 2; den += pauza
                        else:
                            faze = 3; den += pauza if typ == 1 else 1
                            if n == 1: prv[p] = 1
                            if tf[p] > den: tf[p] = den
                        B = 0.0; dno = -dd; od = 0; best = 0.0; vb = 0.0; nv = 0; k = 0
                    continue
                if typ == 0:
                    if a >= vmin: nv += 1
                    novy = B - vb
                    if nv >= vd and novy > 0 and B >= od_zust * dd:
                        w = min(min(podil * B, strop), B - nech * dd)
                        if podil == 1.0: w = min(w, 2 * novy)
                        if w >= 500:
                            B -= w; vb = B; nv = 0; k += 1; poc[p] += 1; vyp[p, 1] += split * w
                            if den <= H: vyp[p, 0] += split * w
                            if t1[p] > den: t1[p] = den
                            if dno_po: dno = zamek
                            if k >= max_vyp: break
                else:
                    if od >= vd and B >= .02 * 100000:
                        x = split * B + (reset if k == 0 else 0.0); vyp[p, 1] += x; k += 1; poc[p] += 1
                        if den <= H: vyp[p, 0] += x
                        if t1[p] > den: t1[p] = den
                        B = 0.0; od = 0; den += 2
            den += pauza if typ == 1 else 1
        pok[p] = n
    return vyp, fee, t1, tf, prv, pok, poc


class Data:
    """Pozice strategie po minutách a převod na USD při dané velikosti."""
    def __init__(s, D, r, P, sharpe_cfd):
        g = D["dny"].get_indexer(r.index); m = (r.index >= Q.OD) & (r.index <= Q.KONEC); s.X = [D[k][g][m] for k in ("O", "H", "L", "C", "CR")]; s.L = P[m] * r.lev.values[m][:, None]; s.L[~np.isfinite(s.L)] = 0
        s.expo = np.abs(s.L).sum(1); cist = s.usd(1e6, CFD, 0, False)[0] / 1e6; s.sd = cist.std(); z = (s.expo > 0).mean(); pos = lambda S: (cist.mean() - S * s.sd / np.sqrt(252)) / z
        s.sh0 = cist.mean() / s.sd * np.sqrt(252); s.pos = {"srazka": pos(sharpe_cfd), "namereno": 0.0}

    def usd(s, E_, c, posun, cele=True):
        N = s.L * E_ / MNQ
        if cele: N = np.where(s.L != 0, np.sign(N) * np.maximum(1, np.rint(np.abs(N))), 0.0)
        R = M.ucet(N, *s.X, 0.0, c / CENA); a = R[:, 0] - R[:, 1] * c / CENA; e = np.abs(N).sum(1) / np.maximum(s.expo, 1e-12)
        return (a - posun * e) * MNQ, np.minimum(R[:, 3], a) * MNQ - posun * e * MNQ, (s.expo > 0).astype(np.int64), np.abs(N).max(1)


def ucet(d, u, pripad="srazka", trh=TRH, kz=1., kf=1., od_zust=1., stop=.20, cesty=20000, dny=504, seed=1):
    """kz, kf: násobek velikosti ve zkoušce a na funded účtu. pripad 'nula' = čistý Sharpe 0 při nákladech tohoto účtu."""
    c = CFD * (1 if trh == TRH else (.6 if trh < TRH else 1.5)) if u["typ"] else u["popl"] + trh; dd = u["dd"]
    v = np.array([.125 * kz, .0625 * kz, .10 * kz, .05 * kz, .075 * kf, .0375 * kf]) * dd; cele = u["typ"] == 0; A, W, Z, kon = [], [], [], []
    for x in v:
        pos = d.pos.get(pripad, 0.0); a, w, z, k = d.usd(x / d.sd, c, pos, cele)
        if pripad == "nula": q = a.mean() / z.mean(); a, w = a - q * z, np.minimum(w - q * z, a - q * z)
        A.append(a); W.append(np.minimum(w, np.minimum(a, 0))); Z.append(z); kon.append(k)
    A, W, Z = map(np.array, (A, W, Z)); nech = 0. if u["podil"] < 1 or u["typ"] else od_zust / 2
    vy, fe, t1, tf, prv, pok, poc = sim(A, W, Z, v, u["typ"], float(u["cil"]), 6000., float(dd), u["konz"], u["dni"], float(u["cena"]), float(u["reset"]), u["mesicne"], u["vyp_dni"], float(u["vyp_min"]), u["podil"], float(u["strop"]), u["split"],
                                        float(u["denni"]), u["zamek"], u["max_vyplat"], u["dno"], stop * dd, od_zust, nech, cesty, dny, 20, seed, 3, 63)
    H = dny // 2; c12, c24 = vy[:, 0] - fe[:, 0], vy[:, 1] - fe[:, 1]; o = dict(projde_1=prv.mean() * 100, funded_12m=(tf <= H).mean() * 100, vyplata_12m=(t1 <= H).mean() * 100, vyplata_24m=(t1 <= dny).mean() * 100, med_vyplata=float(np.median(t1[t1 <= dny])) if (t1 <= dny).any() else np.nan,
        poplatky_12m=fe[:, 0].mean(), cisty_12m=c12.mean(), cisty_12m_med=float(np.median(c12)), minus_12m=(c12 < 0).mean() * 100, cisty_24m=c24.mean(), cisty_24m_med=float(np.median(c24)), minus_24m=(c24 < 0).mean() * 100, se_24=c24.std() / np.sqrt(cesty), vyplat=poc.mean(), pokusu=pok.mean(),
        mnq_zkouska=float(np.mean(kon[0][kon[0] > 0])), sharpe=A[0].mean() / A[0].std() * np.sqrt(252))
    return {k: round(float(x), 2) for k, x in o.items()}


def nacti():
    D, r, P = T.noha_nq(); a, b = Q.zakazy(D); return {"S14f": Data(D, r, P, .86), "S32": Data(D, *E.beh(D, Q.MODEL, True, a, b), .925)}


def _uloha(x):
    n, k, p, kw = x; return ucet(S[k], U[n], p, **kw)


def mnoho(ulohy):
    """Paralelně; S se do procesů předá forkem."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(4) as q: return q.map(_uloha, ulohy, chunksize=2)


def mrizka(n):
    return [(n, "S14f", "srazka", dict(kz=a, kf=b, od_zust=c, cesty=6000)) for a in (.5, 1., 1.5, 2., 3.) for b in (.5, 1., 1.5, 2., 3.) for c in ((.5, 1., 2.) if U[n]["typ"] == 0 else (1.,))]


if __name__ == "__main__":
    S = nacti(); cast = sys.argv[1] if len(sys.argv) > 1 else "hlavni"; print({k: (round(float(d.sh0), 3), round(float(d.sd) * 100, 3)) for k, d in S.items()}); pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_rows", 400)
    if cast == "hlavni": q = {f"{n}|{k}|{p}": (n, k, p, {}) for n in U for k in S for p in ("srazka", "namereno", "nula")}
    elif cast == "naklady": q = {f"{n}|S14f|srazka|{t}": (n, "S14f", "srazka", dict(trh=x)) for n in U for t, x in (("levne", TRH / 2), ("draze", TRH * 2))}
    else:                                            # mřížka velikostí: nejlepší podle čistého výsledku 24 m, pak totéž bez výhody na jiném semínku
        g = [x for n in U for x in mrizka(n) if ("50K" in n or n.startswith("FTMO 2") if cast == "mrizka1" else not ("50K" in n or n.startswith("FTMO 2")))]; v = pd.DataFrame([dict(ucet=x[0], **x[3], **y) for x, y in zip(g, mnoho(g))]); v.to_csv(K / f"vysledky/sim_futures_{cast}.csv", index=False)
        t = v.loc[v.groupby("ucet").cisty_24m.idxmax()]; q = {f"{r.ucet}|S14f|{p}|nej": (r.ucet, "S14f", p, dict(kz=r.kz, kf=r.kf, od_zust=r.od_zust, seed=2)) for r in t.itertuples() for p in ("srazka", "nula")}
        print(t[["ucet", "kz", "kf", "od_zust", "cisty_24m"]].to_string())
    o = dict(zip(q, mnoho(list(q.values())))); (K / f"vysledky/sim_futures_{cast}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False))
    print(pd.DataFrame(o).T[["projde_1", "funded_12m", "vyplata_12m", "vyplata_24m", "poplatky_12m", "cisty_12m", "cisty_12m_med", "minus_12m", "cisty_24m", "cisty_24m_med", "minus_24m", "vyplat", "mnq_zkouska", "sharpe"]].round(1).to_string())
