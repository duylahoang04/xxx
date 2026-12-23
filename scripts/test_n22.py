"""N22: „CLC“ z TikToku @tradingelder (Duy 23. 12. 2026 16:08): kontext, místo, potvrzení na hranicích včerejší value area. Prereg docs/test-n22-prereg.md.
Skutečný order flow (footprint, heatmapa) pro S&P a Nasdaq nemáme, potvrzení je odhad z minutových svíček. Na BTC ho měříme ze skutečných nákupů a prodejů.
  python3 scripts/test_n22.py sucho  -> zamíchané minuty bez výhody: hledá chyby v kódu, nic neříká o strategii
  python3 scripts/test_n22.py test   -> jeden běh na ES a NQ, jen se zamčenou předregistrací -> vysledky/n22.json, n22_dny.csv
  python3 scripts/test_n22.py btc    -> popis: pomáhá skutečný poměr kupujících a prodávajících?"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_s42 as Z  # noqa: E402
from test_s26 import profil  # noqa: E402
P = "docs/test-n22-prereg.md"; RTH = 930; ZAKLAD = (5, .25, 60); sh = Z.sh
TRHY = {"es_1m": dict(do="2025-11-30", bp=1.10 / 6900, zony=("OOS",)), "nq_1m": dict(do="2026-11-30", bp=1.95 / 25000, zony=("OOS", "HOLDOUT"))}


@njit
def obchod(o, h, l, j, T, e, sl):
    """Long od otevření svíčky j: půlka na 1R a stop na vstup, zbytek na 2R, konec na otevření T. V jedné svíčce má přednost stop. Vrací R a svíčku konce."""
    r = e - sl; pul = False
    for q in range(j, T):
        if l[q] <= sl: x = min(o[q], sl) if q > j else sl; return (.5 + .5 * (x - e) / r if pul else (x - e) / r), q
        if not pul and h[q] >= e + r:
            pul = True; sl = e
            if h[q] >= e + 2 * r and l[q] > e: return 1.5, q
            if l[q] <= e: return .5, q
        elif pul and h[q] >= e + 2 * r: return 1.5, q
    x = (o[T] - e) / r; return (.5 + .5 * x if pul else x), T


@njit
def uroven(o, h, l, c, dl, P_, W, b, hloubka, okno, SIG, T, tick, naslepo):
    """Jedna hranice jako podpora (long). Cena přijde shora, dotkne se, prodávající tlačí, minimum drží a svíčka b minut zavře nad předchozí svíčkou s převahou nákupů.
    Vrací (vstup, stop, svíčka vstupu, R, svíčka konce); svíčka vstupu 0 = bez obchodu."""
    nad = o[0] > P_; t = -1; dno = 1e18; prod = False
    for k in range(SIG // b):
        a, z = k * b, (k + 1) * b; H = h[a:z].max(); L = l[a:z].min(); C = c[z - 1]; D = dl[a:z].sum()
        if t < 0:
            if nad and L <= P_:
                t = k; dno = L; prod = D < 0
                if naslepo:
                    e = o[z]; sl = P_ - hloubka * W
                    if e <= sl: return 0., 0., 0, 0., 0
                    R, q = obchod(o, h, l, z, T, e, sl); return e, sl, z, R, q
            nad = nad or C > P_
        else:
            if (k - t) * b > okno or P_ - min(dno, L) > hloubka * W: return 0., 0., 0, 0., 0
            if L > dno and prod and D > 0 and C > P_ and C > h[a - b:a].max():
                e = o[z]; sl = dno - tick
                if e <= sl: return 0., 0., 0, 0., 0
                R, q = obchod(o, h, l, z, T, e, sl); return e, sl, z, R, q
            dno = min(dno, L); prod = prod or D < 0
    return 0., 0., 0, 0., 0


def data(trh, od, do):
    """Seance 18:00–17:00 NY po minutách; jen celé dny s jedním kontraktem, stejným jako předchozí seance."""
    x = Z.nacti(trh, od, do); loc = x.index.tz_localize(None); S = (loc + pd.Timedelta(hours=6)).normalize(); D = pd.DatetimeIndex(np.unique(S)); i = np.searchsorted(D.values, S.values); m = np.asarray((loc.hour * 60 + loc.minute + 360) % 1440); r = m < 1380
    M = np.full((5, len(D), 1380), np.nan)
    for k, s in enumerate("ohlcv"): M[k, i[r], m[r]] = x[s].values[r]
    g = x.groupby(i).kon; jeden = (g.nunique() == 1).values; kon = g.first().values; c = pd.DataFrame(M[3].T).ffill().values.T; f = np.isfinite(M[0]); cely = (f[:, RTH:RTH + 390].sum(1) >= 380) & (f[:, :RTH].sum(1) > 300) & f[:, RTH] & jeden & (D.dayofweek < 5)
    for k in range(4): M[k] = np.where(np.isfinite(M[k]), M[k], c)
    M[4] = np.nan_to_num(M[4]); return D, M, cely, kon


def dny(trh, od, do):
    """Pro každý den: hranice včerejška, kontext z noci a svíčky dne."""
    D, M, cely, kon = data(trh, od, do); V = []
    for i in range(1, len(D)):
        if D[i] < pd.Timestamp(od) or not (cely[i] and cely[i - 1]) or kon[i] != kon[i - 1] or (D[i] - D[i - 1]).days > 5: continue
        R = slice(RTH, RTH + 390); p = profil(*(M[k, i - 1, R] for k in (1, 2, 3, 4))); j = M[4, i, :RTH] > 0; n = profil(*(M[k, i, :RTH][j] for k in (1, 2, 3, 4)))
        if p and n: V.append((D[i], p, n) + tuple(np.ascontiguousarray(M[k, i, R]) for k in range(5)))
    return V


def odhad(o, h, l, c, v):
    """Odhad převahy nákupů: objem krát podíl těla svíčky na jejím rozpětí."""
    return v * (c - o) / np.where(h > l, h - l, np.inf)


def urovne(p, n):
    """Kontext → (směr, hranice, název). Noc nad včerejší value area = jen nákupy, pod ní = jen prodeje, uvnitř = obrat na krajích."""
    vah, val, poc = p; stred = (n[0] + n[1]) / 2
    if n[2] > vah and stred > vah: return [(1, vah, "VAH v růstu"), (1, poc, "POC v růstu")]
    if n[2] < val and stred < val: return [(-1, val, "VAL v poklesu"), (-1, poc, "POC v poklesu")]
    return [(1, val, "VAL v klidu"), (-1, vah, "VAH v klidu")]


def beh(V, b=5, hloubka=.25, okno=60, SIG=330, T=385, tick=.25, naslepo=False, delta=None):
    """Obchody: den, směr, místo, R hrubě, riziko v % ceny, délka."""
    O = []
    for z in V:
        D, p, n, o, h, l, c, v = z[:8]; d = odhad(o, h, l, c, v) if delta is None else z[8]
        for s, u, jm in urovne(p, n):
            a = (o, h, l, c, d) if s > 0 else (-o, -l, -h, -c, -d); e, sl, j, R, q = uroven(*a, s * u, p[0] - p[1], b, hloubka, okno, SIG, T, tick, naslepo)
            if j: O.append((D, s, jm, R, (e - sl) / abs(e), q - j))
    return pd.DataFrame(O, columns=["den", "smer", "misto", "R", "riziko", "delka"])


def serie(O, D, bp, nas=1.): return (O.R - nas * bp / O.riziko).groupby(O.den).sum().reindex(D).fillna(0)


def popis(O, D, bp, let):
    x = O.R - bp / O.riziko; d = x.groupby(O.den).sum()
    return dict(obchodu_rocne=round(len(O) / let, 1), uspesnost_pct=round(float((x > 0).mean() * 100), 1), R_hrube=round(float(O.R.mean()), 3), R_ciste=round(float(x.mean()), 3), naklad_R=round(float((bp / O.riziko).mean()), 3), pf=round(float(x[x > 0].sum() / -x[x < 0].sum()), 2), dnu_v_plusu_pct=round(float((d > 0).mean() * 100), 1),
                riziko_bp_median=round(float(O.riziko.median() * 1e4), 1), t_hrube=round(float(O.R.mean() / O.R.std() * len(O) ** .5), 2), sharpe=sh(serie(O, D, bp)), sharpe_2x=sh(serie(O, D, bp, 2.)), sharpe_bez_nakladu=sh(serie(O, D, 0.)))


def vyhodnot(trh, V, zapis=True):
    q = TRHY[trh]; bp = q["bp"]; D = pd.DatetimeIndex([v[0] for v in V]); O = beh(V, *ZAKLAD); B = beh(V, *ZAKLAD, naslepo=True); d = serie(O, D, bp); o = {}; OB = {"2010-18": slice("2010", "2018"), "2019+": slice("2019", "2026"), "2023+": slice("2023", "2026")}
    cast = lambda X, j: X[(X.den >= j.start) & (X.den < str(int(j.stop) + 1))]
    for k, j in OB.items(): x = d[j]; let = len(x) / 252; o[k] = popis(cast(O, j), x.index, bp, let); o[k + " naslepo"] = popis(cast(B, j), x.index, bp, let)
    o["mista"] = {k: {m: [len(g), round(float((g.R - bp / g.riziko).mean()), 3)] for m, g in cast(O, OB[k]).groupby("misto")} for k in ("2010-18", "2019+")}
    G = [serie(beh(V, b, hl, ok), D, bp) for b, hl, ok in itertools.product((3, 5, 10), (.15, .25, .35), (30, 60, 90))]; o["okoli"] = {k: [round(float(f([sh(g[j]) for g in G])), 2) for f in (np.median, min, max)] for k, j in OB.items()}
    s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); s = pd.concat([s.abp[:"2019"], s.a["2020":]]); I = D.intersection(s.index); a, x = s[I], d[I]; nor = lambda y: y / y.std(); m = (nor(a) + nor(x)) / 2; f = lambda y: y.mean() / y.std() * 252 ** .5
    n = len(I); rng = np.random.default_rng(22); bl = [((rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n]) % n for _ in range(3000)]; pp = np.array([f(m.values[i]) - f(a.values[i]) for i in bl]); o["s14f"] = dict(korelace=round(float(a.corr(x)), 2), p=round(float((pp <= 0).mean()), 3), prinos={k: round(sh(m[OB[k]]) - sh(a[OB[k]]), 2) for k in ("2010-18", "2019+")})
    g = SD.zapis("N22", trh, "OOS", P, d["2019":"2025-11-30"]) if zapis else dict(n=0, sharpe=0, latka_nahody=0, dsr=0., verdikt="sucho"); o["strazce"] = {k: g[k] for k in ("n", "sharpe", "latka_nahody", "dsr", "verdikt")}; o["roky_R"] = {int(k): round(float(z), 1) for k, z in d.groupby(D.year).sum().items()}; o["dnu"] = len(D)
    o["latka"] = [bool(z) for z in (o["2010-18"]["sharpe"] >= .5, o["2019+"]["sharpe"] >= .5 and o["2019+"]["sharpe_2x"] >= .3, min(o["s14f"]["prinos"].values()) >= .1 and o["s14f"]["p"] < .1, o["okoli"]["2010-18"][0] >= .5 and o["okoli"]["2019+"][0] >= .5, g["dsr"] >= .95)]
    return o, d


def test():
    SD.zamek(P); o = {}; R = {}
    for t, q in TRHY.items(): [SD.otevri(t, z, P, "N22") for z in q["zony"]]
    SD.navrh("N22", 2, "popisně nákup naslepo při dotyku na ES a NQ")
    for t, q in TRHY.items(): o[t], R[t] = vyhodnot(t, dny(t, "2010-06-07", q["do"]))
    pd.concat(R, axis=1).round(4).to_csv(K / "vysledky/n22_dny.csv"); (K / "vysledky/n22.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


def sucho():
    """ES 2016–2018: minuty uvnitř dne v náhodném pořadí, se znaménkem hozeným mincí. Hrubý výsledek musí být kolem nuly."""
    V = dny("es_1m", "2014-01-01", "2018-12-31"); rng = np.random.default_rng(5); W = []
    for z in V:
        o, h, l, c, v = z[3:]; i = rng.permutation(390); s = rng.choice([-1., 1.], 390); a = np.log(c / o)[i] * s; hh = np.log(h / np.maximum(o, c))[i]; ll = np.log(l / np.minimum(o, c))[i]; hh, ll = np.where(s > 0, hh, -ll), np.where(s > 0, ll, -hh)
        cc = np.log(o[0]) + np.cumsum(a); oo = np.r_[np.log(o[0]), cc[:-1]]; W.append(z[:3] + tuple(np.exp(y) for y in (oo, np.maximum(oo, cc) + hh, np.minimum(oo, cc) + ll, cc)) + (v[i],))
    for k, b in (("potvrzení", False), ("naslepo", True)): O = beh(W, *ZAKLAD, naslepo=b); print(k, len(O), "obchodů za", len(W), "dnů, hrubě R", round(O.R.mean(), 3), "t", round(O.R.mean() / O.R.std() * len(O) ** .5, 2), "medián rizika bp", round(O.riziko.median() * 1e4, 1), O.misto.value_counts().to_dict())


def btc():
    """BTC 5 min se skutečným objemem kupujících (Binance), stejné hodiny jako akcie: naslepo, odhad ze svíček, skutečný order flow."""
    x = pd.read_parquet("/mnt/project-files/data/krypto/5m_BTC.parquet").set_index("t").tz_convert(Z.NY); x = x[~x.index.duplicated()]; m = np.asarray(x.index.hour * 60 + x.index.minute); den = x.index.tz_localize(None).normalize(); V = []; g = {d: y for d, y in x.assign(m=m).groupby(den)}
    for d in g:
        w = d - pd.Timedelta(days=3 if d.dayofweek == 0 else 1)
        if d.dayofweek > 4 or w not in g: continue
        a, t = g[w], g[d]; r = a[(a.m >= 570) & (a.m < 960)]; n = x[(x.index >= r.index[-1] + pd.Timedelta(minutes=5)) & (x.index < t.index[0].normalize() + pd.Timedelta(minutes=0) + pd.Timedelta(hours=9, minutes=30))] if len(r) == 78 else r[:0]; q = t[(t.m >= 570) & (t.m < 960)]
        if len(r) != 78 or len(q) != 78 or len(n) < 150: continue
        pr = lambda y: profil(*(y[k].values for k in ("h", "l", "c", "v"))); V.append((d, pr(r), pr(n)) + tuple(q[k].values.astype(float) for k in ("o", "h", "l", "c", "v")) + ((2 * q.tb - q.v).values.astype(float),))
    o = {}
    for k, a in (("naslepo", dict(naslepo=True)), ("odhad ze svíček", {}), ("skutečné nákupy a prodeje", dict(delta=1))): O = beh(V, 1, .25, 12, 66, 77, .1, **a); D = pd.DatetimeIndex([v[0] for v in V]); o[k] = popis(O, D, 4e-4, len(D) / 252)
    dd = np.array([np.corrcoef(odhad(*v[3:8]), v[8])[0, 1] for v in V]); o["shoda odhadu se skutečností"] = dict(korelace_median=round(float(np.median(dd)), 2), stejne_znamenko_pct=round(float(np.mean([np.mean(np.sign(odhad(*v[3:8])) == np.sign(v[8])) for v in V]) * 100), 1)); o["dnu"] = len(V)
    p = K / "vysledky/n22.json"; j = json.loads(p.read_text()); j["btc"] = o; p.write_text(json.dumps(j, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]; globals()[a[0]]() if a in (["sucho"], ["test"], ["btc"]) else print(__doc__)
