"""J1 „šíře trhu“ (docs/strategie-j1-prereg.md): 500 akcií řekne směr, drží se SPY a QQQ do zavření.
  python3 scripts/test_j1.py kontrola DATA ETF   -> 2005–2018 (vývojové roky), včetně zpoždění a pravidel FTMO
  python3 scripts/test_j1.py test DATA ETF       -> jednou 2019–3/2026, jen se zamčenou předregistrací
  python3 scripts/test_j1.py zabij DATA ETF      -> pokus o zabití hotového výsledku (nic se nevybírá)"""
import sys, glob, json
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import s50_akcie as S, strazce_dat as SD, ftmo_soulad_s14f as FT  # noqa: E402
P = "docs/strategie-j1-prereg.md"; TRHY = ("SPY", "QQQ"); NAK = .5e-4; sh = S.sh; nz = lambda x: x / x.rolling(250, min_periods=120).std().shift()


def etn(adr):
    """Burzovní dluhopisy (ETN) nejsou v seznamu označené jako ETF, poznají se podle názvu."""
    b = pd.read_csv(f"{adr}/../otherlisted.txt", sep="|"); return set(b[b["Security Name"].fillna("").str.contains(r"\bETNs?\b|Exchange[- ]Traded Note", case=False)]["ACT Symbol"])


def nacti(adr, etf, od, do):
    f = [x for x in sorted(glob.glob(f"{adr}/d_*.parquet")) if od <= int(x.split("d_")[-1][:4]) <= do]; vyn = S.etf_seznam(adr) | etn(adr)
    d = pd.concat([pd.read_parquet(x, columns=["ticker", "den", "o", "c", "usd", "p0935", "p1000", "p1200", "p1530"]) for x in f]); d["den"] = pd.to_datetime(d.den)
    m = d.groupby("ticker").usd.max(); d = d[d.ticker.isin(set(m[m > 1e7].index) - vyn)]
    A = {k: d.pivot_table(index="den", columns="ticker", values=k, aggfunc="last").astype("float32") for k in ("o", "c", "usd", "p0935", "p1000", "p1200", "p1530")}
    u = A["usd"].rolling(60, min_periods=50).median().shift(); c1 = A["c"].ffill(limit=3).shift()
    rk = u.where((c1 > 5) & A["o"].notna() & A["p1000"].notna() & A["p0935"].notna()).rank(axis=1, ascending=False).where((A["o"] / c1 - 1).abs() < .5); dn = c1.index
    B = {k: np.sign(A[k] / c1 - 1).where(rk <= 500).mean(axis=1) for k in ("p1000", "p1200", "p1530")}
    e = pd.concat([pd.read_parquet(x, columns=["ticker", "den", "c", "p1000", "p1200", "p1530"], filters=[("ticker", "in", ["SPY", "QQQ", "QQQQ"])]) for x in f])
    z = pd.concat([pd.read_parquet(x) for x in sorted(glob.glob(f"{etf}/e_*.parquet")) if od <= int(x.split("e_")[-1][:4]) <= do])
    for x in (e, z): x["den"] = pd.to_datetime(x.den); x["ticker"] = x.ticker.replace("QQQQ", "QQQ")
    E = {k: x.pivot_table(index="den", columns="ticker", values=k).reindex(dn) for x, ks in ((e, ("c", "p1000", "p1200", "p1530")), (z, ("z1000", "z1200", "z1530", "z1005", "z1205", "z1535"))) for k in ks}
    dd = [x.date() for x in dn]; fo = pd.Series([x in FT.FOMC for x in dd], dn); pa = pd.Series([bool(FT.zakaz_dne(x)[0] & {930}) for x in dd], dn); return dict(B=B, E=E, fomc=fo, patek=pa)


def j1(D, zpozd=0, ftmo=False, nak=1., trhy=TRHY, sirka=True, casti=("I1", "I2", "I4")):
    """zpozd: 0 = cena signálu, 1 / 5 = o tolik minut později. sirka=False: místo šíře se vezme jen pohyb indexu (srovnání)."""
    B, E = D["B"], D["E"]; H = 0; N = 0; W = 0
    for t in trhy:
        ec = E["c"][t]; i = lambda k: E[k][t] / ec.shift() - 1
        for v in casti:
            k = {"I1": "p1000", "I2": "p1530", "I4": "p1200"}[v]; b = B[k] if sirka else i(k)
            w = nz(b).clip(-2, 2) if v != "I4" else np.sign(i(k)) * (b.abs() > b.abs().rolling(250, min_periods=120).quantile(2 / 3).shift())
            y0 = ec / E[k][t] - 1; y0 = y0.where(y0.abs() < .2); s = y0.rolling(60, min_periods=40).std().shift()      # velikost vždy ze známé minulosti
            hh = {0: k, 1: {"p1000": "z1000", "p1200": "z1200", "p1530": "z1530"}[k], 5: {"p1000": "z1005", "p1200": "z1205", "p1530": "z1535"}[k]}[zpozd]
            y = ec / E[hh][t] - 1; y = y.where(y.abs() < .2); w = (w * .01 / s).fillna(0)
            if ftmo: w = w.where(~(D["patek"] if v == "I2" else D["fomc"]), 0)
            h = w * y.fillna(0); H = H + h; N = N + h - w.abs() * 2 * NAK * nak; W = W + w.abs()
    q = len(trhy) * len(casti); return pd.DataFrame(dict(h=H / q, n=N / q, w=W / q))


def spolu(x, od, do):
    """Společný účet ve stejných dnech, každá noha na stejné riziko. a = S14f, b = S43 (vysledky/s43_dny.csv)."""
    f = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True)[["a", "b"]]; q = pd.concat([x.rename("j"), f], axis=1).dropna()[od:do]; k = q / q.std(); r = {
        "dni": len(q), "kor_s14f": q.corr().loc["j", "a"], "kor_s43": q.corr().loc["j", "b"], "S14f": sh(k.a), "J1": sh(k.j), "S14f+J1/2": sh(k.a + k.j / 2), "S14f+J1": sh(k.a + k.j), "S14f+S43": sh(k.a + k.b), "S14f+S43+J1/2": sh(k.a + k.b + k.j / 2)}
    return {i: round(float(v), 3) for i, v in r.items()}


def souhrn(D, od, do, pul):
    m = j1(D, 1, True)[od:do]; x = {"hrube": sh(m.h), "ciste": sh(m.n), "pol1": sh(m.n[:pul]), "pol2": sh(m.n[pd.Timestamp(pul) + pd.Timedelta(days=1):]), "2x": sh(j1(D, 1, True, 2.)[od:do].n), "t": sh(m.n) * np.sqrt(len(m) / 252),
        "jako ve vyvoji (bez zpozdeni a FTMO)": sh(j1(D)[od:do].n), "zpozdeni 1 min": sh(j1(D, 1)[od:do].n), "jen SPY": sh(j1(D, 1, True, trhy=("SPY",))[od:do].n), "jen QQQ": sh(j1(D, 1, True, trhy=("QQQ",))[od:do].n)}
    for v in ("I1", "I2", "I4"): x[v] = sh(j1(D, 1, True, casti=(v,))[od:do].n)
    v = {k: round(float(z), 3) for k, z in x.items()}; v["spolu"] = spolu(m.n, od, do); v["roky"] = {int(y): round(float(sh(g)), 2) for y, g in m.n.groupby(m.index.year)}; v["dni"] = len(m); return m, v


def zabij(D, od, do):
    m = j1(D, 1, True)[od:do]; z = lambda **k: sh(j1(D, **{**dict(zpozd=1, ftmo=True), **k})[od:do].n); o = {"základ": sh(m.n), "vstup o 5 minut později": z(zpozd=5)}
    for k in (3, 4): o[f"náklady {k}×"] = z(nak=k)
    for k in (10, 20): o[f"bez {k} nejlepších dnů"] = sh(m.n.drop(m.n.nlargest(k).index))
    o["stejné pravidlo jen z ceny indexu, bez akcií"] = z(sirka=False); r = np.random.default_rng(1); c = m.h - m.n
    o["náhodný směr: podíl lepších"] = float(np.mean([sh(m.h * r.choice([-1, 1], len(m)) - c) >= o["základ"] for _ in range(5000)])); return {k: round(float(v), 4) for k, v in o.items()}


if __name__ == "__main__":
    co, adr, etf = sys.argv[1:4]
    if co == "kontrola":
        D = nacti(adr, etf, 2004, 2018); print(json.dumps([souhrn(D, "2005", "2018", "2011-12-31")[1], zabij(D, "2005", "2018")], ensure_ascii=False, indent=1)); sys.exit()
    if co == "test": od, do = SD.otevri("us_akcie_1d", "OOS", P, "J1")
    else: od, do = SD._cfg()["us_akcie_1d"]["zony"]["OOS"]; SD.zamek(P); assert (K / "vysledky/j1.json").exists()
    D = nacti(adr, etf, 2016, 2026)
    if co == "zabij": o = zabij(D, od, do); (K / "vysledky/j1_zabij.json").write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1)); sys.exit()
    m, v = souhrn(D, od, do, "2022-08-15"); s = v["spolu"]; g = SD.zapis("J1", "us_akcie_1d", "OOS", P, m.n.values)
    v["kriteria"] = {"1 čistě >= 0,7": v["ciste"] >= .7, "2 obě poloviny > 0": min(v["pol1"], v["pol2"]) > 0, "3 2x náklady >= 0,4": v["2x"] >= .4, "4 S14f + J1/2 aspoň +0,1": s["S14f+J1/2"] - s["S14f"] >= .1,
        "5 trojice není horší než S14f + S43": s["S14f+S43+J1/2"] >= s["S14f+S43"], "6 strážce DSR >= 0,95": g["dsr"] >= .95}; v["kriteria"] = {k: bool(x) for k, x in v["kriteria"].items()}; v["strazce"] = g
    m.round(8).to_csv(K / "vysledky/j1_dny.csv"); (K / "vysledky/j1.json").write_text(json.dumps(v, ensure_ascii=False, indent=1)); print(json.dumps(v, ensure_ascii=False, indent=1))
