"""Test S31: S29-GER40 a S30 beze změny na úplných datech DAX (díra 6/2020–12/2023 doplněná z FXOpen). Prereg docs/strategie-s31-prereg.md.
python3 scripts/test_s31.py            jednou, ostře
python3 scripts/test_s31.py nanecisto  jen 2010–2018 (už viděné), bez zápisu a bez čísel: ověří, že kód doběhne až po zápis"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, strazce_dat as SD, test_s29 as T9, test_s30 as T, politika_s30 as PO, data_dax_fxopen as FX  # noqa: E402

PREREG = "docs/strategie-s31-prereg.md"; BP = T9.BP["GER40"]; SPREAD = T9.SPREAD["GER40"]


def cl(o):
    if isinstance(o, dict): return {str(k): cl(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [cl(v) for v in o]
    return o.item() if hasattr(o, "item") else o


def zpozdeni(P, k):
    return np.concatenate([np.zeros((len(P), k)), P[:, :-k]], axis=1) if k else P


def rozdil(a, b, L=20, n=4000):
    rng = np.random.default_rng(7); m = len(a); r = []
    for _ in range(n):
        i = (rng.integers(0, m, m // L + 1)[:, None] + np.arange(L)).ravel()[:m] % m; r.append(M.sh(a[i]) - M.sh(b[i]))
    return dict(stred=np.mean(r).round(3), ci90=np.percentile(r, [5, 95]).round(3).tolist(), p_neni_lepsi=round(float(np.mean(np.array(r) <= 0)), 3))


def noha_naklady(X, spread, dny):
    """Čistý výnos nohy DAX, když každá změna pozice platí polovinu skutečného spreadu v té minutě + 0,1 bp."""
    D, r, P = X; g = D["dny"].get_indexer(r.index); dl = np.abs(np.diff(np.c_[np.zeros(len(P)), P], axis=1)); zav = np.abs(P[:, -1])
    lo = spread.index.tz_convert("Europe/Berlin"); mn = np.asarray(lo.hour * 60 + lo.minute) - 540; den = lo.tz_localize(None).normalize(); k = (mn >= 0) & (mn < D["n"])
    S = np.full((len(r), D["n"]), np.nan); i = r.index.get_indexer(den[k]); ok = i >= 0; S[i[ok], mn[k][ok]] = spread.values[k][ok]; med = np.nanmedian(S, axis=1)[:, None]; S = np.where(np.isnan(S), med, S)
    O = D["O"][g]; c = (dl * (S / 2 / O + 1e-5)).sum(1) + zav * (S[:, -1] / 2 / O[:, -1] + 1e-5); return (r.lev * (r.hrube - c)).reindex(dny)


def main(nanecisto=False):
    od, do = T9.OD, (pd.Timestamp("2018-12-31") if nanecisto else T9.DO); o = {}
    if not nanecisto:
        for ds in ("ger40_1m", "nq_1m"):
            for n in ("S31-GER40", "S31"):
                SD.otevri(ds, "OOS", PREREG, n)
    A, B = T.noha_dax(pd.read_parquet(FX.S31 / "ger40_plny_1m_utc.parquet"), zprava_dle_ny=True), T.noha_nq(); rez = lambda x: x[(x.index >= od) & (x.index <= do)]
    # A. samotný DAX, přesně jako S29 (bez pravidla zpráv)
    R = T9.dny("GER40", pd.read_parquet(FX.S31 / "ger40_plny_1m_utc.parquet")); c1 = rez(T9.cisty(R, BP)); o["A_dax"] = T9.hodnot("GER40", c1, rez(T9.cisty(R, 2 * BP)), rez(T9.cisty(R, 0.1, SPREAD / 2)), T9.nq_s14f())
    o["A_dax"]["hruby"] = round(M.sh(rez(T9.cisty(R))), 3); d0, d1 = FX.DIRA; v = lambda x: x[(x.index >= d0) & (x.index <= d1)]
    # B. S30 proti S14f na všech dnech
    dny = A[1].index.union(B[1].index); dny = dny[(dny >= od) & (dny <= do)]
    for rezim in ("dnes", "body"):
        s, f, x = (T.slozeni(A, B, w, rezim, dny) for w in (T.VAHY, (0.0, 1.0), (1.0, 0.0))); q = o[rezim] = {}
        for nm, m in (("vse", dny >= od), ("od2019", dny >= T9.PUL), ("doplneno_6_2020_12_2023", (dny >= d0) & (dny <= d1))):
            if m.sum() > 60:
                q[nm] = {"S30": T.popis(s[m]), "S14f": T.popis(f[m]), "DAX": T.popis(x[m])}
        if rezim == "dnes":
            q["korelace_noh"] = round(float(f.r.corr(x.r)), 3); q["rozdil_sharpe"] = rozdil(s.r.values, f.r.values); m = dny >= T9.PUL if not nanecisto else dny >= od; q["rozdil_sharpe_od2019"] = rozdil(s.r.values[m], f.r.values[m])
            stary = PO.konstanta(1.25, 0.75); pa = lambda y, akt, c: (y.mean() - c * y.std() / np.sqrt(252)) / akt.mean(); da, db = pa(x.r, x.akt_a, T.SR_SRAZKA[0]), pa(f.r, f.akt_b, T.SR_SRAZKA[1])
            q["sance_do_roka"] = {"S14f_stary_plan": T.sance(f, stary), "S14f_nova_pravidla": T.sance(f, PO.velikost), "S30_nova_pravidla": T.sance(s, PO.velikost)}
            q["sance_po_srazce"] = {"S14f_stary_plan": T.sance(f, stary, 0, db), "S14f_nova_pravidla": T.sance(f, PO.velikost, 0, db), "S30_nova_pravidla": T.sance(s, PO.velikost, da * T.VAHY[0], db * T.VAHY[1])}
            q["roky"] = {int(y): dict(S30=round(M.sh(g.r), 2), S14f=round(M.sh(f.r[g.index]), 2), DAX=round(M.sh(x.r[g.index]), 2)) for y, g in s.groupby(s.index.year)}; vyst = s.assign(s14f=f.r, dax=x.r)
    # informace: zpoždění, skutečný spread, FXOpen proti HistData
    D, r, P = A; o["info_zpozdeni_DAX"] = {k: {nm: round(M.sh(T.slozeni((D, r, zpozdeni(P, k)), B, (1.0, 0.0), "dnes", dd).r), 3) for nm, dd in (("vse", dny), ("od2019", dny[dny >= T9.PUL])) if len(dd)} for k in (0, 1, 2, 5)}
    fx = pd.read_parquet(FX.S31 / "ger40_fxopen_1m_utc.parquet")
    if not nanecisto:
        z = fx[["o", "h", "l", "c"]].copy(); z["v"] = 1.0; z["c_raw"] = z.c; z["kontrakt"] = 1; Rf = T9.dny("GER40", z); a = rez(T9.cisty(Rf, BP)); b = T9.cisty(T9.dny("GER40"), BP); j = pd.concat([a, b], axis=1).dropna(); j = j[(j.index <= do)]
        F = M.matice(z, "Europe/Berlin", 540, 1050, min_podil=0.9, tol_start=5); rf, Pf = M.rada(F, T9.CLEN, objem=False); rs = noha_naklady((F, rf, Pf), fx.spread_o.clip(lower=0), a.index)
        o["info_fxopen"] = dict(spolecne_dny=len(j), korelace=round(float(j.corr().iloc[0, 1]), 3), sharpe_fxopen=round(M.sh(j.iloc[:, 0]), 3), sharpe_histdata=round(M.sh(j.iloc[:, 1]), 3),
                                cely_fxopen={"dni": len(a), "sharpe_nas_naklad": round(M.sh(a), 3), "sharpe_skutecny_spread": round(M.sh(rs.dropna()), 3), "hruby": round(M.sh(rez(T9.cisty(Rf))), 3)})
    p, q = o["dnes"], o["body"]; w = [t for t in ("vse", "od2019") if t in p]; g = lambda t, k, e=p: (e[t]["S30"][k], e[t]["S14f"][k])
    o["krit_B"] = dict(k1=all(g(t, "sharpe", e)[0] > g(t, "sharpe", e)[1] for t in w for e in (p, q)), k2=all(np.less_equal(*g(t, "max_dd_pri_1pct_vol")) for t in w), k3=all(np.less(*g(t, "ztratove_mesice")) for t in w),
                       sance_klice=list(p["sance_po_srazce"]["S30_nova_pravidla"]))
    if nanecisto:
        print("nanečisto doběhlo, klíče:", list(o), o["krit_B"]["sance_klice"]); return
    kl = next(k for k in o["krit_B"].pop("sance_klice") if k in ("opak", "s_opakovanim", "projde_opak", "p_opak")); e = p["sance_po_srazce"]; o["krit_B"]["k4"] = e["S30_nova_pravidla"][kl] >= e["S14f_nova_pravidla"][kl] + 2
    o["A_proslo"], o["B_proslo"] = o["A_dax"]["proslo"], all(o["krit_B"].values())
    o["strazce_DAX"] = SD.zapis("S31-GER40", "ger40_1m", "OOS", PREREG, c1.dropna().values); o["strazce_S30"] = SD.zapis("S31", "nq_1m", "OOS", PREREG, vyst.r.values)
    vyst.to_csv(K / "vysledky/s31_dny.csv"); t = json.dumps(cl(o), indent=1, ensure_ascii=False, default=float); (K / "vysledky/s31_vysledky.json").write_text(t); print(t)


if __name__ == "__main__":
    main("nanecisto" in sys.argv[1:])
