"""N21: průlom prvních 30 minut na NQ z reelu @thatonequant (Duy 23. 12. 2026 16:02). Prereg docs/test-n21-prereg.md.
Autor zkusil 100 000 verzí na 2023–24 a ukázal vítěze i to, že na 2025–26 selhal. Pravidla jsou z obrazu přesně.
  python3 scripts/test_n21.py kontrola -> jen 2023–24: sedí náš výpočet s čísly z videa? (nic jiného nevypíše)
  python3 scripts/test_n21.py test     -> jeden běh vítěze na 2010–22 a 2025–11/2026, jen se zamčenou předregistrací"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit, prange
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_s42 as Z  # noqa: E402
P = "docs/test-n21-prereg.md"; TICK = .25; USD = 20; JEHO = 14.5 / USD; FTMO = .78e-4  # FTMO 1,95 bodu při ceně 25 000 = 0,78 bp z ceny za obchod tam a zpět
ROZ = np.arange(5, 101, 5); CIL = np.arange(1, 21) * .5; STOP = np.arange(1, 11) * .2; KON = np.array([120, 180, 240, 300, 390]); FIL = ("both", "long", "short", "with", "against")
VITEZ = (30, 2.5, 2.0, 300, "both")
# čísla z videa: (rozsah, cíl, stop, konec, strana) -> zisk USD, pořadí, obchodů, úspěšnost
VIDEO = {(30, 2.5, 2.0, 300, "both"): (154186, 1, 493, 55.0), (25, 2.5, 2.0, 300, "both"): (130107, 189, 494, 54.0), (25, 2.5, 1.8, 180, "both"): (108458, 921, 491, 53.2),
         (30, 2.0, 1.0, 390, "both"): (101887, 1342, 495, 47.9), (35, 1.0, 1.0, 120, "both"): (51780, 16415, 461, 54.7), (70, 4.0, 1.2, 390, "long"): (31440, None, None, None)}


@njit(parallel=True)
def mrizka(o, h, l, c, roz, cil, stop, kon):
    """Jeden obchod denně: první průraz rozpětí o 1 tick stop příkazem. V jedné minutě má přednost stop. Vrací body [den, rozsah, cíl, stop, konec], směr, směr rozpětí a vstup."""
    n = len(o); R = np.full((n, len(roz), len(cil), len(stop), len(kon)), np.nan, np.float32); S = np.zeros((n, len(roz)), np.int8); Q = np.zeros_like(S); E = np.zeros((n, len(roz)))
    for i in prange(n):
        for a in range(len(roz)):
            r = roz[a]; H = h[i, :r].max(); L = l[i, :r].min(); w = H - L; Q[i, a] = 1 if c[i, r - 1] > o[i, 0] else -1; q = r
            while q < 389 and h[i, q] < H + .25 and l[i, q] > L - .25: q += 1
            if q >= 389 or w <= 0: continue
            up = h[i, q] >= H + .25; dn = l[i, q] <= L - .25; d = 1 if up and not dn else (-1 if dn and not up else (1 if H - o[i, q] < o[i, q] - L else -1))
            e = max(H + .25, o[i, q]) if d > 0 else min(L - .25, o[i, q]); S[i, a] = d; E[i, a] = e; m = 390 - q; mf = np.empty(m); ma = np.empty(m); x = y = -1e9
            for k in range(m):
                x = max(x, h[i, q + k] - e if d > 0 else e - l[i, q + k]); y = max(y, e - l[i, q + k] if d > 0 else h[i, q + k] - e); mf[k] = x; ma[k] = y
            for s in range(len(stop)):
                z = stop[s] * w; ks = np.searchsorted(ma, z); ps = -z
                if 0 < ks < m: ps = min(-z, d * (o[i, q + ks] - e))
                for t in range(len(cil)):
                    kc = np.searchsorted(mf, cil[t] * z)
                    for u in range(len(kon)):
                        T = kon[u] - q
                        if T <= 0: continue
                        if ks < T and ks <= kc: v = ps
                        elif kc < T: v = cil[t] * z
                        else: v = d * ((o[i, kon[u]] if kon[u] < 390 else c[i, 389]) - e)
                        R[i, a, t, s, u] = v
    return R, S, Q, E


def data(od, do):
    """Jen 9:30–16:00 NY, celé dny (i dny přechodu na nový kontrakt, uvnitř dne je kontrakt jeden)."""
    x = Z.nacti("nq_1m", od, do); t = x.index.tz_localize(None); m = np.asarray(t.hour * 60 + t.minute) - 570; r = (m >= 0) & (m < 390); x = x[r]; m = m[r]; d = t[r].normalize(); D = pd.DatetimeIndex(np.unique(d)); i = np.searchsorted(D.values, d.values)
    M = np.full((4, len(D), 390), np.nan)
    for k, s in enumerate("ohlc"): M[k, i, m] = x[s].values
    kon = x.groupby(i).kon.nunique().values == 1; ok = (np.isfinite(M[0]).sum(1) >= 380) & np.isfinite(M[0, :, 0]) & kon & (D >= pd.Timestamp(od)); M, D = M[:, ok], D[ok]; c = pd.DataFrame(M[3].T).ffill().values.T
    return D, *(np.ascontiguousarray(np.where(np.isfinite(M[k]), M[k], c)) for k in range(4))


def poradi(R, S, Q, naklad):
    """Součet zisku v USD všech 100 000 verzí: [rozsah, cíl, stop, konec, strana]."""
    X = R - np.float32(naklad); O = np.zeros(R.shape[1:] + (5,))
    for k, m in enumerate((S != 0, S > 0, S < 0, S == Q, (S != 0) & (S != Q))): O[..., k] = np.nansum(np.where(m[:, :, None, None, None], X, np.nan), 0) * USD
    return O


def ix(v): return int(np.where(ROZ == v[0])[0][0]), int(np.argmin(abs(CIL - v[1]))), int(np.argmin(abs(STOP - v[2]))), int(np.where(KON == v[3])[0][0]), FIL.index(v[4])


def kontrola():
    D, *b = data("2023-01-01", "2024-12-31"); R, S, Q, E = mrizka(*b, ROZ, CIL, STOP, KON); O = poradi(R, S, Q, JEHO); print("dnů", len(D), "| video 497")
    for v, (zisk, por, n, win) in VIDEO.items():
        a, t, s, u, f = ix(v); x = R[:, a, t, s, u]; m = np.isfinite(x) & ((S[:, a] != 0) if f == 0 else (S[:, a] > 0)); x = x[m] - JEHO
        print(v, "náš zisk", round(O[a, t, s, u, f]), "video", zisk, "| pořadí", int((O > O[a, t, s, u, f]).sum()) + 1, por, "| obchodů", len(x), n, "| úspěšnost", round((x > 0).mean() * 100, 1), win)
    k = np.unravel_index(O.argmax(), O.shape); print("náš vítěz", ROZ[k[0]], CIL[k[1]], STOP[k[2]], KON[k[3]], FIL[k[4]], round(O.max())); i = list(D).index(pd.Timestamp("2023-11-10")); print("10. 11. 2023: vstup", E[i, ix(VITEZ)[0]], "video 15391.00 | obchod 30/2/1/16:00", R[(i,) + ix((30, 2., 1., 390, "both"))[:4]], "video 170.5")


def nahoda(R, S, Q, D):
    """Jeho dva testy na 2023–24: pravděpodobnost přeučení (16 bloků, 12 870 dělení) a Whiteův test (1 000× losované dny bez výhody). Podle zisku v USD."""
    from itertools import combinations
    j = np.asarray((D >= "2023") & (D < "2025")); Y = R[j] - np.float32(JEHO); m = S[j]; q = Q[j]; Y = np.concatenate([np.where(z[:, :, None, None, None], Y, 0).reshape(len(Y), -1) for z in (m != 0, m > 0, m < 0, m == q, (m != 0) & (m != q))], 1); Y = np.nan_to_num(Y).astype(np.float32) * USD
    B = np.stack([y.sum(0) for y in np.array_split(Y, 16)]); C = list(combinations(range(16), 8)); A = np.zeros((len(C), 16), np.float32); A[np.arange(len(C))[:, None], np.array(C)] = 1; horsi = 0; tot = B.sum(0)
    for k in range(0, len(C), 500): I = A[k:k + 500] @ B; b = I.argmax(1); O = tot - I; horsi += int(((O < O[np.arange(len(O)), b][:, None]).mean(1) < .5).sum())
    rng = np.random.default_rng(21); W = rng.multinomial(len(Y), np.full(len(Y), 1 / len(Y)), 1000).astype(np.float32); V = (W @ (Y - Y.mean(0))).max(1); return dict(pbo_pct=round(horsi / len(C) * 100, 1), stesti_median_usd=round(float(np.median(V))), vitez_lepsi_nez_pct=round(float((V < tot.max()).mean()) * 100, 1))


def test():
    SD.zamek(P); [SD.otevri("nq_1m", z, P, "N21") for z in ("OOS", "HOLDOUT")]; D, *b = data("2010-06-07", "2026-11-30"); R, S, Q, E = mrizka(*b, ROZ, CIL, STOP, KON); a, t, s_, u, _ = v = ix(VITEZ); sh = Z.sh
    w = pd.DataFrame({r: b[1][:, :r].max(1) - b[2][:, :r].min(1) for r in (25, 30, 35)}, D); OB = dict(zip(("2010-22", "2023-24 (vybíráno)", "2025-26"), (slice("2010", "2022"), slice("2023", "2024"), slice("2025", "2026"))))
    def radaR(a, t, s, u, k=1.):  # výsledek dne v R, náklady k × FTMO
        x = R[:, a, t, s, u] - k * FTMO * E[:, a]; return pd.Series(np.nan_to_num(np.where(S[:, a] != 0, x, 0) / (STOP[s] * w[int(ROZ[a])].values)), D)
    d, d2 = radaR(*v[:4]), radaR(*v[:4], 2.); o = dict(obdobi={})
    for k, j in OB.items():
        m = np.asarray((D >= j.start) & (D < str(int(j.stop) + 1))); O = poradi(R[m], S[m], Q[m], JEHO); x = R[m, a, t, s_, u] - JEHO; x = x[np.isfinite(x)]; z = O[a, t, s_, u, 0]
        o["obdobi"][k] = dict(zisk_usd=round(float(z)), poradi=int((O > z).sum()) + 1, ziskovych_verzi_pct=round(float((O > 0).mean()) * 100, 1), median_verze_usd=round(float(np.median(O))), nejlepsi_usd=round(float(O.max())), obchodu=len(x), uspesnost=round(float((x > 0).mean()) * 100, 1), pf=round(float(x[x > 0].sum() / -x[x < 0].sum()), 2), sharpe_ftmo=sh(d[j]), sharpe_2x=sh(d2[j]), sharpe_hrube=sh(radaR(*v[:4], 0.)[j]))
    ok = [radaR(p, q, r, y) for p in range(a - 1, a + 2) for q in range(t - 1, t + 2) for r in (s_ - 1, s_) for y in (2, 3, 4)]; o["okoli"] = {k: [round(float(f([sh(z[j]) for z in ok])), 2) for f in (np.median, min, max)] for k, j in OB.items()}
    q = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); S14 = pd.concat([q.abp[:"2019"], q.a["2020":]]).reindex(D).fillna(0); mimo = np.asarray((D < "2023") | (D >= "2025")); nor = lambda x: x / x[mimo].std(); m = (nor(S14) + nor(d)) / 2
    A, B = S14.values[mimo], m.values[mimo]; rng = np.random.default_rng(21); f = lambda x: x.mean() / x.std() * 252 ** .5; n = len(A); I = [((rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n]) % n for _ in range(3000)]; pp = np.array([f(B[i]) - f(A[i]) for i in I])
    o["s14f"] = dict(korelace=round(float(S14[mimo].corr(d[mimo])), 2), p=round(float((pp <= 0).mean()), 3), sharpe_s14f={k: sh(S14[j]) for k, j in OB.items()}, prinos={k: round(sh(m[j]) - sh(S14[j]), 2) for k, j in OB.items()})
    g = SD.zapis("N21", "nq_1m", "OOS", P, pd.concat([d["2019":"2022"], d["2025":"2025-11-30"]])); o["strazce"] = {k: g[k] for k in ("n", "sharpe", "latka_nahody", "dsr", "verdikt")}; o["roky_R"] = {int(k): round(float(x), 1) for k, x in d.groupby(D.year).sum().items()}
    e, y = o["obdobi"], ("2010-22", "2025-26"); o["B"] = [bool(z) for z in (e[y[0]]["sharpe_ftmo"] >= .5, e[y[1]]["sharpe_ftmo"] >= .5 and e[y[1]]["sharpe_2x"] >= .3, min(o["s14f"]["prinos"][k] for k in y) >= .1 and o["s14f"]["p"] < .1, o["okoli"][y[0]][0] >= .5 and o["okoli"][y[1]][0] >= .3, g["dsr"] >= .95)]
    o["nahoda_2023_24"] = nahoda(R, S, Q, D); (K / "vysledky/n21.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


if __name__ == "__main__": test() if sys.argv[1:] == ["test"] else kontrola()
