"""Co musí umět DOPLNĚK, aby S14f na FTMO 2-Step opravdu pomohl, a jak ho poctivě testovat. 22. 12. 2026.
Žádná skutečná druhá strategie: doplněk je UMĚLÝ (zadaný Sharpe, korelace, šikmost, počet dní). Ze S14f se bere jen tvar dnů
(vysledky/s32_dny.csv, sloupce s14f a s14f_w), průměr se přepisuje na zadaný Sharpe (1,0 / 0,8 / 0,5). N strategie se nemění.
Spuštění po částech: python3 scripts/doplnek_matematika.py kontrola | mrizka <SR> | minimum | zavislost | sila | kriterium | alternativy | samostatny
Výstup: vysledky/doplnek_matematika.json (každá část přepíše jen svůj klíč).

Účet: velikost, brzda, stop a skluz jako scripts/politika_s30.py (fáze 1 1,25 %, fáze 2 1,00 %, půlka na posledních 2 %, denní stop −2 %, funded 0,75 %).
Cesty: bloky 20 dní ze S14f, stejné náhodné cesty pro všechna nastavení (rozdíly mají menší chybu než samotná čísla)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit, prange, set_num_threads
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parent))
import politika_s30 as pol
set_num_threads(4)
K = Path(__file__).resolve().parent.parent; VYST = K / "vysledky/doplnek_matematika.json"
SEMINKO, CEST, VYBER, DNI, BLOK = 20261222, 20000, 6000, 1512, 20      # 6 let = prakticky „bez limitu“; výběr dělby na 6 000 cestách, hodnocení na zbylých 14 000
SRA = (1.0, 0.8, 0.5); R252 = np.sqrt(252)
TVARY = {"symetrický": (0, 0), "šikmost −2": (2, 1), "šikmost −4": (4, 1)}
# U záporné šikmosti přichází ztráta skokem (stop ji nezachytí). Kdyby ji stop −2 % zachytil, simulace by strategii zadarmo uřízla ztráty a zvedla Sharpe = nepoctivé, proto vynecháno.
LAT = np.linspace(-6, 6, 4801)


def uloz(klic, x):
    d = json.loads(VYST.read_text()) if VYST.exists() else {}
    d[klic] = x; VYST.write_text(json.dumps(d, ensure_ascii=False, indent=1, default=float))


def s14f(sharpe):
    d = pd.read_csv(K / "vysledky/s32_dny.csv", index_col=0)
    z, zw, ak = pol.priprav(d.s14f.values, d.s14f_w.values, None, sharpe)
    g = np.random.default_rng(SEMINKO); o = np.lexsort((g.random(len(z)), z)); r = np.empty(len(z)); r[o] = np.arange(len(z))
    return z, zw, ak, stats.norm.ppf((r + .5) / len(z))            # u = pořadí dne jako normální skóre (pro závislost doplňku)


def banka(cest=CEST, dni=DNI, seminko=SEMINKO, nd=3834, blok=BLOK):
    g = np.random.default_rng(seminko); nb = dni // blok + 1
    st = g.integers(0, nd, (cest, nb)); I = ((st[:, :, None] + np.arange(blok)) % nd).reshape(cest, -1)[:, :dni].astype(np.int32)
    f = lambda a: a.astype(np.float32)
    return I, f(g.random((cest, dni))), f(g.standard_normal((cest, dni))), f(1 - g.random((cest, dni))), f(g.standard_normal((cest, dni)))


def tvar(sik):
    """Kvantilová tabulka dne s obchodem (průměr 0, sd 1). Záporná šikmost = záporné gama: hodně malých výher, vzácně velká ztráta. Šikmost = 2/√k."""
    if sik == 0: return LAT.copy(), 1.0
    k = 4 / sik ** 2; q = -(stats.gamma.isf(stats.norm.cdf(LAT), k) - k) / np.sqrt(k)
    iqr = (np.interp(stats.norm.ppf(.75), LAT, q) - np.interp(stats.norm.ppf(.25), LAT, q)) / 1.349
    return q, iqr


def doplnek(sr, rho, sik, dnu, z, u, mu_tvar=None):
    """Parametry umělého doplňku s celkovou denní sd 1, ročním Sharpe sr a korelací rho se S14f (přes všechny dny)."""
    p = min(dnu / 252, 1.0); q, iqr = tvar(sik); m = sr / R252
    mu = np.full(len(z), m / p) if mu_tvar is None else mu_tvar * m / (p * mu_tvar.mean())
    s = np.sqrt((1 + m * m) / p - (mu ** 2).mean())
    x, w = np.polynomial.hermite_e.hermegauss(60); w = w / w.sum(); zc = (z - z.mean()) / z.std()
    kor = lambda c: p * float((zc * (mu + s * (np.interp(np.clip(c * u[:, None] + np.sqrt(1 - c * c) * x, -6, 6), LAT, q) @ w))).mean())
    c = 0.0
    if rho != 0:
        a, b = (-.999, 0.) if rho < 0 else (0., .999)
        if not kor(a) - 1e-9 <= rho <= kor(b) + 1e-9: raise ValueError(f"korelace {rho} nejde: {kor(a):.2f} až {kor(b):.2f}")
        for _ in range(40):
            c = (a + b) / 2
            if kor(c) < rho: a = c
            else: b = c
    return dict(p=p, q=q, mu=mu, s=float(s), sb=float(s * iqr), c=float(c), rho=kor(c))


def vahy(x, rho):
    n = np.sqrt((1 - x) ** 2 + x * x + 2 * x * (1 - x) * rho); return (1 - x) / n, x / n


@njit(inline="always", cache=True)
def _den(i, ua, e, ub, z, zw, u, mu, q, c, c2, p, s, sb):
    if ua >= p: return z[i], zw[i], 0.0, 0.0, 0
    t = (min(max(c * u[i] + c2 * e, -5.99), 5.99) + 6) * 400; j = int(t); v = q[j] + (t - j) * (q[j + 1] - q[j])
    return z[i], zw[i], mu[i] + s * v, sb * sb * np.log(ub), 1


@njit(inline="always", cache=True)
def _vysl(v, st, z, zw, y, lb, ay, bet, c, wA, wB, sl, skok):
    """Den účtu v %, stop platí na součet. lb = s²·ln(U) pro minimum Brownova mostu.
    skok 0: běží ve stejnou dobu – část doplňku závislá na S14f (bet) jde s její dráhou, zbytek má vlastní Brownův most. Při korelaci 0 je to totéž jako jiná hodina.
    skok 1: ztráta doplňku přijde najednou před S14f (mezera přes noc), stop ji nezachytí. skok 2: doplněk běží celý před S14f, stop funguje."""
    a = v * wA * z; b = v * wB * y; wa = v * wA * zw
    if ay == 0: m = wa
    elif skok == 1 and b < 0:
        if b <= -st: return b, b
        m = b + wa
    elif skok == 2: m = min(v * wB * (y - np.sqrt(y * y - 2 * lb)) / 2, b + wa)
    else:
        k = v * (wA + wB * bet); q = y - bet * z; q2 = v * wB * (q - np.sqrt(q * q - 2 * lb * (1 - c * c))) / 2
        m = min(q2, v * wB * q + (k * zw if k >= 0 else k * (max(z, 0.0) + min(z, 0.0) - zw)))
    if m <= -st: m = -st - v * 0.065 * np.exp(0.90 * sl); return m, m
    return a + b, m


@njit(parallel=True, cache=True)
def _ucet(I, UA, EP, UB, SL, z, zw, ak, u, mu, q, c, p, s, sb, bet, wA, wB, v1, v2, vf, stop, brzda, skok, od, do, start):
    n = do - od; tp = np.full(n, 10 ** 6); tv = np.full(n, 10 ** 6); ko = np.zeros(n, np.int64); H = I.shape[1]; c2 = np.sqrt(1 - c * c)
    for k in prange(n):
        r = od + k; f = 0; E = 0.0; ob = 0; d = start
        while d < H:
            v = v1 if f == 0 else (v2 if f == 1 else vf); cil = 10.0 if f == 0 else 6.0
            if f < 2:
                if E >= cil: v = 0.1
                elif cil - E <= brzda + 1e-9: v = v / 2
            elif E <= -5: v = v / 2
            st = min(stop, max(E + 9.5, 0.1))
            a, wa, b, lb, ay = _den(I[r, d], UA[r, d], EP[r, d], UB[r, d], z, zw, u, mu, q, c, c2, p, s, sb)
            x, m = _vysl(v, st, a, wa, b, lb, ay, bet, c, wA, wB, SL[r, d], skok)
            ob += 1 if (ak[I[r, d]] and wA > 0) or (ay and wB > 0) else 0
            d += 1
            if m <= -3.0: ko[k] = 1; break
            if E + m <= -10.0: ko[k] = 2; break
            E += x
            if f < 2 and E >= cil and ob >= 4:
                if f == 1: tp[k] = d - start
                f += 1; E = 0.0; ob = 0; d += 3
            elif f == 2 and E >= 2.0 and ob >= 1:
                if d - start - tp[k] - 3 >= 10: tv[k] = d - start; break
    return tp, tv, ko


@njit(parallel=True, cache=True)
def _mes(I, UA, EP, UB, SL, z, zw, u, mu, q, c, p, s, sb, bet, wA, wB, v, stop, skok, od, do, mesicu):
    n = do - od; out = np.zeros(n); c2 = np.sqrt(1 - c * c)
    for k in prange(n):
        r = od + k; h = 0
        for m in range(mesicu):
            t = 0.0
            for d in range(m * 21, m * 21 + 21):
                a, wa, b, lb, ay = _den(I[r, d], UA[r, d], EP[r, d], UB[r, d], z, zw, u, mu, q, c, c2, p, s, sb)
                x, _m = _vysl(v, stop, a, wa, b, lb, ay, bet, c, wA, wB, SL[r, d], skok); t += x
            h += t < 0
        out[k] = h / mesicu
    return out


def spust(B, A, D, x, od=VYBER, do=CEST, v=(1.25, 1.0, .75), stop=2.0, brzda=2.0, skok=0, mesice=True, start=0, syrove=False):
    z, zw, ak, u = A; wA, wB = vahy(x, D["rho"]); dd = (D["mu"], D["q"], D["c"], D["p"], D["s"], D["sb"], D["rho"] / D["p"])
    tp, tv, ko = _ucet(*B, z, zw, ak, u, *dd, wA, wB, *v, stop, brzda, skok, od, do, start)
    if syrove: return tp, tv, ko
    o = dict(projde=np.mean(tp < 10 ** 6) * 100, do12=np.mean(tp <= 252) * 100, do24=np.mean(tp <= 504) * 100, median_mes=float(np.median(tp[tp < 10 ** 6])) / 21 if (tp < 10 ** 6).any() else None,
             vyplata=np.mean(tv < 10 ** 6) * 100, vyplata18=np.mean(tv <= 378) * 100, denni_poruseni=np.mean(ko == 1) * 100, nedobehlo=np.mean((tv == 10 ** 6) & (ko == 0)) * 100)
    if mesice: o["ztr_mes"] = _mes(*B, z, zw, u, *dd, wA, wB, 1.0, stop, skok, od, do, 12).mean() * 100
    return {a: None if b is None else round(float(b), 1) for a, b in o.items()}


NIC = lambda z, u: doplnek(0, 0, 0, 252, z, u)
zakl = lambda B, A, **k: spust(B, A, NIC(A[0], A[3]), 0.0, **k)


def kontrola():
    B = banka(); out = {}
    for sr in (0.0, .5, .8, .86, 1.0):
        A = s14f(sr); o = zakl(B, A, od=0); m = pol.mc(A[0], A[1], A[2], pol.velikost, cesty=20000, dny=252, hotova=True, seed=3)
        out[f"S14f {sr}"] = dict(nase_do12=o["do12"], politika_s30_jeden_pokus=round(m["jeden"], 1), politika_opak12=round(m["opak"], 1), nase=o)
    # učebnice: normální dny bez výhody, bez stopu, bez denního limitu nejde (limit je v kódu) -> malá velikost: P(+10 dřív než −10)·P(+6 dřív než −10) = 0,5·0,625
    A = s14f(0.0); D = doplnek(0, 0, 0, 252, A[0], A[3]); H = banka(16000, 3000)
    tp, tv, ko = spust(H, A, D, 1.0, od=0, do=16000, v=(.7, .7, .7), stop=99., brzda=-1., syrove=True)
    # čistá teorie je 31,25 %; náš účet má podlahový stop na −9,5 a cíl jen na konci dne (posun hranice o 0,583 sd) -> očekávej 28,5 %
    h = .583 * .7; out["bez výhody, normální dny"] = dict(simulace=round(np.mean(tp < 10 ** 6) * 100, 1), vzorec=round(9.5 / (19.5 + h) * 9.5 / (15.5 + h) * 100, 1), cista_teorie=31.25)
    # dosažené momenty a korelace umělého doplňku
    I, UA, EP, UB, SL = B
    for t, (sik, _) in TVARY.items():
        for n in (50, 120, 250):
            for rho in (-.3, 0, .2):
                try: D = doplnek(.5, rho, sik, n, A[0], A[3])
                except ValueError as e: out[f"{t} {n} {rho}"] = str(e); continue
                i = I[:4000].ravel(); y = np.where(UA[:4000].ravel() < D["p"], D["mu"][i] + D["s"] * np.interp(np.clip(D["c"] * A[3][i] + np.sqrt(1 - D["c"] ** 2) * EP[:4000].ravel(), -6, 6), LAT, D["q"]), 0.0)
                akt = y[UA[:4000].ravel() < D["p"]]
                out[f"{t} {n} {rho}"] = dict(sharpe=round(y.mean() / y.std() * R252, 2), sd=round(y.std(), 3), sikmost_dne_s_obchodem=round(stats.skew(akt), 1), korelace=round(np.corrcoef(y, A[0][i])[0, 1], 3), sd_dne_s_obchodem=round(akt.std(), 2))
    uloz("kontrola", out); print(json.dumps(out, ensure_ascii=False, indent=0, default=float))


def mrizka(sra):
    B = banka(); A = s14f(sra); X = (.1, .2, .3, .4, .5, .6, .7, .8); out = dict(S14f_sama=zakl(B, A), bunky=[])
    for t, (sik, skok) in TVARY.items():
        for n in (50, 120, 250):
            for rho in (-.3, 0., .2):
                for sr in (.3, .5, .8, 1.0):
                    try: D = doplnek(sr, rho, sik, n, A[0], A[3])
                    except ValueError as e: out["bunky"].append(dict(tvar=t, dni=n, rho=rho, sr=sr, nejde=str(e))); continue
                    v = [np.mean(spust(B, A, D, x, od=0, do=VYBER, skok=skok, syrove=True)[0] <= 252) for x in X]; x = X[int(np.argmax(v))]
                    out["bunky"].append(dict(tvar=t, dni=n, rho=rho, sr=sr, x_nej=x, nejlepsi=spust(B, A, D, x, skok=skok), pul=spust(B, A, D, .5, skok=skok), tretina=spust(B, A, D, 1 / 3, skok=skok)))
    uloz(f"mrizka_S14f_{sra}", out); print(sra, out["S14f_sama"], len(out["bunky"]))


def minimum():
    """Od jakého Sharpe doplňku se šance zvedne: průsečík křivky P(SR) se samotnou S14f. Symetrický doplněk, 250 dní."""
    B = banka(); out = []; S = np.arange(-.4, 1.21, .2)
    for sra in SRA:
        A = s14f(sra); z0 = zakl(B, A)
        for rho in (-.3, -.1, 0., .2, .4):
            for x in (1 / 3, .5):
                o = [spust(B, A, doplnek(s, rho, 0, 250, A[0], A[3]), x) for s in S]; r = dict(S14f=sra, rho=rho, podil=round(x, 2))
                wA, wB = vahy(x, rho); r["vzorec_podil"] = round(sra * (1 - wA) / wB, 2); r["vzorec_nejlepsi_delba"] = round(rho * sra, 2)
                for k in ("do12", "projde", "vyplata", "ztr_mes"):
                    zn = -1 if k == "ztr_mes" else 1; y = np.array([q[k] for q in o]) * zn; c = np.polyfit(S, y, 2); h = np.linspace(-.6, 1.5, 2101); f = np.polyval(c, h)
                    for nm, d in ((k, 0), (k + "_+5", 5)):
                        w = np.where(f >= z0[k] * zn + d)[0]; r[nm] = round(float(h[w[0]]), 2) if len(w) and w[0] > 0 else ("≤ −0,6" if len(w) else "> 1,5")
                out.append(r)
    uloz("minimum", out); print(pd.DataFrame(out).to_string())


def zavislost():
    """„Vydělává právě tehdy, když S14f ztrácí“ proti prosté nezávislosti, vše při stejném Sharpe doplňku."""
    B = banka(); out = []
    for sra in (1.0, .8, .5):
        A = s14f(sra); z = A[0]; mm = pd.Series(np.r_[z[-10:], z, z[:10]]).rolling(21, center=True).sum().values[10:-10]
        T = {"nezávislý": None, "celý zisk ve ztrátových dnech S14f": (z < 0) * 1., "celý zisk ve ztrátových měsících S14f": (mm < 0) * 1.}
        out.append(dict(S14f=sra, SR=None, zavislost="S14f sama", **zakl(B, A)))
        for sr in (.3, .5, .8):
            for nm, t in list(T.items()) + [("korelace −0,15", -.15), ("korelace −0,3", -.3), ("korelace −0,3, celý doplněk PŘED S14f", -.3001)]:
                D = doplnek(sr, t if isinstance(t, float) else 0, 0, 250, z, A[3], None if t is None or isinstance(t, float) else t)
                out.append(dict(S14f=sra, SR=sr, zavislost=nm, kor=round(D["rho"], 3), sharpe_spojeni=round((sum(np.array(vahy(1 / 3, D["rho"])) * (sra, sr))), 2), **spust(B, A, D, 1 / 3, skok=2 if nm.endswith("S14f") and "PŘED" in nm else 0)))
    uloz("zavislost", out); print(pd.DataFrame(out).to_string())


# ------------------------------------------------------------------ síla testu
def emax(n): g = 0.5772156649; return 0.0 if n <= 1 else (1 - g) * stats.norm.ppf(1 - 1 / n) + g * stats.norm.ppf(1 - 1 / (n * np.e))


@njit(parallel=True, cache=True)
def _vzorky(I, UA, EP, UB, z, zw, u, mu, q, c, p, s, sb, T):
    n = I.shape[0]; O = np.zeros((n, 8)); c2 = np.sqrt(1 - c * c)
    for k in prange(n):
        a1 = a2 = b1 = b2 = b3 = b4 = ab = 0.0
        for d in range(T):
            a, _, b, _, _ = _den(I[k, d], UA[k, d], EP[k, d], UB[k, d], z, zw, u, mu, q, c, c2, p, s, sb)
            a1 += a; a2 += a * a; b1 += b; b2 += b * b; b3 += b ** 3; b4 += b ** 4; ab += a * b
        a1 /= T; a2 /= T; b1 /= T; b2 /= T; b3 /= T; b4 /= T; ab /= T; vb = b2 - b1 * b1
        O[k] = (a1, np.sqrt(a2 - a1 * a1), b1, np.sqrt(vb), (ab - a1 * b1) / np.sqrt((a2 - a1 * a1) * vb), (b3 - 3 * b1 * b2 + 2 * b1 ** 3) / vb ** 1.5, (b4 - 4 * b1 * b3 + 6 * b1 * b1 * b2 - 3 * b1 ** 4) / vb ** 2, 0.0)
    return O


def kriteria(O, T, srk=.8, x=1 / 3):
    """p-hodnoty (malé = přijmout) na jednom vzorku. srk = opatrný Sharpe S14f, který se dosadí místo naměřeného."""
    a, sa, b, sb, r, g3, g4 = O[:, :7].T; sr = b / sb; Y = T / 252; psr = np.sqrt(np.maximum(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr * sr)); P = {}
    ds = lambda n: stats.norm.sf((sr - np.sqrt(max(1 / T, .12 / 252)) * emax(n)) * np.sqrt(T - 1) / psr)
    P["DSR N=213 doplněk"] = ds(213); P["DSR N=13 doplněk"] = ds(13); P["t-test doplňku"] = ds(1)
    al = sr - r * srk / R252; P["přírůstek (alfa ke S14f, S14f = 0,8)"] = stats.norm.sf(al * np.sqrt(T) / np.sqrt(1 - r * r))
    al = sr - r * a / sa; P["přírůstek (alfa, S14f naměřená)"] = stats.norm.sf(al * np.sqrt(T) / np.sqrt((1 - r * r) * (1 + (a / sa) ** 2)))
    n = np.sqrt((1 - x) ** 2 + x * x + 2 * x * (1 - x) * r); sp = ((1 - x) * a / sa + x * sr) / n; ra = ((1 - x) + x * r) / n; sA = a / sa
    P["rozdíl Sharpe ⅔+⅓ − S14f"] = stats.norm.sf((sp - sA) * np.sqrt(T) / np.sqrt(np.maximum(1e-9, 2 - 2 * ra + .5 * (sp ** 2 + sA ** 2 - 2 * sp * sA * ra ** 2))))
    P["t-test součtu ⅔+⅓"] = stats.norm.sf(sp * np.sqrt(T)); P["DSR N=213 součet"] = stats.norm.sf((sp - np.sqrt(max(1 / T, .12 / 252)) * emax(213)) * np.sqrt(T))
    P["_sr"] = sr * R252; P["_t"] = sr * np.sqrt(T)
    return P


SRY = (-.5, 0., .3, .5, .8, 1.0)


def vzorky(rho, sr, let, tvar_=0, dnu=250, sra=.8, n=8000):
    A = s14f(sra); T = int(let * 252); B = banka(n, T, SEMINKO + 7); D = doplnek(sr, rho, tvar_, dnu, A[0], A[3])
    return _vzorky(*B[:4], A[0], A[1], A[3], D["mu"], D["q"], D["c"], D["p"], D["s"], D["sb"], T), T


def sila():
    out = dict(vzorec={}, laťka_DSR={}, mc=[])
    z = stats.norm.ppf(.95) + stats.norm.ppf(.8)
    for s in (.3, .5, .8, 1.0):
        out["vzorec"][s] = {"t-test 5 %, síla 80 %, let": round((z / s) ** 2 * (1 + s * s / 504), 1), "t-test 10 %": round(((stats.norm.ppf(.9) + stats.norm.ppf(.8)) / s) ** 2, 1),
                            "přírůstek 5 %, kor −0,3 (S14f 0,8)": round((z * np.sqrt(1 - .09) / (s + .24)) ** 2, 1), "přírůstek 5 %, kor +0,2": round((z * np.sqrt(.96) / (s - .16)) ** 2, 1),
                            "5 trhů, vzájemná kor 0,3": round((z / (s * np.sqrt(5 / 2.2))) ** 2, 1)}
        lat = np.sqrt(.12) * emax(213); out["vzorec"][s]["DSR N=213"] = "nikdy" if s <= lat else round((z / (s - lat)) ** 2, 1)
    for y in (3, 5, 7, 10, 15):
        for n in (1, 13, 213): out["laťka_DSR"][f"{y} let, N={n}"] = round(np.sqrt(max(1 / y, .12)) * emax(n) + 1.645 / np.sqrt(y), 2)
    for y in (5, 10, 15):
        for rho in (-.3, 0., .2):
            for s in SRY:
                O, T = vzorky(rho, s, y); P = kriteria(O, T)
                out["mc"].append(dict(let=y, rho=rho, SR=s, **{k: round(float((v <= .05).mean() * 100), 1) for k, v in P.items() if k[0] != "_"}, **{"přírůstek 10 %": round(float((P["přírůstek (alfa ke S14f, S14f = 0,8)"] <= .10).mean() * 100), 1)}))
    # skrytý ocas: strategie bez výhody (Sharpe 0), malé výhry a vzácné velké ztráty; jak často projde
    oc = []
    for nm, sik, dnu in (("symetrický, 250 dní", 0, 250), ("šikmost −4, 120 dní", 4, 120), ("šikmost −4, 50 dní", 4, 50), ("šikmost −10, 50 dní", 10, 50)):
        for y in (3, 5, 10):
            O, T = vzorky(0., 0., y, sik, dnu); P = kriteria(O, T); oc.append(dict(tvar=nm, let=y, t_test=round(float((P["_t"] > 1.645).mean() * 100), 1), PSR=round(float((P["t-test doplňku"] <= .05).mean() * 100), 1), sharpe_nad_05=round(float((P["_sr"] > .5).mean() * 100), 1)))
    out["skryty_ocas"] = oc; uloz("sila", out)
    print(json.dumps(out["vzorec"], ensure_ascii=False, indent=0)); print(out["laťka_DSR"]); print(pd.DataFrame(out["mc"]).to_string()); print(pd.DataFrame(oc).to_string())


PRIOR = {"střední (ODHAD)": (.30, .40, .15, .10, .04, .01), "přísný (ODHAD)": (.40, .45, .09, .045, .012, .003), "vlídný (ODHAD)": (.20, .30, .20, .18, .09, .03)}


def kriterium():
    """Které kritérium přinese nejvíc: přínos = změna šance do 12 měsíců (⅔ S14f + ⅓ doplněk) × jak často kritérium takový doplněk přijme."""
    B = banka(); A = s14f(.8); z0 = zakl(B, A, mesice=False)["do12"]; out = dict(prinos_pb={}, tab=[], prah=[])
    for rho in (-.3, 0., .2):
        dp = np.array([spust(B, A, doplnek(s, rho, 0, 250, A[0], A[3]), 1 / 3, mesice=False)["do12"] - z0 for s in SRY]); out["prinos_pb"][str(rho)] = dict(zip(map(str, SRY), dp.round(1).tolist()))
        for y in (5, 10, 15):
            PP = [kriteria(*vzorky(rho, s, y)) for s in SRY]
            acc = {k: np.array([(p[k] <= .05).mean() for p in PP]) for k in PP[0] if k[0] != "_"}
            al = "přírůstek (alfa ke S14f, S14f = 0,8)"
            for h in (.10, .20, .01, .05 / 13): acc[f"přírůstek p ≤ {h:.3g}"] = np.array([(p[al] <= h).mean() for p in PP])
            acc["přírůstek p ≤ 0.1 a čistý Sharpe ≥ 0,3"] = np.array([((p[al] <= .1) & (p["_sr"] >= .3)).mean() for p in PP])
            acc["přijmi vždy"] = np.ones(6)
            for pn, w in PRIOR.items():
                w = np.array(w); dobry = dp > 0
                for k, a in acc.items():
                    out["tab"].append(dict(rho=rho, let=y, prior=pn, kriterium=k, prijme=round((w * a).sum() * 100, 1), falesne_z_prijatych=round((w * a)[~dobry].sum() / max((w * a).sum(), 1e-9) * 100), zachyti_dobrych=round((w * a)[dobry].sum() / w[dobry].sum() * 100), zachyti_05=round(a[3] * 100), prinos=round((w * a * dp).sum(), 2)))
                hs = np.r_[.0005, .001, .0025, .005, .01, .02, .03, .05, .075, .1, .15, .2, .25, .3, .4, .5]; g = [(w * np.array([(p[al] <= h).mean() for p in PP]) * dp).sum() for h in hs]
                out["prah"].append(dict(rho=rho, let=y, prior=pn, nejlepsi_p=float(hs[int(np.argmax(g))]), prinos=round(max(g), 2)))
    uloz("kriterium", out); t = pd.DataFrame(out["tab"]); print(out["prinos_pb"]); print(t[(t.let == 10) & (t.rho == 0)].to_string()); print(pd.DataFrame(out["prah"]).to_string())


def alternativy():
    B = banka(); L = banka(6000, 3780, SEMINKO + 3); out = dict(velikost=[], naklady=[], cas=[], dva_ucty=[], opakovani=[])
    for sra in (1.0, .8, .5):
        A = s14f(sra); N = NIC(A[0], A[3])
        for v in ((.5, .5), (.75, .75), (1., .75), (1.25, 1.), (1.5, 1.25), (2., 1.5)):
            o = zakl(L, A, od=0, do=6000, v=(*v, .75)); m = pol.mc(A[0], A[1], A[2], lambda f, zi, zb=0, v=v: (v[f - 1] / 2 if pol.CIL[f - 1] - zi <= 2 + 1e-9 else v[f - 1]), cesty=20000, dny=252, hotova=True, seed=3)
            out["velikost"].append(dict(S14f=sra, faze1=v[0], faze2=v[1], **o, opak12=round(m["opak"], 1), pokusu=round(m["pokusu"], 1)))
        for d in (0, .06, .12, .2): out["naklady"].append(dict(S14f=sra, pridano=d, **zakl(B, s14f(sra + d))))
        tp, tv, ko = zakl(B, A, syrove=True); out["cas"].append(dict(S14f=sra, **{f"{m} měs.": round(np.mean(tp <= m * 21) * 100, 1) for m in (3, 6, 12, 18, 24, 36, 60)}))
        # dva účty
        P1 = zakl(B, A, syrove=True)[0] <= 252
        r = dict(S14f=sra, jeden=round(P1.mean() * 100, 1))
        for nm, s in (("stejná strategie, druhý účet o 1 měsíc později", 21), ("o 3 měsíce později", 63), ("o 6 měsíců později", 126)):
            P2 = zakl(B, A, start=s, syrove=True)[0] <= 252; r[nm] = dict(aspon_jeden=round((P1 | P2).mean() * 100, 1), oba=round((P1 & P2).mean() * 100, 1), kor=round(np.corrcoef(P1, P2)[0, 1], 2))
        P2 = zakl(B, A, v=(.75, .6, .75), syrove=True)[0] <= 252; r["druhý účet s velikostí 0,75 / 0,6"] = dict(aspon_jeden=round((P1 | P2).mean() * 100, 1), oba=round((P1 & P2).mean() * 100, 1), kor=round(np.corrcoef(P1, P2)[0, 1], 2))
        for s in (.3, .5, .8):
            D = doplnek(s, 0., 0, 250, A[0], A[3]); PY = spust(B, A, D, 1.0, syrove=True)[0] <= 252; PC = spust(B, A, D, 1 / 3, syrove=True)[0] <= 252; PH = spust(B, A, D, .5, syrove=True)[0] <= 252
            r[f"doplněk {s} na vlastním účtu"] = dict(doplnek_sam=round(PY.mean() * 100, 1), aspon_jeden=round((P1 | PY).mean() * 100, 1), prumer_uctu=round((P1.mean() + PY.mean()) * 100, 1), spojeni_1_ucet_tretina=round(PC.mean() * 100, 1), spojeni_1_ucet_pul=round(PH.mean() * 100, 1), spojeni_2_ucty_prumer=round(200 * PC.mean(), 1))
        out["dva_ucty"].append(r)
        out["opakovani"].append(dict(S14f=sra, **{f"{m} měs.": {k: round(v, 1) for k, v in pol.mc(A[0], A[1], A[2], pol.velikost, cesty=20000, dny=m * 21, hotova=True, seed=3).items() if k in ("jeden", "opak", "pokusu")} for m in (12, 18, 24)}))
    out["paper"] = {f"{m} měs.": dict(chyba_sharpe=round(1 / np.sqrt(m / 12), 2), sance_ze_paper_ukaze_plus_kdyz_bez_vyhody=50, sance_plus_kdyz_08=round(stats.norm.cdf(.8 * np.sqrt(m / 12)) * 100)) for m in (3, 6, 12, 24)}
    uloz("alternativy", out)
    for k, v in out.items(): print(k); print(pd.DataFrame(v).to_string() if k not in ("dva_ucty", "paper", "opakovani") else json.dumps(v, ensure_ascii=False, indent=0))


def samostatny():
    """Úplně nový model BEZ S14f: jaký Sharpe potřebuje, aby prošel obě fáze do 12 měsíců v ≥ 70 % (jeden pokus / s opakováním)."""
    B = banka(); A = s14f(.8); S = (.8, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0); out = []
    g = np.random.default_rng(SEMINKO); n = 40000; ua, e, ub = g.random(n), g.standard_normal(n), 1 - g.random(n)
    for nm, sik, dnu, skok in (("tvar S14f", None, 0, 0), ("symetrický, 250 dní", 0, 250, 0), ("symetrický, 120 dní", 0, 120, 0), ("symetrický, 50 dní", 0, 50, 0), ("šikmost −2, 120 dní", 2, 120, 1), ("šikmost −4, 120 dní", 4, 120, 1)):
        for v in ((1.25, 1.0), (1.0, 1.0), (1.5, 1.25)) + (((.75, .75), (.5, .5)) if skok else ()):
            r = dict(tvar=nm, faze1=v[0], faze2=v[1]); j = []; o = []
            fv = lambda f, zi, zb=0, v=v: (v[f - 1] / 2 if pol.CIL[f - 1] - zi <= 2 + 1e-9 else v[f - 1])
            for s in S:
                if sik is None:
                    Z = s14f(s); j.append(zakl(B, Z, v=(*v, .75), mesice=False)["do12"]); o.append(pol.mc(*Z[:3], fv, cesty=20000, dny=252, hotova=True, seed=3)["opak"])
                else:
                    D = doplnek(s, 0, sik, dnu, A[0], A[3]); j.append(spust(B, A, D, 1.0, v=(*v, .75), skok=skok, mesice=False)["do12"])
                    if skok: continue                                   # politika_s30 skok přes stop neumí, opakování jen se stopem
                    y = np.where(ua < D["p"], D["mu"][0] + D["s"] * np.interp(np.clip(e, -6, 6), LAT, D["q"]), 0.0); wy = np.where(ua < D["p"], (y - np.sqrt(y * y - 2 * D["sb"] ** 2 * np.log(ub))) / 2, 0.0)
                    y = y - y.mean() + s / R252; wy = np.minimum(wy, np.minimum(y, 0)); o.append(pol.mc(y, wy, (ua < D["p"]).astype(np.int64), fv, cesty=20000, dny=252, hotova=True, seed=3)["opak"])
            pr = lambda q: round(float(np.interp(70, q, S)), 2) if len(q) and max(q) >= 70 else "> 3"
            r.update(jeden_pokus_70=pr(j), s_opakovanim_70=pr(o) if o else None, jeden={str(s): round(q, 1) for s, q in zip(S, j)}, opak={str(s): round(q, 1) for s, q in zip(S, o)}); out.append(r)
    uloz("samostatny", out); print(pd.DataFrame(out)[["tvar", "faze1", "faze2", "jeden_pokus_70", "s_opakovanim_70"]].to_string())


if __name__ == "__main__":
    c = sys.argv[1]
    mrizka(float(sys.argv[2])) if c == "mrizka" else globals()[c]()
