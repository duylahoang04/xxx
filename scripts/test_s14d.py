"""Test S14d: D = S14 bez posuvného stopu (drží do 16:00), A2 = varianta A s normalizací efektivní expozice.
Předregistrace docs/strategie-s14d-prereg.md (zamčená commitem před během). Holdout se nečte (filtr při čtení v s14c.nacti).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14  # noqa: E402
import test_s14c as s14c  # noqa: E402

OUT = K / "vysledky"
IS_END, OOS_END, HALF = s14c.IS_END, s14c.OOS_END, s14c.HALF
TICK = 0.25
DEC = s14c.DEC
N_LIST = (118, 150, 200, 500)


def den(o, h, l, c, v, cr, sig, pc, ticky, cfd_side, trail, zp=0):
    """Jako s14c.den (bez posunu stopu). trail=False: po vstupu žádný výstup podle VWAP/pásma, drží do 15:59, max. 1 obchod denně."""
    O0 = o[0]
    ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3
    cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    obch = []; poz = 0; vst = 0.0; vi = 0; hotovo = False

    def zavri(i_exit, px, duvod):
        nonlocal poz
        seg = l[vi:i_exit + 1] if poz == 1 else h[vi:i_exit + 1]
        adv = float(((seg / vst - 1) * poz).min())
        g = (px / vst - 1) * poz
        cost = (2 * ticky + 2 * cfd_side) * TICK / cr[vi]
        obch.append(dict(smer=poz, vi=vi, vst=vst, x=abs(vst / pc - 1), g=g, n=g - cost,
                         adv=adv - (ticky + cfd_side) * TICK / cr[vi], duvod=duvod))
        poz = 0

    for T in DEC:
        k = T - 570 - 1
        px = c[k]; ex = min(k + 1 + zp, 389)
        if trail:
            if poz == 1 and px < max(ub[k], vwap[k]):
                zavri(ex, o[ex], "signal")
            elif poz == -1 and px > min(lb[k], vwap[k]):
                zavri(ex, o[ex], "signal")
        if poz == 0 and T <= 930 and not hotovo:
            if px > ub[k]:
                poz = 1; vst = o[ex]; vi = ex; hotovo = not trail
            elif px < lb[k]:
                poz = -1; vst = o[ex]; vi = ex; hotovo = not trail
    if poz != 0:
        zavri(389, c[389], "konec")
    return obch


def beh(D, ticky=1.5, cfd_side=0.0, trail=True, zp=0, jen_prvni=False):
    dny, O, H, L, C, V, CR, KON = D
    nd = len(dny)
    rel = np.abs(C / O[:, :1] - 1)
    dret = np.full(nd, np.nan); dret[1:] = C[1:, -1] / C[:-1, -1] - 1
    rows = []
    for i in range(15, nd):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1]:
            continue
        if (dny[i] - dny[i - 14]).days > 40:
            continue
        sig = rel[i - 14:i].mean(0)
        sd = np.nanstd(dret[i - 14:i], ddof=1)
        lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        ob = den(O[i], H[i], L[i], C[i], V[i], CR[i], sig, C[i - 1, -1], ticky, cfd_side, trail, zp)
        if jen_prvni:
            ob = ob[:1]
        for t in ob:
            t.update(den=dny[i], lev=lev)
        rows.append(dict(den=dny[i], lev=lev, ob=ob))
    return rows


def per(s, nm):
    return {"IS": s[s.index <= IS_END], "OOS": s[s.index > IS_END], "PO_ZVEREJNENI": s[s.index >= pd.Timestamp("2024-06-01")],
            "OOS_1": s[(s.index > IS_END) & (s.index <= HALF)], "OOS_2": s[s.index > HALF]}[nm]


def main():
    m = s14c.nacti()
    D = s14.matice(m)
    del m
    res = {}
    base = beh(D)
    ref = pd.read_csv(OUT / "s14_dny.csv", parse_dates=["den"]).set_index("den")
    rb = s14c.denni(base)[0]
    res["kontrola_shody_se_S14"] = float((rb - (ref.lev * ref.ciste).reindex(rb.index)).abs().max())

    kb = s14c.k_ftmo(lambda k: s14c.denni(base, None, None, k))
    zb, zmin, zakt = s14c.denni(base, None, None, kb)
    res["zaklad"] = {p: round(s14.sharpe(per(zb, p)), 3) for p in ("IS", "OOS", "OOS_1", "OOS_2")}
    ro = per(zb, "OOS").values
    res["zaklad"]["ftmo_12m"] = round(float(s14.mc_ftmo(ro, np.minimum(per(zmin, "OOS").values, ro), per(zakt, "OOS").values,
                                                         100000, 20, 252, 1)), 4)

    res["zaklad"]["nejhorsi_den_uctu_pct_k"] = round(float(per(zmin, "OOS").min() * 100), 2)
    res["zaklad"]["sharpe_PO_ZVEREJNENI"] = round(s14.sharpe(per(zb, "PO_ZVEREJNENI")), 3)
    # A2: násobky z S14c, konstanta c na efektivní expozici IS = základ
    q1, q2 = 0.005385848785100511, 0.008764848345058085
    raw = lambda t: 1.5 if t["x"] > q2 else (0.5 if t["x"] <= q1 else 1.0)  # noqa: E731
    tis = [t for d in base if d["den"] <= IS_END for t in d["ob"]]
    e_b = np.mean([min(4.0, t["lev"] * kb) for t in tis])
    c = 1.0
    for _ in range(50):
        e_a = np.mean([min(4.0, t["lev"] * kb * c * raw(t)) for t in tis])
        c *= e_b / e_a
    res["A2_c"] = round(float(c), 4)
    mA2 = lambda t: c * raw(t)  # noqa: E731

    nost = beh(D, trail=False)
    var = {"D": (nost, None, False), "A2": (base, mA2, True)}
    for nm, (rows, mo, trail) in var.items():
        o = {}
        kk = kb  # soud úprava 3: rozhoduje k základu
        k_vlastni = s14c.k_ftmo(lambda k, rows=rows, mo=mo: s14c.denni(rows, mo, None, k))
        r, rmin, akt = s14c.denni(rows, mo, None, kk)
        o["k"] = round(float(kk), 4); o["k_vlastni_0_40pct"] = round(float(k_vlastni), 4)
        for p in ("IS", "OOS", "OOS_1", "OOS_2", "PO_ZVEREJNENI"):
            o[f"sharpe_{p}"] = round(s14.sharpe(per(r, p)), 3)
        p1, p2 = ("IS", "OOS") if nm == "A2" else ("OOS", "IS")
        o["krit1_zlepseni"] = round(o[f"sharpe_{p1}"] - res["zaklad"][p1], 3)
        o["krit1_p"] = s14c.boot_p(per(r, p1).values, per(zb, p1).reindex(per(r, p1).index).fillna(0).values)
        o["krit2_zlepseni_druhy"] = round(o[f"sharpe_{p2}"] - res["zaklad"][p2], 3)
        for zn, kw in (("naklady_2x", dict(ticky=3.0)), ("cfd", dict(cfd_side=3.0))):
            rr = beh(D, trail=trail, **kw)
            o[f"krit3_{zn}"] = round(s14.sharpe(per(s14c.denni(rr, mo, None, kk)[0], "OOS")), 3)
        rv, rvmin, av = s14c.denni(rows, mo, None, k_vlastni)  # soud úprava 4: FTMO při vlastním k (0,40 % denní vol IS)
        fo = per(rv, "OOS").values
        o["krit5_ftmo_12m"] = round(float(s14.mc_ftmo(fo, np.minimum(per(rvmin, "OOS").values, fo), per(av, "OOS").values,
                                                        100000, 20, 252, 1)), 4)
        o["podil_strop_4x_OOS"] = round(float(np.mean([t["lev"] * k_vlastni * (mo(t) if mo else 1.0) >= 4.0
                                                      for d in rows if d["den"] > IS_END for t in d["ob"]])), 4)
        ro = per(r, "OOS").values
        for n in N_LIST:
            dv, lat = s14.dsr(ro, n)
            o[f"dsr_N{n}"] = round(dv, 3); o[f"latka_N{n}"] = round(lat, 2)
        rs = per(r, "OOS")
        o["krit7_bez_10"] = round(s14.sharpe(rs.drop(rs.nlargest(10).index)), 3)
        for zp in (1, 5):
            o[f"krit7_zpozdeni_{zp}"] = round(s14.sharpe(per(s14c.denni(beh(D, trail=trail, zp=zp), mo, None, kk)[0], "OOS")), 3)
        tr = pd.DataFrame([t for d in rows if d["den"] > IS_END for t in d["ob"]])
        o["obchodu_OOS"] = len(tr); o["win_OOS"] = round(float((tr.n > 0).mean()), 4)
        o["vyhra_ztrata"] = round(float(tr.n[tr.n > 0].mean() / -tr.n[tr.n <= 0].mean()), 3)
        o["nejhorsi_obchod_bp"] = round(float(tr.n.min() * 1e4), 1)
        o["nejhorsi_den_uctu_pct"] = round(float(per(rmin, "OOS").min() * 100), 2)
        o["dnu_pod_minus3pct"] = int((per(rmin, "OOS") <= -0.03).sum())
        o["max_dd_OOS"] = round(float((1 - (1 + rs).cumprod() / (1 + rs).cumprod().cummax()).max()), 4)
        kr = dict(k1=o["krit1_zlepseni"] > 0 and o["krit1_p"] < (0.05 if nm == "A2" else 0.10),
                  k2=o["krit2_zlepseni_druhy"] > 0, k3=o["krit3_naklady_2x"] > 0 and o["krit3_cfd"] > 0,
                  k4=o["sharpe_OOS_1"] > 0 and o["sharpe_OOS_2"] > 0,
                  k5=o["krit5_ftmo_12m"] >= res["zaklad"]["ftmo_12m"] + 0.10, k6=o["dsr_N150"] >= 0.95,
                  k7=o["krit7_bez_10"] > 0 and o["krit7_zpozdeni_1"] > 0 and o["krit7_zpozdeni_5"] > 0)
        if nm == "A2":
            ev = np.mean([min(4.0, t["lev"] * kk * mA2(t)) for t in tis]) / e_b
            o["expozice_IS"] = round(float(ev), 3)
            kr["k8"] = 0.95 <= ev <= 1.05
        o["kriteria"] = kr
        o["verdikt"] = "PROŠLA" if all(kr.values()) else f"NEPROŠLA ({sum(kr.values())}/{len(kr)})"
        if nm == "D":  # soud úprava 1: D bez verdiktu, jen předpověď a srovnání
            o["kriteria_informativne"] = o.pop("kriteria"); o.pop("verdikt")
            o["predpoved_splnena"] = bool(o["sharpe_OOS"] < 1.21 and o["nejhorsi_den_uctu_pct"] < res["zaklad"]["nejhorsi_den_uctu_pct_k"])
            prv = beh(D, jen_prvni=True)  # soud úprava 2
            rp = s14c.denni(prv, None, None, kb)[0]
            o["zaklad_jen_prvni_obchod"] = {p: round(s14.sharpe(per(rp, p)), 3) for p in ("IS", "OOS", "PO_ZVEREJNENI")}
        res[nm] = o
    # základ: stejné informační údaje pro srovnání s D
    trb = pd.DataFrame([t for d in base if d["den"] > IS_END for t in d["ob"]])
    res["zaklad"].update(win_OOS=round(float((trb.n > 0).mean()), 4),
                         vyhra_ztrata=round(float(trb.n[trb.n > 0].mean() / -trb.n[trb.n <= 0].mean()), 3),
                         nejhorsi_obchod_bp=round(float(trb.n.min() * 1e4), 1),
                         nejhorsi_den_uctu_pct=round(float(per(zmin, "OOS").min() * 100), 2),
                         dnu_pod_minus3pct=int((per(zmin, "OOS") <= -0.03).sum()),
                         max_dd_OOS=round(float((1 - (1 + per(zb, "OOS")).cumprod() / (1 + per(zb, "OOS")).cumprod().cummax()).max()), 4))
    (OUT / "s14d_vysledky.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
