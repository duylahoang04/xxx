"""Test S14b: „pásmo šumu“ na NQ + ES, velikost pro FTMO. Předregistrace docs/strategie-s14b-prereg.md (commit acf28a0).
Pravidla obchodu převzata z scripts/test_s14_noise_area.py beze změny (den_obchody je kopie s navíc vráceným časem vstupu
a výnosem od včerejšího close; logika vstupu/výstupu/nákladů je stejná). Holdout se nečte (NQ filtr, ES samostatný soubor).
Spuštění: python scripts/test_s14b.py  (ES: /mnt/project-files/data/s14b/es_1m_bez_holdoutu.parquet)
"""
import json, os
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
import sys; sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14

NQ = os.environ.get("NQ_PARQUET", "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet")
ES = os.environ.get("ES_PARQUET", "/mnt/project-files/data/s14b/es_1m_bez_holdoutu.parquet")
TICK = 0.25; TICKY = 1.5; CFD_EXTRA = 3.0
IS_END = pd.Timestamp("2018-12-31"); OOS_END = pd.Timestamp("2025-11-30"); HALF = pd.Timestamp("2022-06-30")
POZ = pd.Timestamp("2024-06-01")
DEC = s14.DEC
rng = np.random.default_rng(14142)


def nacti(cesta):
    m = pd.read_parquet(cesta)
    if "c_raw" not in m.columns:  # ES z Databento: surové ceny, kontrakt = instrument_id
        if "ts_event" in m.columns:
            m = m.set_index("ts_event")
        m = pd.DataFrame({"o": m.open, "h": m.high, "l": m.low, "c": m.close, "v": m.volume,
                          "c_raw": m.close, "kontrakt": m.instrument_id}, index=pd.DatetimeIndex(m.index))
        if m.index.tz is None:
            m.index = m.index.tz_localize("UTC")
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[m.den <= OOS_END]


def den_obchody(o, h, l, c, v, cr, sig, pc, zp, cfd, ticky):
    O0 = o[0]
    ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3
    cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    st = dict(poz=0, vst=0.0, vst_i=0, T=0, rrod=0.0, kh=0.0, kn=0.0, worst=0.0)
    obch = []

    def zavri(i_exit, px, extra):
        poz, vst, vi = st["poz"], st["vst"], st["vst_i"]
        seg = l[vi:i_exit + 1] if poz == 1 else h[vi:i_exit + 1]
        adv = (seg / vst - 1) * poz
        st["worst"] = min(st["worst"], st["kn"] + adv.min() - (ticky * TICK / cr[vi]))
        g = (px / vst - 1) * poz
        cost = (2 * ticky + extra) * TICK / cr[vi]
        st["kh"] += g; st["kn"] += g - cost
        obch.append((poz, g, g - cost, st["T"], st["rrod"]))
        st["poz"] = 0

    for T in DEC:
        k = T - 570 - 1
        px = c[k]
        ex = min(k + 1 + zp, 389)
        if st["poz"] == 1 and px < max(ub[k], vwap[k]):
            zavri(ex, o[ex], cfd)
        elif st["poz"] == -1 and px > min(lb[k], vwap[k]):
            zavri(ex, o[ex], cfd)
        if st["poz"] == 0 and T <= 930:
            if px > ub[k] or px < lb[k]:
                st.update(poz=1 if px > ub[k] else -1, vst=o[ex], vst_i=ex, T=T, rrod=px / pc - 1)
    if st["poz"] != 0:
        zavri(389, c[389], cfd)
    st["worst"] = min(st["worst"], st["kn"])
    return st["kh"], st["kn"], st["worst"], obch


def beh(D, zp=0, cfd=0.0, naklad_x=1.0):
    dny, O, H, L, C, V, CR, KON = D
    nd = len(dny)
    rel = np.abs(C / O[:, :1] - 1)
    dret = np.full(nd, np.nan)
    stejny = np.array([KON[i][0] == KON[i - 1][1] and KON[i][0] == KON[i][1] for i in range(1, nd)])
    dret[1:] = np.where(stejny, C[1:, -1] / C[:-1, -1] - 1, np.nan)  # jen uvnitř jednoho kontraktu
    rows, trades = [], []
    for i in range(15, nd):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1] or KON[i][0] != KON[i][1]:
            continue
        if (dny[i] - dny[i - 14]).days > 40:
            continue
        sig = rel[i - 14:i].mean(0)
        x = dret[i - 14:i]; x = x[~np.isnan(x)]
        if len(x) < 10:
            continue
        sd = x.std(ddof=1)
        lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        gh, gn, w, ob = den_obchody(O[i], H[i], L[i], C[i], V[i], CR[i], sig, C[i - 1, -1], zp, cfd, TICKY * naklad_x)
        lo = C[i, -1] / O[i, 1] - 1 - 2 * TICKY * TICK / CR[i, 1]
        rows.append(dict(den=dny[i], hrube=gh, ciste=gn, worst=w, n=len(ob), sd=sd, lev=lev, long_only=lo))
        for p, g, nn, T, rr in ob:
            trades.append(dict(den=dny[i], smer=p, hrube=g, ciste=nn, T=T, rrod=rr, lev=lev))
    return pd.DataFrame(rows).set_index("den"), pd.DataFrame(trades)


def portfolio(a, b, col="ciste", ka=1.0, kb=1.0):
    ra = (np.minimum(4.0, a.lev * ka) * a[col]).rename("a")
    rb = (np.minimum(4.0, b.lev * kb) * b[col]).rename("b")
    d = pd.concat([ra, rb], axis=1).fillna(0.0)
    return 0.5 * (d.a + d.b)


def main():
    res = {}
    DN = s14.matice(nacti(NQ)); DE = s14.matice(nacti(ES))
    res["dny_v_datech"] = dict(NQ=len(DN[0]), ES=len(DE[0]), ES_prvni=str(DE[0][0].date()), ES_posledni=str(DE[0][-1].date()))
    bn, tn = beh(DN); be, te = beh(DE)
    tn["trh"] = "NQ"; te["trh"] = "ES"
    P = portfolio(bn, be)
    oos = lambda s: s[(s.index > IS_END)]
    per = {"IS": lambda s: s[s.index <= IS_END], "OOS": oos,
           "OOS_1": lambda s: s[(s.index > IS_END) & (s.index <= HALF)], "OOS_2": lambda s: s[s.index > HALF],
           "po_zverejneni_2024-06+": lambda s: s[s.index >= POZ]}
    for nm, f in per.items():
        for trh, r in (("NQ", bn.lev * bn.ciste), ("ES", be.lev * be.ciste), ("portfolio", P)):
            x = f(r)
            res[f"{nm} {trh}"] = dict(dnu=len(x), sharpe=round(s14.sharpe(x), 3), t=round(s14.tstat(x), 2),
                                     rocne=round(float((1 + x).prod() ** (252 / len(x)) - 1), 4))
    for trh, t in (("NQ", tn), ("ES", te)):
        to = t[t.den > IS_END]
        res[f"obchody OOS {trh}"] = dict(n=len(to), win=round(float((to.ciste > 0).mean()), 4),
                                        bp_hrube=round(float(to.hrube.mean() * 1e4), 2), bp_ciste=round(float(to.ciste.mean() * 1e4), 2))
    res["korelace_OOS_denni_NQ_ES"] = round(float(pd.concat([oos(bn.lev * bn.ciste), oos(be.lev * be.ciste)], axis=1).dropna().corr().iloc[0, 1]), 3)
    # zátěže
    for nm, kw in (("naklady_2x", dict(naklad_x=2.0)), ("cfd", dict(cfd=CFD_EXTRA)), ("zpozdeni_1", dict(zp=1)), ("zpozdeni_5", dict(zp=5))):
        x = oos(portfolio(beh(DN, **kw)[0], beh(DE, **kw)[0]))
        res[nm] = dict(sharpe=round(s14.sharpe(x), 3), t=round(s14.tstat(x), 2))
    # permutace směru (vážená stejně jako portfolio)
    T = pd.concat([tn, te]); T = T[T.den > IS_END]
    w = 0.5 * T.lev.values; g = T.hrube.values; c = (T.hrube - T.ciste).values
    real = (w * (g - c)).mean()
    perm = np.array([(w * (rng.choice([-1.0, 1.0], len(g)) * g - c)).mean() for _ in range(10000)])
    res["perm_p"] = float(((perm >= real).sum() + 1) / (len(perm) + 1))
    po = oos(P)
    for N in (112, 150):
        d, sr0 = s14.dsr(po.values, N); res[f"dsr_N{N}"] = dict(dsr=round(d, 4), lat_nahody=round(sr0, 3))
    # mechanismus
    T["bp"] = T.ciste * 1e4
    rano = T[T["T"] <= 690].bp.mean(); vecer = T[T["T"] >= 840].bp.mean()
    q = T.rrod.abs(); lo3, hi3 = q.quantile(1 / 3), q.quantile(2 / 3)
    opex = T.den.apply(lambda d: d.weekday() == 4 and 15 <= d.day <= 21)
    res["mechanismus"] = dict(bp_10_00_11_30=round(rano, 2), bp_14_00_15_30=round(vecer, 2),
                              bp_long=round(T[T.smer == 1].bp.mean(), 2), bp_short=round(T[T.smer == -1].bp.mean(), 2),
                              bp_rrod_horni_tretina=round(T[q >= hi3].bp.mean(), 2), bp_rrod_dolni_tretina=round(T[q <= lo3].bp.mean(), 2),
                              bp_opex=round(T[opex].bp.mean(), 2), bp_ostatni=round(T[~opex].bp.mean(), 2),
                              n_rano=int((T["T"] <= 690).sum()), n_vecer=int((T["T"] >= 840).sum()))
    # bez 10 nejlepších dnů, long-only
    res["bez_10_nejlepsich"] = round(s14.sharpe(po.drop(po.nlargest(10).index)), 3)
    lo = oos(portfolio(bn, be, "long_only"))
    res["long_only_intraday"] = round(s14.sharpe(lo), 3)
    # FTMO: měřítko k z IS na denní vol portfolia 0,40 %
    k = 1.0
    for _ in range(30):
        k *= 0.004 / portfolio(bn, be, ka=k, kb=k)[lambda s: s.index <= IS_END].std()
    pf = portfolio(bn, be, ka=k, kb=k); pw = portfolio(bn, be, "worst", ka=k, kb=k)
    r = oos(pf).values; rmin = np.minimum(oos(pw).values, r)
    akt = (oos(pd.concat([bn.n, be.n], axis=1).fillna(0).sum(1)) > 0).values
    sh = r[akt].mean()
    r0 = r.copy(); r0[akt] -= sh; rm0 = rmin.copy(); rm0[akt] -= sh
    rh = r.copy(); rh[akt] -= sh / 2; rmh = rmin.copy(); rmh[akt] -= sh / 2
    res["ftmo"] = dict(k=round(float(k), 4), denni_vol_IS=round(float(pf[pf.index <= IS_END].std()), 5),
                       denni_vol_OOS=round(float(r.std()), 5), nejhorsi_den_OOS=round(float(rmin.min()), 4),
                       max_dd_OOS=round(float((1 - (1 + oos(pf)).cumprod() / (1 + oos(pf)).cumprod().cummax()).max()), 4))
    for okno, paths in ((2520, 100000), (252, 100000), (126, 100000)):
        res["ftmo"][f"okno_{okno}"] = dict(pass_=s14.mc_ftmo(r, rmin, akt, paths, 20, okno, 1),
                                          bez_vyhody=s14.mc_ftmo(r0, rm0, akt, paths, 20, okno, 2),
                                          polovicni_vyhoda=s14.mc_ftmo(rh, rmh, akt, paths, 20, okno, 3))
    s = res; m = s["mechanismus"]; f = s["ftmo"]
    kr = {
        "1 ES OOS Sharpe>=0,7 a t>=2": s["OOS ES"]["sharpe"] >= 0.7 and s["OOS ES"]["t"] >= 2,
        "2 portfolio OOS Sharpe>=1 a t>=2,5": s["OOS portfolio"]["sharpe"] >= 1.0 and s["OOS portfolio"]["t"] >= 2.5,
        "3 2x naklady a CFD >0": s["naklady_2x"]["sharpe"] > 0 and s["cfd"]["sharpe"] > 0,
        "4 poloviny >0 portfolio i ES": min(s["OOS_1 portfolio"]["sharpe"], s["OOS_2 portfolio"]["sharpe"], s["OOS_1 ES"]["sharpe"], s["OOS_2 ES"]["sharpe"]) > 0,
        "5 zpozdeni 1 a 5 >0": s["zpozdeni_1"]["sharpe"] > 0 and s["zpozdeni_5"]["sharpe"] > 0,
        "6 permutace p<0,05": s["perm_p"] < 0.05,
        "7 DSR N112 >=0,95": s["dsr_N112"]["dsr"] >= 0.95,
        "8 FTMO bez limitu >=60 % a +20 p.b. a vol 0,3-0,5 %": f["okno_2520"]["pass_"] >= 0.60 and f["okno_2520"]["pass_"] >= f["okno_2520"]["bez_vyhody"] + 0.20 and 0.003 <= f["denni_vol_OOS"] <= 0.005,
        "9 mechanismus a+b+c": m["bp_14_00_15_30"] >= m["bp_10_00_11_30"] and m["bp_long"] > 0 and m["bp_short"] > 0 and m["bp_rrod_horni_tretina"] > m["bp_rrod_dolni_tretina"],
        "10 bez 10 nej. dnu >0 a nad long-only": s["bez_10_nejlepsich"] > 0 and s["OOS portfolio"]["sharpe"] > s["long_only_intraday"],
    }
    res["kriteria"] = kr; res["proslo_1_10"] = f"{sum(kr.values())}/10 (11 = audit)"
    (OUT / "s14b_vysledky.json").write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False))
    pd.concat([tn, te]).to_csv(OUT / "s14b_obchody.csv", index=False)
    print(json.dumps(res, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
