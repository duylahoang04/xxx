"""N20 podrobně: všech 15 z 22 strategií „Vader“ (@astongilltrading), u kterých autor ukázal pravidla (Duy 23. 12. 2026 11:12). Prereg docs/test-n20-prereg.md.
Skrytá čísla (stop, cíl, prahy) neříká. Verze se proto vybírá podle OTISKU: kolik obchodů, úspěšnost a podíl longů sám ukázal. Zisk se při výběru nepočítá ani nevypisuje.
  python3 scripts/test_n20.py otisk  -> 10 nejbližších verzí každé strategie do vysledky/n20_otisk.json (bez zisku)
  python3 scripts/test_n20.py test   -> jeden běh vybraných verzí, jen se zamčenou předregistrací (strážce dat)
  python3 scripts/test_n20.py dodatek -> po testu, jen popis: strop mřížky, častá chyba vstupu, šance bez výhody"""
import itertools, json, multiprocessing as mp, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_s42 as Z  # noqa: E402
P = "docs/test-n20-prereg.md"; RTH = 930; NAN = np.nan  # minuta 0 = 18:00 NY, 930 = 9:30
JEHO = 1.18; FTMO = 1.95; BP = .7e-4  # náklad na obchod tam a zpět v bodech: jeho (poplatek + 1 tick), FTMO (S43), poměr k ceně pro starší roky
# otisk z jeho videí: od, obchodů, úspěšnost, podíl longů (None = neukázal), PF, zisk USD, propad USD
OTISK = {"Sovereign": ("2021-01-01", 1343, .521, .523, 1.63, 76262, 2221), "Reaper": ("2020-07-01", 1567, .456, .534, 1.52, 77897, 2590), "Blackout": ("2020-01-01", 3585, .672, None, 1.36, 73666, 2779),
         "Havoc": ("2020-01-01", 725, None, None, 1.70, 37434, 1973), "Onslaught": ("2020-01-01", 940, .829, None, None, 38800, None), "Eclipse": ("2020-01-01", 1230, .37, 1., 1.39, 28900, None),
         "Revenant": ("2020-01-01", 1774, .512, None, 1.20, 46552, 6391), "Legion": ("2020-01-01", 11328, .571, .612, 1.54, 275298, 5199), "Tyrant": ("2020-01-01", 1720, .548, .547, 1.17, 101688, 14387),
         "Tyrant X": ("2020-01-01", 984, .571, None, 1.30, 89163, 6619), "Specter": ("2020-01-01", 2590, .827, None, 1.13, 52394, 12797), "Bastion": ("2020-01-01", 1411, .695, None, 1.13, 23175, 9441),
         "Vanguard": ("2020-01-01", 2526, .786, None, 1.03, 15506, 45913), "Wraith": ("2020-01-01", 2622, .846, None, .97, -10268, 36141), "Wraith X": ("2020-01-01", 1841, .852, None, 1.02, 5439, 16298)}


def wilder(x, n):
    return pd.Series(x).ewm(alpha=1 / n, adjust=False).mean().values


def data(od="2010-06-07", do="2026-11-30"):
    """Matice den × minuta (18:00–17:00 NY): o h l c vwap + trend (ADX 14 na 5 min), objem a volatilita proti obvyklé hodnotě téže doby. Vše známé na konci dané minuty."""
    x = Z.nacti("nq_1m", od, do); loc = x.index.tz_localize(None); S = (loc + pd.Timedelta(hours=6)).normalize(); D = pd.DatetimeIndex(np.unique(S)); i = np.searchsorted(D.values, S.values)
    m = np.asarray((loc.hour * 60 + loc.minute + 360) % 1440); r = m < 1380; M = np.full((8, len(D), 1380), NAN)
    for k, s in enumerate("ohlc"): M[k, i[r], m[r]] = x[s].values[r]
    vol = np.zeros((len(D), 1380)); vol[i[r], m[r]] = x.v.values[r]; pv = np.zeros_like(vol); pv[i[r], m[r]] = (x.c * x.v).values[r]
    c = pd.DataFrame(M[3].T).ffill().values.T; plne = np.isfinite(M[0, :, RTH:RTH + 390]).sum(1) >= 380; stejny = np.zeros(len(D), bool); g = x.groupby(i).kon.nunique(); stejny[g.index] = g.values == 1
    ok = plne & stejny & np.isfinite(M[0, :, RTH]) & (np.isfinite(M[0, :, :RTH]).sum(1) > 300)
    for k in range(4): M[k] = np.where(np.isfinite(M[k]), M[k], c)
    with np.errstate(all="ignore"): M[4] = pv.cumsum(1) / vol.cumsum(1)
    warnings.simplefilter("ignore", RuntimeWarning); h5 = np.nanmax(M[1].reshape(len(D), 276, 5), 2); l5 = np.nanmin(M[2].reshape(len(D), 276, 5), 2); c5 = M[3].reshape(len(D), 276, 5)[:, :, 4]; v5 = vol.reshape(len(D), 276, 5).sum(2)
    f = lambda a: pd.Series(a.ravel()).ffill().bfill().values
    h, l, cc = f(h5), f(l5), f(c5); pc = np.r_[cc[0], cc[:-1]]; tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc))); up = np.diff(h, prepend=h[0]); dn = -np.diff(l, prepend=l[0]); atr = wilder(tr, 14)
    with np.errstate(all="ignore"): pdi = wilder(np.where((up > dn) & (up > 0), up, 0), 14) / atr; mdi = wilder(np.where((dn > up) & (dn > 0), dn, 0), 14) / atr; adx = wilder(np.nan_to_num(abs(pdi - mdi) / (pdi + mdi)) * 100, 14)
    obv = lambda a: a / pd.DataFrame(a).rolling(14, min_periods=5).mean().shift(1).replace(0, NAN).values
    for k, a in ((5, adx.reshape(-1, 276)), (6, obv(v5)), (7, obv(atr.reshape(-1, 276)))):
        b = np.full((len(D), 1380), NAN); b[:, 4:] = np.repeat(a, 5, 1)[:, :1376]; M[k] = b
    M = M[:, ok]; D = D[ok]; rh = M[1, :, RTH:RTH + 390].max(1); rl = M[2, :, RTH:RTH + 390].min(1); A = pd.Series(rh - rl).rolling(14).mean().shift(1).values; vc = np.r_[NAN, (rh - rl)[:-1]]
    od_o = abs(M[3, :, RTH:RTH + 390] / M[0, :, RTH][:, None] - 1); sig = pd.DataFrame(od_o).rolling(14).mean().shift(1).values
    zima = np.array([t.utcoffset().total_seconds() == -18000 for t in (D + pd.Timedelta(hours=12)).tz_localize("America/New_York")]); n = np.isfinite(A) & np.isfinite(vc)
    return dict(M=M[:, n], D=D[n], A=A[n], vc=vc[n], sig=sig[n], tokio=np.where(zima, 60, 120)[n], cena=M[0, n, RTH], on=np.c_[M[1, :, :RTH].max(1), M[2, :, :RTH].min(1), M[3, :, RTH - 1]][n], zav=M[3, n, RTH + 389])


@njit
def obchod(o, h, l, j, e, d, risk, cil, be, T):
    """Od minuty j drží směr d ze vstupu e. V jedné minutě má přednost stop; cíl se počítá až při překročení. Vrací výsledek, nejhorší stav a minutu konce."""
    sl = e - d * risk; w = 0.
    for q in range(j, T):
        a = l[q] if d > 0 else h[q]; b = h[q] if d > 0 else l[q]
        if d * (a - sl) <= 0:
            x = d * ((sl if q == j or d * (o[q] - sl) > 0 else o[q]) - e); return x, min(w, x), q
        w = min(w, d * (a - e))
        if cil > 0 and d * (b - e) > cil: return cil, w, q
        if be > 0 and d * (b - e) >= be and d * (sl - e) < 0: sl = e
    x = d * (o[T] - e); return x, min(w, x), T


@njit
def pruraz(M, s, hi, lo, A, smer, zac, tf, posl, konec, st, sx, cil, be, drz, maxn, telo, zav, adx, obj, vola, dotek, maxr, maxe, vwap, jednou, fade, rev, chyba=False):
    """Průraz úrovní hi/lo. s = začátek seance (minuta), zac/posl/konec minuty od něj, tf = délka spouštěcí svíčky (0 = dotyk). st: 0 stop sx × šířka, 1 za svíčkou, 2 sx × denní rozpětí.
    smer: 0 oba, ±1 jen tím směrem, 9 neobchodovat. Vrací řádky (den, směr, risk, výsledek, nejhorší, minuta vstupu, minuta konce)."""
    N = M.shape[1]; R = np.zeros((N * max(1, maxn + rev), 7)); n = 0
    for i in range(N):
        if smer[i] == 9: continue
        o, h, l, c, vw = M[0, i], M[1, i], M[2, i], M[3, i], M[4, i]; H, L = hi[i], lo[i]; w = H - L; S = s[i]; T = min(S + konec, 1379); q = S + zac; k = 0; dh = dl = 0
        if not (w > 0 and np.isfinite(o[S])): continue
        while q < min(S + posl, T - 2) and k < maxn:
            if tf == 0:
                if h[q] > H and l[q] < L: break
                d = 1 if h[q] > H else (-1 if l[q] < L else 0); j = q; e = max(H, o[q]) if d > 0 else min(L, o[q]); ch = cl = e
            else:
                if (q + 1 - S - zac) % tf: q += 1; continue
                d = 1 if c[q] > H else (-1 if c[q] < L else 0); j = q + 1; e = o[j] if not chyba else (H if d > 0 else L); ch = h[q - tf + 1:q + 1].max(); cl = l[q - tf + 1:q + 1].min()
                if d == 0: dh += ch >= H - .1 * w; dl += cl <= L + .1 * w
            if d == 0 or (smer[i] != 0 and d != smer[i]): q += 1; continue
            ok = M[5, i, q] >= adx and M[6, i, q] >= obj and M[7, i, q] >= vola
            if tf > 0:
                sv = max(ch - cl, .25); ok = ok and d * (c[q] - o[q - tf + 1]) >= telo * sv and (c[q] - cl if d > 0 else ch - c[q]) >= zav * sv and (dh if d > 0 else dl) >= dotek
            if vwap and d * (c[q] - vw[q]) <= 0: ok = False
            risk = sx * w if st == 0 else (abs(e - (cl if d > 0 else ch)) + .25 if st == 1 else sx * A[i]); risk = max(risk, 2.)
            if risk > maxr * A[i] or d * (e - (H if d > 0 else L)) > maxe * w: ok = False
            if not ok:
                if fade: d = -d
                elif jednou: break
                else: q += 1; continue
            x, v, t = obchod(o, h, l, j, e, d, risk, cil * risk, be * risk, min(T, j + drz)); R[n] = np.array((float(i), float(d), risk, x, v, float(j), float(t))); n += 1; k += 1
            if rev and x < 0 and t + 1 < T - 2:
                e = o[t + 1]; x, v, t = obchod(o, h, l, t + 1, e, -d, risk, cil * risk, be * risk, min(T, t + 1 + drz)); R[n] = np.array((float(i), float(-d), risk, x, v, float(t), float(t))); n += 1; k += 1
            q = t + 1
    return R[:n]


@njit
def eclipse(M, A, pas, tf, xtf, maxn):
    """Jen long: závěr tf-minutové svíčky nad horním pásmem, konec závěrem pod VWAP (kontrola po xtf minutách) nebo 15:59."""
    N = M.shape[1]; R = np.zeros((N * maxn, 7)); n = 0
    for i in range(N):
        o, l, c, vw = M[0, i], M[2, i], M[3, i], M[4, i]; k = 0; q = 930; T = 1319; drzi = False; e = w = 0.; j = 0
        while q < T:
            m = q - 929
            if drzi:
                w = min(w, l[q] - e)
                if (m % xtf == 0 and c[q] < vw[q]) or q == T - 1:
                    x = o[q + 1] - e; R[n] = np.array((float(i), 1., A[i], x, min(w, x), float(j), float(q + 1))); n += 1; drzi = False
            elif k < maxn and m % tf == 0 and m < 360 and c[q] > pas[i, m - 1] and c[q] > vw[q]: e = o[q + 1]; j = q + 1; w = 0.; drzi = True; k += 1
            q += 1
    return R[:n]


def orb(X, s, R):
    """Vrchol a dno prvních R minut od začátku seance s."""
    M = X["M"]; ix = np.arange(len(s))[:, None]; j = s[:, None] + np.arange(R); return M[1][ix, j].max(1), M[2][ix, j].min(1)


def spust(X, jm, p):
    """Jedna verze strategie → řádky obchodů. Nezadané filtry jsou vypnuté."""
    M, A, N = X["M"], X["A"], len(X["A"]); p = dict(p); ny = np.full(N, RTH); smer = np.zeros(N, np.int64)
    if jm == "Eclipse":
        O = M[0, :, RTH][:, None]; pas = O * (1 + p["k"] * X["sig"]) if p["typ"] == "sum" else O + np.ones((N, 390)) * p["k"] * X["vc"][:, None]
        return eclipse(M, A, pas, p["tf"], p["xtf"], p["maxn"])
    if jm == "Legion":  # trend = jen směrem, kterým leží včerejší závěr proti průměru posledních tolika dnů (0 = oba směry)
        tr = p.pop("trend"); zv = pd.Series(X["zav"]).shift(1); smer = smer if tr == 0 else np.where(zv >= zv.rolling(tr, min_periods=1).mean(), 1, -1).astype(np.int64)
        sl = [(ny, r) for r in (5, 10, 15, 30, 45, 60)] + [(X["tokio"], r) for r in (5, 10, 15, 30, 45, 60)] + [(np.zeros(N, np.int64), r) for r in (5, 10, 15, 30, 60)]
        return np.concatenate([_p(X, s, *orb(X, s, r), smer, dict(p, zac=r)) for s, r in sl])
    if jm == "Revenant":  # směr a síla prvních D minut od otevření, vstup hned po nich, držet do konce
        D = p.pop("D"); mi = p.pop("min"); po = M[3, :, RTH + D - 1] - M[0, :, RTH]; hi, lo = orb(X, ny, D); smer = np.where(abs(po) >= mi * (hi - lo), np.sign(po), 9).astype(np.int64)
        return _p(X, ny, np.where(smer == 1, M[3, :, RTH + D] - 1e4, hi + 1e6), np.where(smer == 1, -1e6, M[3, :, RTH + D] + 1e4), smer, dict(p, zac=D, tf=1))
    if jm == "Blackout":
        k = p.pop("k"); O = M[0, :, RTH]; return _p(X, ny, O + k * X["vc"], O - k * X["vc"], smer, dict(p, zac=0, tf=30, vwap=True), X["vc"])
    if jm == "Havoc":
        z = p.pop("okraj"); u = (X["on"][:, 2] - X["on"][:, 1]) / np.maximum(X["on"][:, 0] - X["on"][:, 1], .25); smer = np.where(u >= 1 - z, 1, np.where(u <= z, -1, 9)).astype(np.int64)
    R = p.pop("R"); return _p(X, ny, *orb(X, ny, R), smer, dict(p, zac=R))


def _p(X, s, hi, lo, smer, p, A=None):
    q = dict(zac=0, tf=5, posl=330, konec=385, st=0, sx=1., cil=0., be=0., drz=2000, maxn=1, telo=-9., zav=-9., adx=0., obj=0., vola=0., dotek=0, maxr=99., maxe=99., vwap=False, jednou=False, fade=False, rev=False, chyba=False)
    assert not set(p) - set(q), set(p) - set(q); q.update(p); return pruraz(X["M"], s, hi, lo, X["A"] if A is None else A, smer, *q.values())


F_, T_ = False, True
MRIZKY = {  # jen to, co autor k pravidlu neřekl
    "Sovereign": dict(R=(15, 30), tf=(5,), konec=(360,), sx=(.5, 1.), cil=(1., 1.5, 2., 3.), be=(0., 1., 1.5), telo=(.5, .6, .7), zav=(.6, .7, .8), dotek=(0, 1, 2), fade=(F_, T_), jednou=(T_,)),
    "Reaper": dict(R=(60,), tf=(1, 5, 15), drz=(180,), sx=(.25, .33, .5, .75, 1.), cil=(0., 1.5, 2., 2.5, 3.), telo=(-9., .3, .5, .7), be=(0., 1.), maxn=(1, 2)),
    "Blackout": dict(k=(.05, .1, .15, .2, .25, .3, .4), st=(2,), sx=(.15, .2, .3, .4, .5, .6), cil=(.4, .5, .6, .7, .85, 1.), maxn=(2, 3, 4, 6, 10), konec=(360,), posl=(301, 331)),
    "Havoc": dict(R=(5, 15, 30), tf=(1, 5), okraj=(.2, .25, .33), adx=(15., 20., 25., 30.), sx=(.5, 1.), cil=(0., 1., 1.5, 2., 3.), konec=(150, 360)),
    "Onslaught": dict(R=(5, 15, 30), tf=(5,), konec=(150,), posl=(145,), st=(1,), cil=(.2, .25, .3, .4, .5), adx=(15., 20., 25., 30.), telo=(.4, .5, .6), maxr=(.15, .2, .3, .4), maxe=(.25, .5, 1.), jednou=(T_,)),
    "Eclipse": dict(typ=("sum", "vcera"), k=(.1, .2, .3, .4, .5, .75, 1., 1.25), tf=(5, 15, 30), xtf=(1, 5, 15, 30), maxn=(1, 2, 3, 5)),
    "Revenant": dict(D=(5, 15, 30, 60), min=(0., .2, .4), st=(2,), sx=(.15, .25, .35, .5, .75, 1., 9.)),
    "Legion": dict(tf=(5,), trend=(0, 20, 50), sx=(.5, 1.), cil=(.75, 1., 1.5, 2.), adx=(15., 20., 25.), obj=(1., 1.25, 1.5), vola=(0., 1.), posl=(180,), konec=(240, 360)),
    "Tyrant": dict(R=(5, 15, 30, 60), tf=(1, 5), st=(0,), sx=(1., 1.5, 2., 3., 9.), vwap=(F_, T_)),
    "Tyrant X": dict(R=(5, 15, 30, 60), tf=(1, 5), sx=(1., 1.5, 2., 3., 9.), vwap=(T_,), adx=(20., 25., 30.), telo=(-9., .5, .7), obj=(0., 1.)),
    "Specter": dict(R=(5, 15, 30), tf=(0, 1, 5), sx=(.5, 1., 1.5), cil=(.1, .15, .2, .25, .3, .4), maxn=(2, 3), posl=(60, 120, 330)),
    "Bastion": dict(R=(30, 60), tf=(15, 30), sx=(.5, 1., 1.5, 2.), cil=(.25, .33, .5, .67, .75), telo=(-9., .3, .5), posl=(150, 330)),
    "Vanguard": dict(R=(5, 15, 30), tf=(1, 5), sx=(.5, 1., 1.5), cil=(.15, .2, .25, .3, .4), maxn=(1, 2), rev=(T_,), posl=(120, 330)),
    "Wraith": dict(R=(5, 15, 30), tf=(0, 1, 5), sx=(.5, 1., 1.5, 2.), cil=(.1, .15, .2, .25, .3), maxn=(2, 3), posl=(60, 120, 330)),
    "Wraith X": dict(R=(5, 15, 30), tf=(1, 5), sx=(.5, 1., 1.5, 2.), cil=(.1, .15, .2, .25, .3), maxn=(2, 3), posl=(120, 330), telo=(.5, .7), adx=(0., 20.))}


def verze(jm):
    g = MRIZKY[jm]; return [dict(zip(g, v)) for v in itertools.product(*g.values())]


def _otisk1(a):
    jm, V = a; D = X_["D"]; od, cn, cw, cl = OTISK[jm][:4]; z = int(np.searchsorted(D, pd.Timestamp(od))); r = []
    for p in V:
        t = spust(X_, jm, p); t = t[t[:, 0] >= z]; n = len(t)
        if n < 50: continue
        w = float((t[:, 3] > JEHO).mean()); lg = float((t[:, 1] > 0).mean())
        v = (np.log(n / cn) / .10) ** 2 + (0 if cw is None else ((w - cw) / .02) ** 2) + (0 if cl is None or cl == 1 else ((lg - cl) / .03) ** 2); r.append((round(v ** .5, 3), n, round(w, 3), round(lg, 3), p))
    return jm, r


def otisk():
    global X_
    X_ = data(); out = {}; V = {j: verze(j) for j in OTISK}; ukoly = [(j, v[i:i + 60]) for j, v in V.items() for i in range(0, len(v), 60)]; tot = sum(map(len, V.values()))
    for j in ("Sovereign", "Eclipse"): spust(X_, j, V[j][0])  # překlad před rozdělením na jádra
    with mp.get_context("fork").Pool(4) as pool:
        for jm, r in pool.imap_unordered(_otisk1, ukoly): out.setdefault(jm, []).extend(r)
    for jm in OTISK:
        r = sorted(out[jm], key=lambda z: z[0])[:10]; out[jm] = r; b = r[0]; print(f"{jm:10s} verzí {len(V[jm]):4d} | on {OTISK[jm][1:4]} | my {b[1]} {b[2]} {b[3]} | vzdálenost {b[0]} (desátá {r[9][0]}) {b[4]}")
    (K / "vysledky/n20_otisk.json").write_text(json.dumps(dict(verzi_celkem=tot, nejblizsi={j: out[j] for j in OTISK}), ensure_ascii=False, indent=1)); print("verzí celkem", tot)


def denne(X, t, naklad):
    """Obchody → výsledek a nejhorší okamžik dne v R (stejné riziko na obchod). naklad = body na obchod po dnech."""
    i = t[:, 0].astype(int); x = (t[:, 3] - naklad[i]) / t[:, 2]; w = (t[:, 4] - naklad[i]) / t[:, 2]; N = len(X["D"]); d = np.bincount(i, x, N); c = pd.Series(x).groupby(i).cumsum().values - x
    m = np.zeros(N); np.minimum.at(m, i, c + w); return pd.Series(d, X["D"]), pd.Series(np.minimum(m, d), X["D"])


def pf(x): return round(float(x[x > 0].sum() / max(-x[x < 0].sum(), 1e-9)), 2)


def _mer(a):
    """Čísla jedné verze. Vrací i denní řady s náklady FTMO (2010–2019 poměrem k ceně)."""
    jm, p = a; X = X_; D = X["D"]; t = spust(X, jm, p); den = D[t[:, 0].astype(int)]; N = len(D); stare = np.asarray(D < "2020"); od = pd.Timestamp(OTISK[jm][0]); j = np.asarray(den >= od); sh = Z.sh
    n1 = np.full(N, JEHO); nf = np.where(stare, BP * X["cena"], FTMO); r1 = (t[:, 3] - JEHO) / t[:, 2]; d1, _ = denne(X, t, n1); d, w = denne(X, t, nf); d2, _ = denne(X, t, 2 * nf); rf = (t[:, 3] - nf[t[:, 0].astype(int)]) / t[:, 2]
    f = np.asarray(den >= "2026-08-01"); y = d1[od:].groupby(d1[od:].index.year).sum(); y0 = d[:"2019"].groupby(d[:"2019"].index.year).sum()
    o = dict(obchodu=int(j.sum()), uspesnost=round(float((r1[j] > 0).mean()), 3), longu=round(float((t[j, 1] > 0).mean()), 3), pf_jeho_naklady=pf(r1[j]), pf_2020_23=pf(r1[np.asarray((den >= od) & (den < "2024"))]), pf_2024_26=pf(r1[np.asarray(den >= "2024")]), zelenych_let=f"{int((y > 0).sum())} ze {len(y)}", prumer_R=round(float(r1[j].mean()), 3),
             pf_ftmo=pf(rf[j]), pf_2010_19=pf(rf[np.asarray(den < "2020")]), zelenych_let_2010_19=f"{int((y0 > 0).sum())} z {len(y0)}", sharpe_jeho_naklady=sh(d1[od:]), sharpe_2010_19=sh(d[:"2019"]), sharpe_2020_26=sh(d["2020":]), sharpe_2020_26_2x=sh(d2["2020":]), sharpe_2010_19_hrube=sh(denne(X, t, 0 * nf)[0][:"2019"]),
             dopredu=dict(obchodu=int(f.sum()), uspesnost=round(float((r1[f] > 0).mean()), 3), pf=pf(r1[f])), drzeni_min=round(float(np.median(t[j, 6] - t[j, 5]))), stop_bodu=round(float(np.median(t[j, 2]))), roky_R={int(k): round(float(v), 1) for k, v in pd.concat([y0, d["2020":].groupby(d["2020":].index.year).sum()]).items()})
    return jm, o, d, w


def test():
    global X_
    SD.zamek(P); [SD.otevri("nq_1m", z, P, "N20 " + j) for j in OTISK for z in ("OOS", "HOLDOUT")]
    X_ = data(); V = json.loads((K / "vysledky/n20_otisk.json").read_text())["nejblizsi"]; [spust(X_, j, V[j][0][4]) for j in ("Sovereign", "Eclipse")]; sh = Z.sh
    with mp.get_context("fork").Pool(4) as pool: R = pool.map(_mer, [(j, v[4]) for j in OTISK for v in V[j]], chunksize=5)
    s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); D = X_["D"]; vse = {}; W = {}; o = {}
    S14 = pd.concat([s.abp[:"2019"], s.a["2020":]]).reindex(D).fillna(0); S14w = s.aw.reindex(D).fillna(0); nor = lambda x: x / x["2020":].std(); rng = np.random.default_rng(20); B = [((rng.integers(0, len(D), len(D) // 20 + 1)[:, None] + np.arange(20)).ravel()[:len(D)]) % len(D) for _ in range(2000)]
    def spolu(d):
        q = (nor(S14) + nor(d)) / 2; a, b = S14.values, q.values; f = lambda x: x.mean() / x.std() * 252 ** .5; v = np.array([f(b[i]) - f(a[i]) for i in B])
        return dict(prinos_2010_19=round(sh(q[:"2019"]) - sh(S14[:"2019"]), 2), prinos_2020_26=round(sh(q["2020":]) - sh(S14["2020":]), 2), p=round(float((v <= 0).mean()), 3), korelace=round(float(S14["2020":].corr(d["2020":])), 2))
    for n, jm in enumerate(OTISK):
        g = R[10 * n:10 * n + 10]; h, d, w = g[0][1], g[0][2], g[0][3]; vse[jm], W[jm] = d, w; md = lambda k: round(float(np.median([z[1][k] for z in g])), 2); h["verze"] = V[jm][0][4]; h["vzdalenost"] = V[jm][0][0]
        h["deset_verzi"] = {k: [md(k), min(z[1][k] for z in g), max(z[1][k] for z in g)] for k in ("pf_jeho_naklady", "sharpe_2010_19", "sharpe_2020_26", "sharpe_2020_26_2x")}; h["s14f"] = spolu(d)
        h["ftmo_do_roka_pct"] = {"2020-26": Z.sance(d["2020":].values, w["2020":].values), "2010-19": Z.sance(d[:"2019"].values, w[:"2019"].values)}; e = d["2020":].cumsum() / d["2020":].std(); h["propad_v_dennich_sd"] = round(float((e - np.maximum.accumulate(np.maximum(e, 0))).min()), 1)
        q = SD.zapis("N20 " + jm, "nq_1m", "OOS", P, d["2019":"2025-11-30"]); h["strazce"] = {k: q[k] for k in ("n", "dsr", "verdikt")}; c, m = h["s14f"], h["deset_verzi"]; cil = OTISK[jm][4]
        h["A"] = None if cil is None else bool(h["pf_jeho_naklady"] >= cil - .1)
        h["B"] = [bool(z) for z in (h["sharpe_2010_19"] >= .5, h["sharpe_2020_26"] >= .5 and h["sharpe_2020_26_2x"] >= .3, c["prinos_2010_19"] >= .1 and c["prinos_2020_26"] >= .1 and c["p"] < .1, m["sharpe_2010_19"][0] >= .5 and m["sharpe_2020_26"][0] >= .5 and m["sharpe_2020_26_2x"][0] >= .3, h["strazce"]["dsr"] >= .95)]; o[jm] = h
    T = pd.DataFrame(vse); w = pd.DataFrame(W); sk = {"Blackout + Legion": ["Blackout", "Legion"], "jeho 7 nejlepších": ["Legion", "Blackout", "Reaper", "Sovereign", "Havoc", "Onslaught", "Eclipse"], "všech 15": list(OTISK)}; sp = {}
    for k, q in {**sk, "S14f": None}.items():
        x = S14 if q is None else (T[q] / T.loc["2020":, q].std()).mean(axis=1); y = S14w if q is None else (w[q] / T.loc["2020":, q].std()).mean(axis=1); r = x.groupby(x.index.year).sum()
        sp[k] = dict(sharpe_2010_19=sh(x[:"2019"]), sharpe_2020_26=sh(x["2020":]), sharpe_2024_26=sh(x["2024":]), zelenych_let_2020_26=int((r.loc[2020:] > 0).sum()), zelenych_let_2010_19=f"{int((r.loc[:2019] > 0).sum())} z {len(r.loc[:2019])}", ftmo_do_roka_pct={"2020-26": Z.sance(x["2020":].values, y["2020":].values), "2010-19": Z.sance(x[:"2019"].values, y[:"2019"].values)}, **({} if q is None else dict(s14f=spolu(x))))
    x = S14["2020":]; sp["bez výhody (S14f s průměrem 0)"] = dict(ftmo_do_roka_pct=Z.sance((x - x.mean()).values, np.minimum(S14w["2020":] - x.mean(), x - x.mean()).values)); T["S14f"] = S14; T.round(5).to_csv(K / "vysledky/n20_dny.csv")
    k = T["2020":].corr().round(2); (K / "vysledky/n20_vsech.json").write_text(json.dumps(dict(strategie=o, spojeni=sp, korelace=k.to_dict()), ensure_ascii=False, indent=1, default=str))
    for j, h in o.items(): print(f"{j:10s} PF {OTISK[j][4]} / my {h['pf_jeho_naklady']} {h['deset_verzi']['pf_jeho_naklady']} | roky {h['zelenych_let']} | Sh 10-19 {h['sharpe_2010_19']} {h['deset_verzi']['sharpe_2010_19']} | 20-26 FTMO {h['sharpe_2020_26']} 2x {h['sharpe_2020_26_2x']} | {h['s14f']} | FTMO {h['ftmo_do_roka_pct']} | dopředu {h['dopredu']} | A {h['A']} B {h['B']} dsr {h['strazce']['dsr']} N {h['strazce']['n']}")
    for j, h in sp.items(): print(j, h)


def _strop(a):
    jm, V, chyba = a; X = X_; z = int(np.searchsorted(X["D"], pd.Timestamp(OTISK[jm][0]))); r = []
    for p in V:
        t = spust(X, jm, dict(p, chyba=True) if chyba else p); t = t[t[:, 0] >= z]
        if len(t) < 50: continue
        x = (t[:, 3] - JEHO) / t[:, 2]; cn, cw, cl = OTISK[jm][1:4]; w = float((x > 0).mean()); lg = float((t[:, 1] > 0).mean())
        r.append((((np.log(len(t) / cn) / .10) ** 2 + (0 if cw is None else ((w - cw) / .02) ** 2) + (0 if cl is None or cl == 1 else ((lg - cl) / .03) ** 2)) ** .5, pf(x), len(t), round(w, 3)))
    return jm, chyba, r


def dodatek():
    """Po testu, jen popis: a) jaký PF dá nejlepší nastavení z celé mřížky, b) co udělá častá chyba backtestu (vstup za cenu úrovně, i když se čeká na závěr svíčky),
    c) šance na FTMO bez výhody pro každou strategii (průměr 0), d) zkouška dopředu 9–11/2026 u Legionu."""
    global X_
    X_ = data(); V = {j: verze(j) for j in OTISK}; pr = ["Legion", "Sovereign", "Reaper", "Blackout", "Havoc", "Onslaught", "Bastion"]; [spust(X_, j, V[j][0]) for j in ("Sovereign", "Eclipse")]
    ukoly = [(j, v[i:i + 60], c) for c in (False, True) for j, v in V.items() if not c or j in pr for i in range(0, len(v), 60)]; G = {}
    with mp.get_context("fork").Pool(4) as pool:
        for j, c, r in pool.imap_unordered(_strop, ukoly): G.setdefault((j, c), []).extend(r)
    o = {}; T = pd.read_csv(K / "vysledky/n20_dny.csv", index_col=0, parse_dates=True); B = json.loads((K / "vysledky/n20_vsech.json").read_text()); W = json.loads((K / "vysledky/n20_otisk.json").read_text())["nejblizsi"]
    for j in OTISK:
        r = G[j, False]; bl = [q for q in r if q[0] <= 3]; h = o[j] = dict(verzi=len(r), jeho_pf=OTISK[j][4], nejlepsi_pf_ze_vsech=max(q[1] for q in r if q[2] >= 300), nejlepsi_pf_s_podobnym_otiskem=max((q[1] for q in bl), default=None), verzi_s_podobnym_otiskem=len(bl))
        if j in pr: q = sorted(G[j, True])[:10]; h["s_chybou_vstupu"] = dict(pf=q[0][1], pf_stred_10=round(float(np.median([z[1] for z in q])), 2), obchodu=q[0][2], uspesnost=q[0][3], vzdalenost=round(q[0][0], 2))
        t = spust(X_, j, W[j][0][4]); _, w = denne(X_, t, np.full(len(X_["D"]), FTMO)); d = T[j]["2020":]; w = w["2020":]; m = d.mean(); h["ftmo_bez_vyhody_pct"] = Z.sance((d - m).values, np.minimum(w - m, d - m).values)
        if j == "Legion": k = np.asarray(X_["D"][t[:, 0].astype(int)] >= "2026-09-01"); x = (t[k, 3] - JEHO) / t[k, 2]; h["dopredu_9_11_2026"] = dict(obchodu=int(k.sum()), uspesnost=round(float((x > 0).mean()), 3), pf=pf(x))
        print(j, h)
    B["dodatek"] = o; (K / "vysledky/n20_vsech.json").write_text(json.dumps(B, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    {"otisk": otisk, "test": test, "dodatek": dodatek}[sys.argv[1]]() if sys.argv[1:] else print(__doc__)
