"""Test S30: portfolio NQ (S14f) + DAX (S29) s riziky 2 : 1 a pravidly rizika. Prereg docs/strategie-s30-prereg.md.
python3 scripts/test_s30.py            – historie 12/2010–11/2025 mimo díru DAX
python3 scripts/test_s30.py holdout    – 12/2025–11/2026 (pro DAX čistý rok), jen když historie projde 1–4"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, strazce_dat as SD, data_indexy_cisti as DC, politika_s30 as PO, ftmo_soulad_s14f as FS  # noqa: E402
import test_s29 as T9  # noqa: E402

PREREG = "docs/strategie-s30-prereg.md"; NQ = "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"
VAHY = (1 / 3, 2 / 3)                     # DAX, NQ (podíl rizika)
NQ_BODY, NQ_CENA = 0.975, 27800           # bodů na stranu (spread 1,45 změřený + skluz 0,25 ODHAD), cena 21. 12. 2026
SR_SRAZKA = (0.27, 0.86)                  # DAX s dopočtenou dírou, S14f po zveřejnění studie
DIRA = (pd.Timestamp("2020-06-15"), pd.Timestamp("2023-12-31"))
_k = pd.read_csv(K / "config/kalendar_historie.csv", parse_dates=["datum"]); ZPR = set(_k[_k.typ.isin(["CPI", "NFP"])].datum)


def noha_nq(d=None):
    D = M.matice(pd.read_parquet(NQ) if d is None else d, **M.NY, min_podil=380 / 390); n = len(D["dny"]); nove = np.tile([10 ** 6, -1], (n, 1)); zav = nove.copy()
    for i, x in enumerate(D["dny"]):
        zak, ft = FS.zakaz_dne(x.date())
        if 900 in zak: nove[i] = (330, 360)
        if ft: zav[i] = (240, 270)
    r, P = M.rada(D, [(0, 14, 1.0)], nove=nove, zavrit=zav); return D, r, P


def noha_dax(d=None, zprava_dle_ny=False):
    """zprava_dle_ny: v týdnech s jiným posunem času USA a Evropy vychází zpráva v Berlíně 13:30, blokuje se 13:00 a 13:30. Zamčený test má False (vždy 14:00 a 14:30), paper True."""
    _, _, tz, a, b = DC.TRHY["GER40"]; D = M.matice(pd.read_parquet(DC.S / "ger40_1m_utc.parquet") if d is None else d, tz, a, b, min_podil=0.9, tol_start=5)
    dny = pd.DatetimeIndex(D["dny"]); m = ((zacatek(dny, "America/New_York", 510) - zacatek(dny, "Europe/Berlin", 540)).total_seconds() // 60).astype(int) if zprava_dle_ny else np.full(len(dny), 330)
    nove = np.array([(z - 30, z) if x in ZPR else (10 ** 6, -1) for x, z in zip(dny, m)]); r, P = M.rada(D, [(0, 14, 1.0)], objem=False, nove=nove); return D, r, P


def zacatek(dny, tz, mn):
    return (pd.DatetimeIndex(dny) + pd.Timedelta(minutes=mn)).tz_localize(tz).tz_convert("UTC")


def slozeni(A, B, vahy, rezim, dny):
    """Denní výnos a nejhorší průběh účtu pro společné dny. A = DAX, B = NQ; chybějící noha má ten den váhu 0."""
    def pole(X):
        D, r, P = X; j = pd.Series(np.arange(len(r)), r.index).reindex(dny); ok = j.notna().values; j = j.fillna(0).astype(int).values; g = D["dny"].get_indexer(r.index)[j]
        return P[j], *(D[k][g] for k in ("O", "H", "L", "C")), np.where(ok, r.lev.values[j], 0.0), D["CR"][g].mean(1), (r.obrat.values[j] > 0) & ok
    a = pole(A); b = pole(B); posun = ((zacatek(dny, "America/New_York", 570) - zacatek(dny, "Europe/Berlin", 540)).total_seconds() // 60).astype(np.int64).values
    na = np.full(len(dny), T9.BP["GER40"] * 1e-4) if rezim == "dnes" else T9.SPREAD["GER40"] / 2 / a[6] + 1e-5
    nb = np.full(len(dny), NQ_BODY / NQ_CENA) if rezim == "dnes" else NQ_BODY / b[6]
    R = M.spolecna_cesta(*a[:5], a[5] * vahy[0], na, *b[:5], b[5] * vahy[1], nb, posun)
    return pd.DataFrame(dict(r=R[:, 0], w=R[:, 1], akt=a[7] & (vahy[0] > 0) | b[7] & (vahy[1] > 0), akt_a=a[7], akt_b=b[7]), index=dny)


def popis(d):
    z = d.r / d.r.std() * 0.01; E = z.cumsum(); m = z.groupby(z.index.to_period("M")).sum()
    return dict(dni=len(z), sharpe=round(M.sh(z), 3), max_dd_pri_1pct_vol=round(float((E.cummax() - E).max() * 100), 1), ztratove_mesice=round(float((m < 0).mean() * 100), 1),
                nejhorsi_den_sd=round(float(z.min() * 100), 2), dni_s_obchodem=round(float(d.akt.mean() * 100), 1), zisk_mesic_median=round(float(m.median() * 100), 2))


def sance(d, politika, posun_a=0.0, posun_b=0.0, seed=1):
    r = d.r - posun_a * d.akt_a - posun_b * d.akt_b; w = d.w - posun_a * d.akt_a - posun_b * d.akt_b
    o = PO.mc(r.values, w.values, d.akt.values, politika, cesty=30000, seed=seed); return {k: round(float(v), 1) for k, v in o.items() if np.isscalar(v)}


def main(holdout=False):
    od, do = (T9.DO + pd.Timedelta(days=1), T9.HO) if holdout else (T9.OD, T9.DO); zona = "HOLDOUT" if holdout else "OOS"
    SD.otevri("ger40_1m", zona, PREREG, "S30"); SD.otevri("nq_1m", zona, PREREG, "S30")
    A, B = noha_dax(), noha_nq(); dny = A[1].index.union(B[1].index); dny = dny[(dny >= od) & (dny <= do) & ~((dny >= DIRA[0]) & (dny <= DIRA[1]))]; o = {}
    stary = PO.konstanta(1.25, 0.75)
    for rezim in ("dnes", "body"):
        s = slozeni(A, B, VAHY, rezim, dny); f = slozeni(A, B, (0.0, 1.0), rezim, dny); x = slozeni(A, B, (1.0, 0.0), rezim, dny); q = o[rezim] = {}
        for nm, m in (("vse", dny >= od), ("od2019", dny >= T9.PUL)):
            q[nm] = {"S30": popis(s[m]), "S14f": popis(f[m]), "DAX": popis(x[m])}
        q["korelace_noh"] = round(float(f.r.corr(x.r)), 3)
        rng = np.random.default_rng(7); zs, zf = s.r.values, f.r.values; n = len(zs); L = 20; roz = []
        for _ in range(4000):
            i = (rng.integers(0, n, n // L + 1)[:, None] + np.arange(L)).ravel()[:n] % n; roz.append(M.sh(zs[i]) - M.sh(zf[i]))
        q["rozdil_sharpe"] = dict(stred=round(float(np.mean(roz)), 3), ci90=[round(float(v), 3) for v in np.percentile(roz, [5, 95])], p_neni_lepsi=round(float(np.mean(np.array(roz) <= 0)), 3))
        if rezim == "dnes":
            q["sance_do_roka"] = {"S14f_stary_plan": sance(f, stary), "S14f_nova_pravidla": sance(f, PO.velikost), "S30_nova_pravidla": sance(s, PO.velikost)}
            # srážka: každá noha zvlášť posunutá na SR_SRAZKA (podle celé řady dané nohy)
            pa = lambda y, akt, c: (y.mean() - c * y.std() / np.sqrt(252)) / akt.mean()
            da, db = pa(x.r, x.akt_a, SR_SRAZKA[0]), pa(f.r, f.akt_b, SR_SRAZKA[1])
            q["sance_po_srazce"] = {"S14f_stary_plan": sance(f, stary, 0, db), "S14f_nova_pravidla": sance(f, PO.velikost, 0, db), "S30_nova_pravidla": sance(s, PO.velikost, da * VAHY[0], db * VAHY[1])}
            q["sharpe_po_srazce"] = dict(S30=round(M.sh(s.r - da * VAHY[0] * s.akt_a - db * VAHY[1] * s.akt_b), 3), S14f=round(M.sh(f.r - db * f.akt_b), 3))
            s.assign(s14f=f.r, dax=x.r).to_csv(K / f"vysledky/s30_dny{'_holdout' if holdout else ''}.csv")
            o["strazce"] = SD.zapis("S30", "nq_1m", zona, PREREG, s.r.values)
    (K / f"vysledky/s30_vysledky{'_holdout' if holdout else ''}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False, default=float))
    if holdout:
        SD.oznac_videno("ger40_1m", zona, "S30 22. 12. 2026")
    print(json.dumps(o, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main("holdout" in sys.argv[1:])
