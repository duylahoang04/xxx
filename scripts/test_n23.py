"""N23: „Twin Continuation“ z TikToku @matfinaps (Duy 23. 12. 2026 18:28): průlom swingu + ranní momentum na NQ. Prereg docs/test-n23-prereg.md.
Pravidla jsou přepsaná z kódu a obchodů ve videu. Časy jsou Chicago (CT), minuta = začátek svíčky (autor značí konec, jeho 9:01 = naše 9:00).
  python3 scripts/test_n23.py autor  -> sedí na 13 obchodů z videa a jak se liší souhrn 2018–10/2026 od jeho tabulky (bez nákladů, jako u něj)
  python3 scripts/test_n23.py sucho  -> zamíchané minuty bez výhody: hledá chyby v kódu, nic neříká o strategii
  python3 scripts/test_n23.py test   -> jeden běh, jen se zamčenou předregistrací -> vysledky/n23.json, n23_dny.csv
  python3 scripts/test_n23.py trhy   -> popis: stejný průlom swingu beze změny na S&P, Dow a Russellu (docs/test-n23-trhy-prereg.md)"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD  # noqa: E402
P = "docs/test-n23-prereg.md"; NQ = "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"; BP = 1.95 / 25000; CIL, STOP_BO, KON_MO, KON_BO = 2., 8., 890, 944
JINE = {"es_1m": "/mnt/project-files/data/s14b/es_1m_bez_holdoutu.parquet", "ym_1m": "/mnt/project-files/data/s24/ym_1m.parquet", "rty_1m": "/mnt/project-files/data/s24/rty_1m.parquet"}
ZAKLAD = (78, "pct", .0025, 1020); OKOLI = list(itertools.product((60, 69, 78), ("pct", "sum"), (.0025, .005), (1020, 1080)))
OB = {"2010-17": slice("2010", "2017"), "2018+": slice("2018", "2026"), "2023+": slice("2023", "2026")}
AUTOR = [("MO", 1, "09-21 09:01", 30416.5, 30823), ("MO", -1, "09-23 09:11", 30769, 30770), ("BO", -1, "09-28 09:48", 30370, 30551), ("BO", 1, "10-01 00:05", 30999.5, 31070.25), ("BO", 1, "10-02 07:56", 31151.5, 31251), ("BO", 1, "10-05 12:26", 31282.5, 31337), ("BO", -1, "10-08 05:31", 31143, 31063),
         ("BO", -1, "10-12 19:07", 30792, 30740), ("BO", -1, "10-14 07:36", 30591.25, 30511.75), ("MO", -1, "10-16 09:01", 29838.25, 29913.25), ("BO", -1, "10-16 11:03", 29622.5, 29459.5), ("BO", 1, "10-20 19:29", 29983.5, 30101.25), ("BO", -1, "10-22 09:27", 29391.75, 29267.75)]
sh = lambda x: round(float(x.mean() / x.std() * 252 ** .5), 2) if x.std() > 0 else 0.


@njit
def pivoty(H, S):
    """Poslední potvrzený vrchol: svíčka vyšší než S svíček před ní i S svíček po ní. Znám až po S dalších svíčkách."""
    out = np.full(len(H), np.nan); posl = np.nan
    for i in range(2 * S, len(H)):
        k = i - S
        if H[k - S:k].max() <= H[k] and H[k + 1:i + 1].max() < H[k]: posl = H[k]
        out[i] = posl
    return out


@njit
def beh(o, h, l, c, m, nova, sig, lh, ll, at, od, stop_mo, bo=True, mo=True, kon=900, cil=CIL, stop_bo=STOP_BO):
    """Jedna pozice naráz. sig: ranní signál známý na začátku minuty (vstup na otevření). lh, ll, at: hladiny a ATR z poslední uzavřené 15min svíčky.
    Hladina platí jednou; dotyk během jiné pozice ji taky spotřebuje. V minutě vstupu na hladině se stop neřeší (je daleko), jinak má stop přednost.
    Vrací (vstup, výstup, směr, 1 = momentum, cena vstupu, cena výstupu)."""
    R = []; s = 0; typ = 0; e = t = z = 0.; i = 0; uh = ul = np.nan; dnes = False
    for k in range(1, len(o)):
        if nova[k]: dnes = False
        if s:
            if typ and m[k] == KON_MO: R.append((i, k, s, typ, e, o[k])); s = 0
            elif nova[k]: R.append((i, k - 1, s, typ, e, c[k - 1])); s = 0
        ted = False; okno = m[k] >= od or m[k] < kon; volno = s == 0
        if not volno and okno:
            if h[k] >= lh[k]: uh = lh[k]
            if l[k] <= ll[k]: ul = ll[k]
        if volno:
            if mo and sig[k] and not dnes: s = int(sig[k]); typ = 1; e = o[k]; i = k; t = e + s * 1e9; z = e * (1 - s * stop_mo); dnes = True
            elif bo and okno and at[k] == at[k]:
                a, b = lh[k], ll[k]
                if c[k - 1] < a <= h[k] and a != uh: s = 1; e = max(a, o[k]); uh = a
                elif c[k - 1] > b >= l[k] and b != ul: s = -1; e = min(b, o[k]); ul = b
                if s: typ = 0; i = k; t = e + s * cil * at[k]; z = e - s * stop_bo * at[k]; ted = True
        if not s: continue
        if not ted and (l[k] <= z if s > 0 else h[k] >= z): R.append((i, k, s, typ, e, z if i == k else (min(z, o[k]) if s > 0 else max(z, o[k])))); s = 0
        elif h[k] >= t if s > 0 else l[k] <= t: R.append((i, k, s, typ, e, t if ted else (max(t, o[k]) if s > 0 else min(t, o[k])))); s = 0
        elif not typ and not ted and m[k] == KON_BO: R.append((i, k, s, typ, e, c[k])); s = 0
    return R


def nacti(od="2010-06-01"):
    x = pd.read_parquet(NQ, columns=["o", "h", "l", "c", "c_raw"], filters=[("ts_event", ">=", pd.Timestamp(od, tz="UTC"))]); x.index = x.index.tz_convert("America/Chicago"); return x


class Data:
    """Minuty, seance 17:00–16:00 CT, 15min hladiny a ranní signály."""
    def __init__(s, x):
        s.x = x; s.a = tuple(x[k].values.astype(float) for k in "ohlc"); s.m = np.asarray(x.index.hour * 60 + x.index.minute); loc = x.index.tz_localize(None); s.ses = (loc + pd.Timedelta(hours=7)).normalize(); s.nova = np.r_[False, s.ses[1:] != s.ses[:-1]]
        kl = s.ses.values.astype("datetime64[D]").astype(np.int64) * 2000 + ((s.m - 1020) % 1440) // 15; z = np.r_[True, kl[1:] != kl[:-1]]; zm = np.flatnonzero(z); s.i = np.cumsum(z) - 2
        s.H = np.maximum.reduceat(s.a[1], zm); s.L = np.minimum.reduceat(s.a[2], zm); C = s.a[3][np.r_[zm[1:], len(kl)] - 1]; pc = np.r_[C[0], C[:-1]]; s.at = s.nam(pd.Series(np.maximum(s.H, pc) - np.minimum(s.L, pc)).ewm(alpha=1 / 14, adjust=False).mean().values); s.hl = {}
        r = (s.m >= 510) & (s.m < 900); g = x[r].groupby(loc.normalize()[r]); s.D = pd.DataFrame(dict(o=g.o.first(), c=g.c.last(), n=g.o.size())); s.D = s.D[s.D.n >= 120]; s.den = loc.normalize(); s.vol = s.D.c.pct_change().rolling(20).std().shift()
    def nam(s, a): return np.where(s.i >= 0, a[np.maximum(s.i, 0)], np.nan)
    def hladiny(s, S):
        if S not in s.hl: s.hl[S] = (s.nam(pivoty(s.H, S)), s.nam(-pivoty(-s.L, S)))
        return s.hl[S]
    def ranni(s, druh):
        """9:00–9:30 CT po 10 minutách: cena za max(otevření, včerejší závěr) nebo pod min(…) o práh. pct = 0,6 % (do 9:20), sum = 1,5× průměrný pohyb od otevření za 60 dnů (do 9:30)."""
        out = np.zeros(len(s.m)); U = np.maximum(s.D.o, s.D.c.shift()); W = np.minimum(s.D.o, s.D.c.shift())
        for t in range(540, 561 if druh == "pct" else 571, 10):
            j = s.m == t - 1; p = pd.Series(s.a[3][j], s.den[j]).reindex(s.D.index); q = .006 if druh == "pct" else 1.5 * (p / s.D.o - 1).abs().rolling(60).mean().shift(); z = (p / U - 1 > q).astype(int) - (1 - p / W > q).astype(int); v = np.flatnonzero(s.m == t); out[v] = z.reindex(s.den[v]).fillna(0).values
        return out
    def obchody(s, S, druh, stop, od, bo=True, mo=True):
        T = pd.DataFrame(beh(*s.a, s.m, s.nova, s.ranni(druh), *s.hladiny(S), s.at, od, stop, bo, mo), columns=["i", "j", "smer", "mo", "e", "x"]); T["t"] = s.x.index[T.i]; T["den"] = s.ses[T.i]; T["r"] = T.smer * (T.x / T.e - 1); T["body"] = T.smer * (T.x - T.e) * (s.x.c_raw.values / s.a[3])[T.i]; return T
    def serie(s, T, nas=1., vaha=True):
        """Denní výnos: součet obchodů po nákladech, velikost podle volatility posledních 20 dnů (cíl 1 % denně)."""
        d = (T.r - nas * BP).groupby(T.den).sum().reindex(s.D.index).fillna(0); return (d * .01 / s.vol).fillna(0) if vaha else d


def popis(X, T, j):
    T = T[(T.den >= j.start) & (T.den < str(int(j.stop) + 1))]; x = T.r - BP; f = lambda n: sh(X.serie(T, n)[j]); d = X.serie(T)[j]; k = d.cumsum()
    return dict(obchodu_rocne=round(len(T) / len(d) * 252, 1), uspesnost_pct=round(float((x > 0).mean() * 100), 1), hrube_bp=round(float(T.r.mean() * 1e4), 2), ciste_bp=round(float(x.mean() * 1e4), 2), pf=round(float(x[x > 0].sum() / -x[x < 0].sum()), 2), t=round(float(x.mean() / x.std() * len(x) ** .5), 2), sharpe=f(1.), sharpe_2x=f(2.), sharpe_bez_nakladu=f(0.), propad_pct=round(float((k - k.cummax()).min() * 100), 1), rocne_pct=round(float(d.mean() * 25200), 1))


def test():
    SD.zamek(P); [SD.otevri("nq_1m", z, P, "N23") for z in ("OOS", "HOLDOUT")]; SD.navrh("N23", len(OKOLI) + 1, "24 nastavení okolí a obě části zvlášť (základ je v okolí)"); X = Data(nacti()); o = {}; T = X.obchody(*ZAKLAD); C = {"celek": T, "jen průlom swingu": X.obchody(*ZAKLAD, mo=False), "jen ranní momentum": X.obchody(*ZAKLAD, bo=False)}
    for n, z in C.items(): o[n] = {k: popis(X, z, j) for k, j in OB.items()}
    d = X.serie(T); d = d[d.index >= X.vol.first_valid_index()]; o["roky_pct"] = {int(k): round(float(z) * 100, 1) for k, z in d.groupby(d.index.year).sum().items()}; q = T.assign(cisty=(T.body - 1.95) * 20); o["usd_1_kontrakt"] = {int(k): [len(g), int(g.body.sum() * 20), int(g.cisty.sum())] for k, g in q.groupby(q.den.dt.year)}
    po = T[T.t >= pd.Timestamp("2026-10-26", tz="America/Chicago")]; o["po_zverejneni"] = dict(obchodu=len(po), soucet_pct=round(float((po.r - BP).sum() * 100), 2))
    G = {z: X.serie(X.obchody(*z)) for z in OKOLI}; o["okoli"] = {k: [round(float(f([sh(g[j]) for g in G.values()])), 2) for f in (np.median, min, max)] for k, j in OB.items()}; o["okoli_vse"] = {str(z): [sh(g[j]) for j in OB.values()] for z, g in G.items()}
    s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); s = pd.concat([s.abp[:"2019"], s.a["2020":]]); I = d.index.intersection(s.index); a, x = s[I], d[I]; m = (a / a.std() + x / x.std()) / 2; f = lambda y: y.mean() / y.std() * 252 ** .5
    n = len(I); rng = np.random.default_rng(23); bl = [((rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n]) % n for _ in range(3000)]; pp = np.array([f(m.values[i]) - f(a.values[i]) for i in bl])
    o["s14f"] = dict(korelace=round(float(a.corr(x)), 2), korelace_jen_momentum=round(float(a.corr(X.serie(C["jen ranní momentum"])[I])), 2), p=round(float((pp <= 0).mean()), 3), s14f={k: sh(a[OB[k]]) for k in ("2010-17", "2018+")}, prinos={k: round(sh(m[OB[k]]) - sh(a[OB[k]]), 2) for k in ("2010-17", "2018+")})
    g = SD.zapis("N23", "nq_1m", "OOS", P, d["2019":"2025-11-30"]); o["strazce"] = {k: g[k] for k in ("n", "sharpe", "latka_nahody", "dsr", "verdikt")}; o["dnu"] = len(d); z = o["celek"]
    o["latka"] = [bool(b) for b in (z["2010-17"]["sharpe"] >= .5, z["2018+"]["sharpe"] >= .5 and z["2018+"]["sharpe_2x"] >= .3, min(o["s14f"]["prinos"].values()) >= .1 and o["s14f"]["p"] < .1, o["okoli"]["2010-17"][0] >= .5 and o["okoli"]["2018+"][0] >= .5, g["dsr"] >= .95)]
    pd.DataFrame(dict(celek=d, prulom=X.serie(C["jen průlom swingu"])[d.index], momentum=X.serie(C["jen ranní momentum"])[d.index])).round(6).to_csv(K / "vysledky/n23_dny.csv"); (K / "vysledky/n23.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps({k: v for k, v in o.items() if k != "okoli_vse"}, ensure_ascii=False, indent=1))


def nacti_jiny(soubor):
    """Jiný index: při změně kontraktu se starší ceny vynásobí tak, aby na sebe navázaly (jako u NQ)."""
    x = pd.read_parquet(soubor); x = x if "ts_event" not in x else x.set_index("ts_event"); x = x[~x.index.duplicated()].sort_index()[:"2025-11-30"]; x.index = x.index.tz_convert("America/Chicago"); x = x.rename(columns=dict(open="o", high="h", low="l", close="c")); x["c_raw"] = x.c; k = np.flatnonzero(np.diff(x.instrument_id.values)) + 1; f = np.ones(len(x))
    for i in k: f[:i] *= x.o.values[i] / x.c_raw.values[i - 1]
    for z in "ohlc": x[z] = x[z] * f
    return x


def trhy():
    P2 = "docs/test-n23-trhy-prereg.md"; SD.zamek(P2); [SD.otevri(t, "OOS", P2, "N23T") for t in JINE]; SD.navrh("N23T", 3, "stejný průlom swingu na ES, YM a RTY, popis"); o = {}
    for t, f in JINE.items():
        X = Data(nacti_jiny(f)); T = X.obchody(*ZAKLAD, mo=False); o[t] = {}
        for k, j in {"2010-17": slice("2010", "2017"), "2018-11/2025": slice("2018", "2025")}.items():
            r = T.r[(T.den >= j.start) & (T.den < str(int(j.stop) + 1))]
            if len(r) > 200: o[t][k] = dict(obchodu=len(r), uspesnost_pct=round(float((r > 0).mean() * 100), 1), hrube_bp=round(float(r.mean() * 1e4), 2), t_hrube=round(float(r.mean() / r.std() * len(r) ** .5), 2), sharpe_bez_nakladu=sh(X.serie(T, 0.)[j]))
    p = K / "vysledky/n23.json"; q = json.loads(p.read_text()); q["jine_trhy_prulom"] = o; p.write_text(json.dumps(q, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


def autor():
    X = Data(nacti("2017-06-01"))
    for v in (ZAKLAD, (78, "sum", .0025, 1020), (69, "pct", .0025, 1080), (60, "pct", .0025, 1020)):
        T = X.obchody(*v); T = T[(T.t >= pd.Timestamp("2018-01-02", tz="America/Chicago")) & (T.t < pd.Timestamp("2026-10-23 17:00", tz="America/Chicago"))]; w = T[T.t >= pd.Timestamp("2026-09-21", tz="America/Chicago")]; my = {(int(a.mo), a.smer, f"{a.t + pd.Timedelta(minutes=1):%m-%d %H:%M}"): (a.e, a.x) for a in w.itertuples()}; je = {(int(a == "MO"), s, t): (e, x) for a, s, t, e, x in AUTOR}; ok = [k for k in je if k in my]; od = max(abs(my[k][i] - je[k][i]) for k in ok for i in (0, 1)); u = T.body * 20
        print(v, "shoda na minutu a směr", len(ok), "ze 13, cena nejvýš o", round(od, 2), "bodu jinak, navíc", len(my) - len(ok), "|", len(T), "obchodů (autor 1078), long", int((T.smer > 0).sum()), "(587), zisk", int(u.sum()), "USD (386075), úspěšnost", round(float((u > 0).mean() * 100), 1), "(68.7), průměrný zisk a ztráta", round(u[u > 0].mean()), round(u[u <= 0].mean()), "(1226, -1550)")


def sucho():
    """2018–2020: minuty každé seance v náhodném pořadí a s náhodným znaménkem. Hrubý výsledek musí být kolem nuly."""
    x = nacti("2018-01-01")[:"2020-12-31"]; o, h, l, c = (np.log(x[k].values) for k in "ohlc"); pc = np.r_[o[0], c[:-1]]; dc = c - pc; hh = np.maximum(h, pc) - np.maximum(pc, c); ll = np.minimum(l, pc) - np.minimum(pc, c); ses = ((x.index.tz_localize(None) + pd.Timedelta(hours=7)).normalize()).values; V = []
    for seed in range(12):
        rng = np.random.default_rng(seed); i = np.lexsort((rng.random(len(x)), ses)); s = rng.choice([-1., 1.], len(x)); d = dc[i] * s; a, b = np.where(s > 0, hh[i], -ll[i]), np.where(s > 0, ll[i], -hh[i]); C = o[0] + np.cumsum(d); O = np.r_[o[0], C[:-1]]
        y = pd.DataFrame(np.exp(np.c_[O, np.maximum(O, C) + a, np.minimum(O, C) + b, C]), x.index, list("ohlc")).assign(c_raw=np.exp(C)); T = Data(y).obchody(*ZAKLAD); V.append([T.r[T.mo == k].mean() * 1e4 for k in (0, 1)] + [(T.mo == k).sum() for k in (0, 1)])
    V = np.array(V); print("průlom a momentum, hrubě bp na obchod:", V[:, :2].mean(0).round(2), "±", (V[:, :2].std(0) / 12 ** .5).round(2), "obchodů na losování", V[:, 2:].mean(0).round())


if __name__ == "__main__":
    a = sys.argv[1:]; globals()[a[0]]() if a in (["autor"], ["sucho"], ["test"], ["trhy"]) else print(__doc__)
