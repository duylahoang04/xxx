"""SV1 část A+B: denní strategie z videa Quantified Strategies na amerických indexech. Prereg docs/strategie-sv1-videa-prereg.md.
Použití: python3 scripts/test_sv1_videa.py vyber | test   (vyber = jen 1993–2009; test = jednou 2010–11/2026)
Data: Yahoo denní JSON v adresáři SV1_DATA (y_%5EGSPC.json …), do repa se neukládají."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; V = K / "vysledky"; D = Path(os.environ["SV1_DATA"])
TR = {"US500": ("%5EGSPC", 1.4, 2.47), "US100": ("%5ENDX", 1.1, 2.57), "US30": ("%5EDJI", 1.0, 2.53), "US2000": ("%5ERUT", 4.5, 1.92)}  # náklad tam i zpět bp, swap bp/kalendářní noc
KON = "2026-11-30"

def nacti(k):
    r = json.load(open(D / f"y_{k}.json"))["chart"]["result"][0]; q = r["indicators"]["quote"][0]
    i = pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").normalize().tz_localize(None)
    d = pd.DataFrame({x: q[x] for x in ("open", "high", "low", "close", "volume")}, index=i).dropna(subset=["close", "high", "low"])
    return d[~d.index.duplicated()][:KON]

def rsi2(c):
    x = c.diff(); u = x.clip(lower=0).ewm(alpha=.5, adjust=False).mean(); l = (-x).clip(lower=0).ewm(alpha=.5, adjust=False).mean()
    return 100 * u / (u + l)

def drzeni(vstup, vystup, maxd=10):
    """1 = pozice držená PO zavření dne t. Výstup na zavření má přednost; nový vstup týž den ne."""
    v, o = vstup.values, vystup.values; p = np.zeros(len(v)); drz = 0
    for t in range(len(v)):
        if drz:
            if o[t] or drz >= maxd: drz = 0
            else: drz += 1
        elif v[t]: drz = 1
        p[t] = drz > 0
    return pd.Series(p, vstup.index)

def signaly(d):
    c, h, l = d.close, d.high, d.low; ven = c > h.shift(1)
    a2 = c < h.rolling(5).max() - 2.5 * (h - l).rolling(5).mean()
    tp = (h + l + c) / 3; mf = tp * d.volume.replace(0, np.nan).ffill(); s = tp.diff()
    pp = mf.where(s > 0, 0).rolling(2).sum(); nn = mf.where(s < 0, 0).rolling(2).sum(); mfi = 100 * pp / (pp + nn)
    ibs = (c - l) / (h - l).replace(0, np.nan)
    w = c.resample("W-FRI").last().dropna(); rw = rsi2(w)
    # poslední obchodní den týdne
    posl = pd.Series(c.index, c.index).groupby(c.index.to_period("W-FRI")).last(); rw.index = rw.index.to_period("W-FRI"); rw = pd.Series(rw.reindex(posl.index).values, posl.values).reindex(c.index)
    a5 = drzeni((rw < 15).fillna(False), (rw > 20).fillna(False), 10 ** 6)
    return {"A2 rubber band": drzeni(a2, ven, 10 ** 6), "A3 MFI2": drzeni(mfi < 10, ven), "A5 týdenní RSI2": a5, "IBS": drzeni(ibs < .2, ven)}

def vynos(d, p, rt, swap, nas=1.0, zpozd=False):
    """Denní výnos pozice p (držené po zavření t) na 1× nominál, po nákladech."""
    noci = pd.Series(d.index, d.index).diff().dt.days.fillna(1)
    if zpozd:  # vstup i výstup až na dalším otevření
        o = d.open.where(d.open > 0, d.close); q = p.shift(1).fillna(0)          # q[t] = stav po otevření t
        r = p.shift(2).fillna(0) * (o / d.close.shift(1) - 1) + q * (d.close / o - 1); drz = p.shift(2).fillna(0); zm = q.diff().abs().fillna(0)
    else:
        q = p.shift(1).fillna(0); r = q * d.close.pct_change().fillna(0); drz = q; zm = p.diff().abs().fillna(0)
    return r - zm * rt * nas / 2 / 1e4 - drz * noci * swap / 1e4

let = lambda x: (x.index[-1] - x.index[0]).days / 365.25
sh = lambda x: float(x.mean() / x.std() * 252 ** .5) if x.std() > 0 else 0.0
DATA = {t: nacti(k) for t, (k, _, _) in TR.items()}; SIG = {t: signaly(d) for t, d in DATA.items()}
JM = list(SIG["US500"])

def model(jm, filtr, nas=1.0, zpozd=False, hrube=False):
    """Koš 4 indexů: pozice = podíl aktivních signálů; velikost 1 % denní vol / σ60; průměr přes indexy, které mají data."""
    R = {}
    for t, d in DATA.items():
        rt, sw = (0, 0) if hrube else TR[t][1:]
        p = sum(SIG[t][j] for j in jm) / len(jm)
        if filtr: p = p.where(d.close > d.close.rolling(200).mean(), 0.0)
        s = d.close.pct_change().rolling(60).std(); vel = (.01 / s).clip(upper=3)
        # velikost se drží od vstupu (nemění se denně)
        p0 = p.shift(1).fillna(0); vel = vel.where((p > 0) & (p0 == 0)).ffill(); p = (p * vel).fillna(0)
        R[t] = vynos(d, p, rt, sw, nas, zpozd)[260:]
    return pd.DataFrame(R).mean(axis=1)

VAR = {f"{n}{' + MA200' if f else ''}": (j, f) for n, j in {**{x: [x] for x in JM}, "vše dohromady": JM}.items() for f in (False, True)}

def radek(x):
    e = (1 + x).cumprod(); return dict(sharpe=round(sh(x), 2), t=round(sh(x) * let(x) ** .5, 2), rocne=round(x.mean() * 252 * 100, 1), propad=round((e / e.cummax() - 1).min() * 100, 1), v_trhu=round((x != 0).mean() * 100))

if __name__ == "__main__" and sys.argv[1] == "vyber":
    T = {n: {**radek(model(j, f)["1993":"2009"]), "hrube": round(sh(model(j, f, hrube=True)["1993":"2009"]), 2)} for n, (j, f) in VAR.items()}
    print(pd.DataFrame(T).T.to_string()); best = max(T, key=lambda n: T[n]["sharpe"]); print("VYBRÁNO:", best)
    print("držení koše 1993–2009 hrubě:", round(sh(pd.DataFrame({t: d.close.pct_change() for t, d in DATA.items()}).mean(axis=1)["1993":"2009"]), 2))
    (V / "sv1_vyber.json").write_text(json.dumps(dict(tabulka=T, vybrano=best), ensure_ascii=False, indent=1))

def challenge(x, vel1=1.25, vel2=1.0, n=4000, seed=7):
    """Podíl cest, které do 252 obch. dnů projdou obě fáze (cíl 10 %, 6 %; −10 % celkem; denní stop −2 %). x = výnosy při 1 % denní vol. Bloky 20 dní, jen zavírací ceny."""
    g = np.random.default_rng(seed); x = np.asarray(x); T = len(x); ok = 0
    j = ((g.integers(0, T, (n, 13))[:, :, None] + np.arange(20)).reshape(n, -1)[:, :252]) % T; Q = x[j]
    for q in Q:
        f, e = 0, 0.0
        for r in q:
            e += max(r * (vel1, vel2)[f], -.02)
            if e <= -.10: break
            if e >= (.10, .06)[f]:
                f += 1; e = 0.0
                if f == 2: ok += 1; break
    return round(100 * ok / n, 1)

if __name__ == "__main__" and sys.argv[1] == "test":
    sys.path.insert(0, str(K / "scripts")); import strazce_dat as SD
    P = "docs/strategie-sv1-videa-prereg.md"; SD.navrh("SV1", 10, "10 variant kombinace vybíraných na indexech 1993–2009") ; SD.navrh("SV1", 4, "A1, A2, A3, A5 jednotlivě podle videa")
    od, do = SD.otevri("us_indexy_1d", "OOS", P, "SV1")
    best = json.loads((V / "sv1_vyber.json").read_text())["vybrano"]; j, f = VAR[best]; OK = {"2010–11/2026": (od, do), "2019–11/2026": ("2019", do), "po zveřejnění 6/2023+": ("2023-06", do)}
    out = {"vybrano": best}
    b = model(j, f)
    out["B"] = {k: {**radek(b[a:z]), "hrube": round(sh(model(j, f, hrube=True)[a:z]), 2)} for k, (a, z) in OK.items()}
    b10 = b[od:do].copy(); b10[b10.nlargest(10).index] = 0
    out["zabití"] = {"2× spread": round(sh(model(j, f, nas=2)[od:do]), 2), "vstup na dalším otevření": round(sh(model(j, f, zpozd=True)[od:do]), 2), "bez 10 nejlepších dnů": round(sh(b10), 2)}
    # A: každé pravidlo z videa zvlášť, hrubě na obchod i čistě
    A = {}
    for t, d in DATA.items():
        for n in JM[:3]:
            p = SIG[t][n]
            for okno, (a, z) in {"1993–2009": ("1993", "2009"), "2010–5/2023": ("2010", "2023-05"), "6/2023–11/2026": ("2023-06", do)}.items():
                g, c = vynos(d, p, 0, 0)[a:z], vynos(d, p, *TR[t][1:])[a:z]; ob = max(1, int((p.diff()[a:z] > 0).sum()))
                A[f"{n} | {t} | {okno}"] = dict(obchodu=ob, hrube_bp_obchod=round(g.sum() / ob * 1e4), ciste_bp_obchod=round(c.sum() / ob * 1e4), sharpe_hrube=round(sh(g), 2), sharpe_ciste=round(sh(c), 2), trh=round(sh(d.close.pct_change()[a:z]), 2))
    d = DATA["US2000"]; a1 = []
    for y in range(1990, 2027):
        q = d[f"{y}-06-24":f"{y}-07-10"]; z = q[q.index.month == 7]
        if len(q) and len(z): a1.append((y, q.close.iloc[0], z.close.iloc[0], (z.index[0] - q.index[0]).days))
    a1 = pd.DataFrame(a1, columns=["rok", "vstup", "vystup", "noci"]).set_index("rok"); a1["ciste"] = (a1.vystup / a1.vstup - 1) * 100 - (4.5 + 1.92 * a1.noci) / 100
    out["A1"] = {k: dict(let=len(z), prumer_pct=round(z.ciste.mean(), 2), vyher=round((z.ciste > 0).mean() * 100), t=round(z.ciste.mean() / z.ciste.std() * len(z) ** .5, 2)) for k, z in {"1990–2022": a1.loc[:2022], "2010–2026": a1.loc[2010:], "2023–2026": a1.loc[2023:]}.items()}
    # doplněk S14f
    s = pd.read_csv(V / "s32_dny.csv", index_col=0, parse_dates=True).s14f; i = s.index.intersection(b.index); s, q = s[i], b[i]
    s, q = s * .01 / s.std(), q * .01 / q.std(); u = (s + q); u = u * .01 / u.std(); z19 = i >= "2019"
    gg = np.random.default_rng(1); D2 = np.c_[s.values, u.values]; T = len(D2); B = []
    for _ in range(5000):
        k = (gg.integers(0, T, T // 20 + 1)[:, None] + np.arange(20)).ravel()[:T] % T; w = D2[k]; m = w.mean(0) / w.std(0); B.append(m[1] - m[0])
    m = lambda x: x.groupby([x.index.year, x.index.month]).sum()
    out["s S14f"] = dict(korelace=round(float(np.corrcoef(s, q)[0, 1]), 2), sharpe_s14f=round(sh(s), 2), sharpe_spolu=round(sh(u), 2), sharpe_s14f_2019=round(sh(s[z19]), 2), sharpe_spolu_2019=round(sh(u[z19]), 2), p_ze_nepomuze=round(float((np.array(B) <= 0).mean()), 3),
        soucet_ve_dnech_ztraty_S14f=round(float(q[s < 0].sum() * 100), 1), soucet_v_mesicich_ztraty_S14f=round(float(m(q)[m(s) < 0].sum() * 100), 1), ztr_mesice_s14f=round(float((m(s) < 0).mean() * 100)), ztr_mesice_spolu=round(float((m(u) < 0).mean() * 100)),
        challenge_s14f=challenge(s), challenge_spolu=challenge(u), challenge_s14f_2019=challenge(s[z19]), challenge_spolu_2019=challenge(u[z19]))
    r = DATA["US500"].close.pct_change()[b[od:do].index].fillna(0); x = b[od:do]; be = np.cov(x, r)[0, 1] / r.var(); al = x - be * r; out["alfa"] = dict(beta=round(be, 2), alfa_rocne_pct=round(al.mean() * 25200, 1), t=round(sh(al) * let(al) ** .5, 2))
    out["strazce"] = SD.zapis("SV1", "us_indexy_1d", "OOS", P, x.values)
    print(json.dumps({k: v for k, v in out.items() if k != "x"}, ensure_ascii=False, indent=1)); print(pd.DataFrame(A).T.to_string())
    out["A"] = A; (V / "sv1_vysledky.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float))
