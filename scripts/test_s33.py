"""S33: pravidla S14f na ropě WTI (docs/strategie-s33-prereg.md). Data HistData ve složce z argumentu, ceny se necommitují.
python3 scripts/test_s33.py <složka> kontrola   (do 2018, ověří shodu s vývojem) | test   (2019-01 až 2026-11, jen se zámkem)"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); warnings.filterwarnings("ignore"); import data_histdata_ropa as DR, motor_s30 as M, s32_motor as S2, strazce_dat as SD
from s33_vyvoj import alfa, sh, spolu
K = Path(__file__).resolve().parent.parent; PR = "docs/strategie-s33-prereg.md"; C, C2 = .013, .020; NY, DOMA = (570, 960), (540, 870)


KONEC_WTI = "2023-11-30"      # HistData má WTI jen do 1. 12. 2023, dál se bere Brent (stejná pravidla, stejný náklad v centech)


def slozena(sl, zac, do, **k):
    """WTI do KONEC_WTI, potom Brent. Pásmo i VWAP se počítají v každé řadě zvlášť, spojují se až hotové dny."""
    w = rada(DR.nacti(sl, "wtiusd", zac, min(do, KONEC_WTI)), **k)
    return w if do <= KONEC_WTI else pd.concat([w, rada(DR.nacti(sl, "bcousd", "2023-09-01", do), **k)["2023-12-01":]])


def rada(d, hod=NY, zpozdit=0):
    D = M.matice(d, "America/New_York", *hod, min_podil=.9, tol_start=3); r, P = S2.beh(D, (), True, zpozdit=zpozdit); pc = pd.Series(D["C"][:, -1], D["dny"]).shift(); o = pd.Series(D["O"][:, 0], D["dny"])
    ok = ((o / pc - 1).abs() <= .25) & (o >= 10); r = r[ok.reindex(r.index).fillna(False)]; r["oc"] = (pd.Series(D["C"][:, -1], D["dny"]) / o - 1).reindex(r.index); return r


cisty = lambda r, c: (r.hrube - r.obrat_cena * c) * r.lev


def spojene(a, b, okno=60):
    """Stejné riziko: každá noha dělená vlastní odchylkou z předchozích 60 dní; dny bez obchodu ropy = 0."""
    q = pd.concat([a, b], axis=1, keys=["a", "b"]).dropna(subset=["a"]).fillna(0.0); z = q / q.rolling(okno, min_periods=40).std().shift(); z = z.replace([np.inf, -np.inf], np.nan).dropna(); return z.a, (z.a + z.b) / 2


def boot(a, b, blok=20, n=4000, seed=33):
    g = np.random.default_rng(seed); A, B = a.values, b.values; T = len(A); s = g.integers(0, T, (n, T // blok + 1)); r = 0; f = lambda x: x.mean() / x.std() * 252 ** .5
    v = np.array([(lambda i: f(B[i]) - f(A[i]))(((k[:, None] + np.arange(blok)) % T).ravel()[:T]) for k in s]); return float((v <= 0).mean()), float(np.quantile(v, .05)), float(np.quantile(v, .95))


def popis(r, f, c=C):
    n = cisty(r, c); return dict(dni=len(n), hrube=round(sh(r.hrube * r.lev), 2), ciste=round(sh(n), 2), n2c=round(sh(cisty(r, C2)), 2), ftmo_4c=round(sh(cisty(r, .04)), 2), rocne=round(n.mean() * 25200, 1), vol=round(n.std() * 252 ** .5 * 100, 1), DD=round(((1 + n).cumprod() / (1 + n).cumprod().cummax() - 1).min() * 100, 1),
                              alfa_t=round(alfa(n, r.oc)[2], 2), bez10=round(sh(n.drop(n.nlargest(10).index)), 2), roky={int(y): round(v * 100, 1) for y, v in n.groupby(n.index.year).sum().items()}, **{k: float(v) for k, v in spolu(n, f).items()})


def main(sl, rezim):
    f = pd.read_csv(K / "vysledky/s32_dny.csv", index_col=0, parse_dates=True)["s14f"]
    if rezim == "kontrola": od, do = "2010-11-01", "2018-12-31"; pul = "2014-12-31"
    else: od, do = SD.otevri("wti_histdata_1m", "OOS", PR, "S33"); pul = "2022-12-31"
    zac = "2010-11-01" if rezim == "kontrola" else "2018-10-01"      # rozběh pásma z předchozích týdnů
    r = slozena(sl, zac, do)[od:]; f = f[od:do]; n = cisty(r, C); a, s = spojene(f, n); p, lo, hi = boot(a, s); z = slozena(sl, zac, do, zpozdit=1)[od:]
    o = dict(obdobi=[od, do], WTI=popis(r, f), pul1=round(sh(n[:pul]), 2), pul2=round(sh(n[pul:]), 2), zpozdeni_1min=round(sh(cisty(z, C)), 2), S14f=round(sh(a), 2), spolu=round(sh(s), 2), boot_p=round(p, 3), boot_90=[round(lo, 2), round(hi, 2)], kor=round(float(pd.concat([n, f], axis=1).dropna().corr().iloc[0, 1]), 2))
    k = dict(k1=sh(n) >= .5, k2=o["pul1"] > 0 and o["pul2"] > 0, k3=sh(cisty(r, C2)) > 0, k4=sh(s) - sh(a) >= .10 and p < .10, k5=o["kor"] < .20, k6=o["zpozdeni_1min"] >= .3); o["kriteria"] = {x: bool(v) for x, v in k.items()}; o["verdikt"] = f"{sum(k.values())}/{len(k)}"
    ztr = pd.concat([n, f], axis=1, keys=["n", "f"]).dropna(); ztr = ztr.n[ztr.f < 0]; o["ve_ztratach_S14f"] = dict(prumer_bp=round(ztr.mean() * 1e4, 2), t=round(ztr.mean() / ztr.std() * len(ztr) ** .5, 2)); o["dni_WTI_Brent"] = [int((n.index <= KONEC_WTI).sum()), int((n.index > KONEC_WTI).sum())]
    if do > KONEC_WTI: o["jen_WTI"], o["jen_Brent_pak"] = round(sh(n[:KONEC_WTI]), 2), round(sh(n["2023-12-01":]), 2)
    o["info_9_1430"] = popis(slozena(sl, zac, do, hod=DOMA)[od:], f)
    if list(Path(sl).glob(f"bcousd_{do[:4]}*")): o["info_brent"] = popis(rada(DR.nacti(sl, "bcousd", zac, do))[od:], f)
    if rezim == "test": o["strazce"] = SD.zapis("S33", "wti_histdata_1m", "OOS", PR, n.values); (K / "vysledky/s33_test.json").write_text(json.dumps(o, indent=1, ensure_ascii=False)); pd.DataFrame(dict(ropa=n, hrube=r.hrube * r.lev)).to_csv(K / "vysledky/s33_dny.csv", float_format="%.6f")
    print(json.dumps(o, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
