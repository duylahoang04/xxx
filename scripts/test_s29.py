"""Test S29: pásmo šumu S14f beze změny na indexech v domácí seanci (DAX hlavní, koš Evropa-3, svět jako kontrola mechanismu).
Prereg docs/strategie-s29-prereg.md. Data HistData přes scripts/data_indexy_cisti.py. Spouští se jednou: python3 scripts/test_s29.py [holdout]"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
warnings.filterwarnings("ignore")
import motor_s30 as M, strazce_dat as SD, data_indexy_cisti as DC  # noqa: E402
import test_s14c as s14c  # noqa: E402  (boot_p)

PREREG = "docs/strategie-s29-prereg.md"; CLEN = [(0, 14, 1.0)]
OD, DO, PUL, HO = pd.Timestamp("2010-12-01"), pd.Timestamp("2025-11-30"), pd.Timestamp("2019-01-01"), pd.Timestamp("2026-11-30")
# náklad na stranu: ½ spreadu v bodech (GER40 FTMO, ostatní ODHAD podle srovnatelných brokerů) + skluz 0,1 bp; cena = Yahoo 11. 12. 2026
SPREAD = dict(GER40=1.23, FRA40=1.1, UK100=1.0, EU50=1.5, HK50=9.0, AUS200=3.0)
CENA = dict(GER40=25316, FRA40=8230, UK100=10791, EU50=6075, HK50=22227, AUS200=8875)
BP = {k: SPREAD[k] / 2 / CENA[k] * 1e4 + 0.1 for k in SPREAD}
EVROPA = ("GER40", "FRA40", "UK100"); PODIL = dict(HK50=0.75)


def dny(trh, d=None):
    """Denní výsledky S14f při páce 1 (hrubé, obrat, obrat/cena, worst) + páka."""
    _, _, tz, a, b = DC.TRHY[trh]
    d = pd.read_parquet(DC.S / f"{trh.lower()}_1m_utc.parquet") if d is None else d
    D = M.matice(d, tz, a, b, min_podil=PODIL.get(trh, 0.9), tol_start=5)
    return M.rada(D, CLEN, objem=False)[0]


def cisty(r, bp=0.0, body=0.0):
    return r.lev * (r.hrube - bp * 1e-4 * r.obrat - body * r.obrat_cena)


def kos(R):
    """Stejné riziko: každý trh dělený vlastní vol za posledních 60 obchodních dní (jen minulost), průměr přes trhy, které ten den mají data."""
    def vol(s):
        s = s.dropna(); v = s.rolling(60).std().shift(1); i = s.index.to_series()
        return v.where((i - i.shift(60)).dt.days < 150)  # po díře v datech nový rozjezd
    X = pd.concat(R, axis=1).sort_index(); V = X.apply(vol).reindex(X.index)
    return (X / V * 0.01).mean(axis=1).dropna()


def souhrn(x):
    x = x.dropna(); return dict(dni=len(x), sharpe=round(M.sh(x), 3), pol1=round(M.sh(x[x.index < PUL]), 3), pol2=round(M.sh(x[x.index >= PUL]), 3))


def nq_s14f():
    q = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den"); return q.lev * q.ciste


def hodnot(nazev, zaklad, dva, body, nq):
    s = souhrn(zaklad); s.update(sharpe_2x=round(M.sh(dva), 3), sharpe_body=round(M.sh(body), 3), p_boot=s14c.boot_p(zaklad.dropna().values, np.zeros(zaklad.notna().sum())))
    j = pd.concat([zaklad, nq], axis=1).dropna(); s["korelace_nq"] = round(float(j.corr().iloc[0, 1]), 3); s["korelace_nq_vcera"] = round(float(zaklad.corr(nq.shift(1).reindex(zaklad.index))), 3)
    s["roky"] = {int(y): round(M.sh(g), 2) for y, g in zaklad.dropna().groupby(zaklad.dropna().index.year)}
    s["krit"] = dict(k1=s["sharpe"] >= 0.4 and s["pol1"] > 0 and s["pol2"] > 0, k2=s["sharpe_2x"] > 0, k3=s["sharpe_body"] > 0, k4=s["p_boot"] < 0.05, k5=s["korelace_nq"] < 0.4)
    s["proslo"] = all(s["krit"].values()); return s


def main(holdout=False):
    zona = "HOLDOUT" if holdout else "OOS"; od, do = (DO + pd.Timedelta(days=1), HO) if holdout else (OD, DO)
    trhy = list(SPREAD) if not holdout else list(EVROPA)
    for t in trhy:
        for n in (["S29-GER40", "S29-EVROPA3"] if t == "GER40" else ["S29"]):
            SD.otevri(f"{t.lower()}_1m", zona, PREREG, n)
    R = {t: dny(t) for t in trhy}; nq = nq_s14f(); o = {}
    rez = lambda x: x[(x.index >= od) & (x.index <= do)]
    C1 = {t: cisty(R[t], BP[t]) for t in trhy}; C2 = {t: cisty(R[t], 2 * BP[t]) for t in trhy}
    CB = {t: cisty(R[t], 0.1, SPREAD[t] / 2) for t in trhy}; H = {t: cisty(R[t]) for t in trhy}
    o["naklad_bp_strana"] = {t: round(BP[t], 2) for t in trhy}
    o["GER40"] = hodnot("GER40", rez(C1["GER40"]), rez(C2["GER40"]), rez(CB["GER40"]), nq)
    e1, e2, eb = (rez(kos({t: X[t] for t in EVROPA})) for X in (C1, C2, CB)); o["EVROPA3"] = hodnot("EVROPA3", e1, e2, eb, nq)
    o["trhy"] = {t: dict(hrube=round(M.sh(rez(H[t])), 3), **souhrn(rez(C1[t])), sharpe_2x=round(M.sh(rez(C2[t])), 3), sharpe_body=round(M.sh(rez(CB[t])), 3),
                         obrat_den=round(float(rez(R[t]).obrat.mean()), 2), bp_na_obrat=round(float(rez(R[t]).hrube.sum() / rez(R[t]).obrat.sum() * 1e4), 2)) for t in trhy}
    s = rez(kos(H)); o["svet_hrube"] = dict(**souhrn(s), p_boot=s14c.boot_p(s.values, np.zeros(len(s))), kladnych=sum(v["hrube"] > 0 for v in o["trhy"].values()))
    o["korelace_trhu"] = pd.concat({t: rez(C1[t]) for t in trhy}, axis=1).corr().round(2).to_dict()
    for n, x, ds in (("S29-GER40", rez(C1["GER40"]), "ger40_1m"), ("S29-EVROPA3", e1, "ger40_1m")):
        o["strazce_" + n] = SD.zapis(n, ds, zona, PREREG, x.dropna().values)
    pd.concat({**{f"{t}_hrube": rez(H[t]) for t in trhy}, **{f"{t}_ciste": rez(C1[t]) for t in trhy}, "EVROPA3": e1}, axis=1).to_csv(K / f"vysledky/s29_dny{'_holdout' if holdout else ''}.csv")
    (K / f"vysledky/s29_vysledky{'_holdout' if holdout else ''}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False, default=float))
    for t in trhy:
        SD.oznac_videno(f"{t.lower()}_1m", zona, "S29 22. 12. 2026")
    print(json.dumps(o, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main("holdout" in sys.argv[1:])
