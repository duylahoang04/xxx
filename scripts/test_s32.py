"""Test S32: S14f s velikostí podle síly dne a směru noci, Nasdaq 2019–11/2026. Prereg docs/strategie-s32-prereg.md. Jednou: python3 scripts/test_s32.py
python3 scripts/test_s32.py nanecisto = jen data do 2018, nic nezapíše."""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, s32_motor as E, s32_vyvoj as V, strazce_dat as SD, test_s30 as T, test_s29 as T9, politika_s30 as PO, ftmo_soulad_s14f as FS  # noqa: E402

PREREG = "docs/strategie-s32-prereg.md"; MODEL = ("V2", "V6", "C"); OD, KONEC = pd.Timestamp("2010-12-01"), pd.Timestamp("2026-11-30"); Z = pd.Timestamp("2019-01-01")
BP0, NQ0 = T9.BP["GER40"], T.NQ_BODY


def zakazy(D):
    n = len(D["dny"]); a = np.tile([10 ** 6, -1], (n, 1)); b = a.copy()
    for i, x in enumerate(D["dny"]):
        zak, ft = FS.zakaz_dne(x.date())
        if 900 in zak: a[i] = (330, 360)
        if ft: b[i] = (240, 270)
    return a, b


def rada(X, dny, rezim="dnes", nx=1, dax=False):
    T9.BP["GER40"], T.NQ_BODY = BP0 * nx, NQ0 * nx
    try: return T.slozeni(X[0], X[1], (1.0, 0.0) if dax else (0.0, 1.0), rezim, dny)
    finally: T9.BP["GER40"], T.NQ_BODY = BP0, NQ0


def main(nanecisto=False):
    konec = pd.Timestamp("2018-12-31") if nanecisto else KONEC; z = pd.Timestamp("2015-01-01") if nanecisto else Z; pul = pd.Timestamp("2017-01-01") if nanecisto else pd.Timestamp("2023-01-01"); st = pd.Timestamp("2018-01-01") if nanecisto else pd.Timestamp("2024-06-01")
    if not nanecisto:
        for zona in ("OOS", "HOLDOUT"): SD.otevri("nq_1m", zona, PREREG, "S32")
    A = T.noha_dax(pd.read_parquet(T.DC.S.parent / "s31/ger40_plny_1m_utc.parquet"), zprava_dle_ny=True); D, r0, P0 = T.noha_nq(); a, b = zakazy(D); noha = lambda kody, zp=0: (D, *E.beh(D, kody, True, a, b, zp))
    N = {"S14f": noha(()), "S32": noha(MODEL), "jen_V2": noha(("V2",)), "jen_V6": noha(("V6",))}; assert np.abs(N["S14f"][2] - P0).max() < 1e-12
    dny = r0.index[(r0.index >= OD) & (r0.index <= konec)]; o = {}; R = {k: rada((A, x), dny) for k, x in N.items()}; x, y = R["S32"].r, R["S14f"].r; sh = lambda s: round(M.sh(s), 3)
    obd = {"2011-2018": (OD, Z - pd.Timedelta(days=1)), "test": (z, konec), "pul1": (z, pul - pd.Timedelta(days=1)), "pul2": (pul, konec), "po_studii": (st, konec), "vse": (OD, konec)}
    o["sharpe"] = {k: {n: sh(q.r[u:v]) for n, q in R.items()} for k, (u, v) in obd.items()}; tz = dny[dny >= z]
    for nm, rez, nx in (("2x", "dnes", 2), ("body", "body", 1)): o["sharpe_" + nm] = {n: sh(rada((A, N[n]), tz, rez, nx).r) for n in ("S32", "S14f")}
    o["popis_test"] = {n: T.popis(R[n].loc[tz]) for n in ("S32", "S14f")}; o["popis_vse"] = {n: T.popis(R[n]) for n in ("S32", "S14f")}
    d, p = V.boot(x[tz].values, y[tz].values); o["rozdil"] = dict(stred=d, p=p); roz = o["sharpe"]["test"]["S32"] - o["sharpe"]["test"]["S14f"]
    pos = lambda q, c: (q.r.mean() - c * q.r.std() / np.sqrt(252)) / q.akt.mean(); c32 = 0.86 + 0.5 * roz
    o["challenge"] = {"S14f": T.sance(R["S14f"], PO.velikost, 0, pos(R["S14f"], 0.86)), "S32": T.sance(R["S32"], PO.velikost, 0, pos(R["S32"], c32)), "S14f_bez_srazky": T.sance(R["S14f"], PO.velikost), "S32_bez_srazky": T.sance(R["S32"], PO.velikost), "sharpe_po_srazce_S32": round(c32, 3)}
    o["roky"] = {int(q): {n: sh(R[n].r[str(q)]) for n in R} for q in sorted(set(dny.year)) if q > 2010}
    o["zpozdeni"] = {k: {n: sh(rada((A, noha(m, k)), tz).r) for n, m in (("S32", MODEL), ("S14f", ()))} for k in (1, 5)}
    o["bez_10_nej"] = {n: sh(R[n].r[tz].drop(R[n].r[tz].nlargest(10).index)) for n in ("S32", "S14f")}
    q = np.abs(N["S32"][2]); q = np.concatenate([np.unique(g[g > 0]) for g in q[N["S32"][1].index >= OD]]); o["velikosti"] = dict(percentily_10_50_90=np.percentile(q, [10, 50, 90]).round(2).tolist(), podil_0_5=round(float((q <= .5).mean()), 2), podil_1_5=round(float((q >= 1.5).mean()), 2))
    da = (A[0], *E.beh(A[0], MODEL, False)); s0, s1 = rada((A, N["S14f"]), dny, dax=True).r, rada((da, N["S14f"]), dny, dax=True).r; w = lambda u, v: u / u.std() * 2 / 3 + v / v.std() / 3
    o["info_dax"] = {"DAX": sh(s0[tz]), "DAX_S32_pravidlo": sh(s1[tz]), "S32_plus_DAX": sh(w(x, s0)[tz]), "S32_plus_DAX_S32": sh(w(x, s1)[tz])}
    g = o["sharpe"]; h = lambda k, e=g: e[k]["S32"] - e[k]["S14f"]; kl = "opak"; ch = o["challenge"]; kl = next(k for k in ch["S32"] if k in ("opak", "s_opakovanim", "projde_opak", "p_opak"))
    o["krit"] = dict(k1=bool(h("test") >= 0.05 and p < 0.10), k2=h("pul1") > 0 and h("pul2") > 0, k3=h("po_studii") >= 0, k4=all(o["sharpe_" + c]["S32"] > o["sharpe_" + c]["S14f"] for c in ("2x", "body")),
                     k5=o["popis_test"]["S32"]["max_dd_pri_1pct_vol"] <= o["popis_test"]["S14f"]["max_dd_pri_1pct_vol"], k6=ch["S32"][kl] >= ch["S14f"][kl] + 2); o["proslo"] = all(o["krit"].values())
    if nanecisto: print("nanečisto doběhlo", list(o)); return
    SD.navrh("S32-vyvoj", 10, "8 variant velikosti a výstupu + 2 složení na 7 cizích trzích a NQ do 2018 (docs/vyvoj-s32-plan.md)")
    o["strazce"] = SD.zapis("S32", "nq_1m", "OOS", PREREG, x[(x.index >= z) & (x.index <= "2025-11-30")].values)
    R["S32"].assign(s14f=y, s14f_w=R["S14f"].w).to_csv(K / "vysledky/s32_dny.csv"); t = json.dumps(o, indent=1, ensure_ascii=False, default=lambda v: v.item() if hasattr(v, "item") else float(v)); (K / "vysledky/s32_vysledky.json").write_text(t); print(t)


if __name__ == "__main__":
    main("nanecisto" in sys.argv[1:])
