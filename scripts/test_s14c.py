"""Test S14c: S14 na NQ + varianty A (velikost podle síly dne), B (dny zpráv), C (posun stopu do zisku).
Předregistrace docs/strategie-s14c-prereg.md (zamčená commitem před během). Holdout 2025-12..2026-11 se NEČTE (filtr při čtení).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.dataset as ds

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14  # noqa: E402

OUT = K / "vysledky"
DATA = "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet"
TICK = 0.25
IS_END = pd.Timestamp("2018-12-31"); OOS_END = pd.Timestamp("2025-11-30"); HALF = pd.Timestamp("2022-06-30")
N_LIST = (116, 150, 500)
DEC = list(range(600, 931, 30))
BE_TRIG, BE_LOCK = 0.010, 0.005  # varianta C: Duyova čísla
rng = np.random.default_rng(1415)


def nacti():
    """Čtení s filtrem data – holdout se vůbec nenačte do paměti (oprava z auditu)."""
    t = ds.dataset(DATA).to_table(filter=ds.field("ts_event") < pd.Timestamp("2025-12-01", tz="UTC"))
    m = t.to_pandas()
    if "ts_event" in m.columns:
        m = m.set_index("ts_event")
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[m.den <= OOS_END]


def den(o, h, l, c, v, cr, sig, pc, ticky, cfd_side, be, zp=0):
    """Kopie logiky s14.den_obchody + volitelný posun stopu (be). Vrací obchody s detaily.
    cfd_side = přirážka v ticích na vstupu i výstupu (samostatná zátěž CFD)."""
    O0 = o[0]
    ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3
    cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    obch = []
    poz = 0; vst = 0.0; vi = 0; stop = None

    def zavri(i_exit, px, duvod):
        nonlocal poz, stop
        seg = l[vi:i_exit + 1] if poz == 1 else h[vi:i_exit + 1]
        adv = float(((seg / vst - 1) * poz).min())
        g = (px / vst - 1) * poz
        cost = (2 * ticky + 2 * cfd_side) * TICK / cr[vi]
        obch.append(dict(smer=poz, vi=vi, vst=vst, x=abs(vst / pc - 1), g=g, n=g - cost, adv=adv - (ticky + cfd_side) * TICK / cr[vi],
                         duvod=duvod))
        poz = 0; stop = None

    def be_kontrola(a, b):
        """Minutová kontrola posunu stopu v minutách a..b-1 (jen varianta C). Vrátí True, když stop zavřel obchod."""
        nonlocal stop
        for j in range(a, b):
            if poz == 0:
                return False
            if stop is not None:
                if poz == 1 and l[j] <= stop:
                    px = min(stop, o[j]) - TICK  # gap přes stop → open, jinak stop −1 tick
                    zavri(j, px, "be_stop"); return True
                if poz == -1 and h[j] >= stop:
                    px = max(stop, o[j]) + TICK
                    zavri(j, px, "be_stop"); return True
            if stop is None:
                if poz == 1 and h[j] >= vst * (1 + BE_TRIG):
                    stop = vst * (1 + BE_LOCK)
                    if l[j] <= stop:  # soud úprava 5: stejná minuta → počítá se stop
                        zavri(j, stop - TICK, "be_stop"); return True
                elif poz == -1 and l[j] <= vst * (1 - BE_TRIG):
                    stop = vst * (1 - BE_LOCK)
                    if h[j] >= stop:
                        zavri(j, stop + TICK, "be_stop"); return True
        return False

    posledni = 0
    for T in DEC:
        k = T - 570 - 1
        if be and poz != 0:
            be_kontrola(posledni, k + 1)
        px = c[k]
        ex = min(k + 1 + zp, 389)
        if poz == 1 and px < max(ub[k], vwap[k]):
            zavri(ex, o[ex], "signal")
        elif poz == -1 and px > min(lb[k], vwap[k]):
            zavri(ex, o[ex], "signal")
        if poz == 0 and T <= 930:
            if px > ub[k]:
                poz = 1; vst = o[ex]; vi = ex
            elif px < lb[k]:
                poz = -1; vst = o[ex]; vi = ex
        posledni = ex
    if poz != 0 and be:
        be_kontrola(posledni, 389)
    if poz != 0:
        zavri(389, c[389], "konec")
    return obch


def beh(D, ticky=1.5, cfd_side=0.0, be=False, zp=0):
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
        ob = den(O[i], H[i], L[i], C[i], V[i], CR[i], sig, C[i - 1, -1], ticky, cfd_side, be, zp)
        for t in ob:
            t.update(den=dny[i], lev=lev)
        rows.append(dict(den=dny[i], lev=lev, ob=ob))
    return rows


def denni(rows, mult_obchod=None, mult_den=None, k=1.0):
    """Denní výsledek účtu: Σ min(4, lev·k·násobek) · čistý výnos obchodu. Nejhorší bod ≈ součet nejhorších bodů obchodů."""
    r, rmin, akt, idx = [], [], [], []
    for d in rows:
        md = mult_den(d["den"]) if mult_den else 1.0
        tot = 0.0; worst = 0.0
        for t in d["ob"]:
            mo = mult_obchod(t) if mult_obchod else 1.0
            e = min(4.0, d["lev"] * k * md * mo)
            worst = min(worst, tot + e * t["adv"])
            tot += e * t["n"]
        r.append(tot); rmin.append(min(worst, tot)); akt.append(len(d["ob"]) > 0); idx.append(d["den"])
    ix = pd.DatetimeIndex(idx)
    return pd.Series(r, ix), pd.Series(rmin, ix), pd.Series(akt, ix)


def k_ftmo(fn):
    k = 1.0
    for _ in range(30):
        r = fn(k)[0]
        k *= 0.004 / r[r.index <= IS_END].std()
    return k


def boot_p(a, b, n=10000, blok=20):
    """Stacionární blokový bootstrap rozdílu Sharpe (a − b) na stejných dnech; p = podíl ≤ 0."""
    a = np.asarray(a, float); b = np.asarray(b, float); T = len(a)
    dif = np.empty(n)
    for s in range(n):
        kusy = []; i = 0
        while i < T:
            st = rng.integers(0, T); L = int(rng.geometric(1 / blok))
            kusy.append((st + np.arange(L)) % T); i += L
        idx = np.concatenate(kusy)[:T]
        dif[s] = s14.sharpe(a[idx]) - s14.sharpe(b[idx])
    return float((dif <= 0).mean())


def main():
    m = nacti()
    D = s14.matice(m)
    del m
    kal = pd.read_csv(K / "config" / "kalendar_historie.csv")
    kal = kal[kal.typ.isin(["CPI", "NFP"]) | ((kal.typ == "FOMC") & (kal.datum >= "2013-01-01"))]  # soud úprava 4
    zpravy = set(pd.to_datetime(kal.datum))

    base_rows = beh(D)
    c_rows = beh(D, be=True)
    # kontrola: základ = S14 (vysledky/s14_dny.csv)
    ref = pd.read_csv(OUT / "s14_dny.csv", parse_dates=["den"]).set_index("den")
    rb = denni(base_rows)[0]
    chk = (rb - (ref.lev * ref.ciste).reindex(rb.index)).abs().max()
    res = {"kontrola_shody_se_S14_max_rozdil": float(chk)}

    xs = np.array([t["x"] for d in base_rows if d["den"] <= IS_END for t in d["ob"]])
    q1, q2 = np.quantile(xs, [1 / 3, 2 / 3])
    res["A_hranice_tretin_IS"] = [float(q1), float(q2)]
    raw = lambda t: 1.5 if t["x"] > q2 else (0.5 if t["x"] <= q1 else 1.0)  # noqa: E731
    cA = 1.0 / np.mean([raw(t) for d in base_rows if d["den"] <= IS_END for t in d["ob"]])  # soud úprava 2
    mA = lambda t: cA * raw(t)  # noqa: E731
    res["A_c_normalizace"] = round(float(cA), 4)
    # soud úprava 1: kritérium 0 – na IS horní třetina > dolní (čistý bp/obchod)
    tis = [t for d in base_rows if d["den"] <= IS_END for t in d["ob"]]
    hor = np.mean([t["n"] for t in tis if t["x"] > q2]) * 1e4; dol = np.mean([t["n"] for t in tis if t["x"] <= q1]) * 1e4
    res["A_krit0"] = dict(horni_bp=round(float(hor), 2), dolni_bp=round(float(dol), 2), splneno=bool(hor > dol))
    # soud úprava 4: počet obchodů ve dnech zpráv (před výpočtem Sharpe)
    nz = lambda a, b: sum(len(d["ob"]) for d in base_rows if d["den"] in zpravy and a < d["den"] <= b)  # noqa: E731
    res["B_obchody_dny_zprav"] = dict(IS=nz(pd.Timestamp("2000-01-01"), IS_END), OOS=nz(IS_END, OOS_END))
    print("predbezne:", res, flush=True)
    mB = lambda d: 1.5 if d in zpravy else 1.0  # noqa: E731

    var = {"zaklad": (base_rows, None, None), "A": (base_rows, mA, None), "B": (base_rows, None, mB), "C": (c_rows, None, None)}
    serie = {}
    for nm, (rows, mo, md) in var.items():
        kk = k_ftmo(lambda k, rows=rows, mo=mo, md=md: denni(rows, mo, md, k))
        r, rmin, akt = denni(rows, mo, md, kk)
        serie[nm] = (r, rmin, akt, kk)

    per = lambda s, nm: {"IS": s[s.index <= IS_END], "OOS": s[s.index > IS_END],  # noqa: E731
                         "OOS_1": s[(s.index > IS_END) & (s.index <= HALF)], "OOS_2": s[s.index > HALF]}[nm]
    rozhoduje = {"A": "IS", "B": "OOS", "C": "OOS"}
    druhy = {"A": "OOS", "B": "IS", "C": "IS"}
    zb = serie["zaklad"][0]
    res["zaklad"] = {p: round(s14.sharpe(per(zb, p)), 3) for p in ("IS", "OOS", "OOS_1", "OOS_2")}
    akt0 = serie["zaklad"][2]
    r0 = per(zb, "OOS").values; rm0 = per(serie["zaklad"][1], "OOS").values; a0 = per(akt0, "OOS").values
    res["zaklad"]["ftmo_12m"] = round(float(s14.mc_ftmo(r0, np.minimum(rm0, r0), a0, 100000, 20, 252, 1)), 4)

    for nm in ("A", "B", "C"):
        r, rmin, akt, kk = serie[nm]
        o = {"k": round(kk, 4)}
        for p in ("IS", "OOS", "OOS_1", "OOS_2"):
            o[f"sharpe_{p}"] = round(s14.sharpe(per(r, p)), 3)
        p1 = rozhoduje[nm]; p2 = druhy[nm]
        o["krit1_zlepseni"] = round(o[f"sharpe_{p1}"] - res["zaklad"][p1], 3)
        o["krit1_p"] = boot_p(per(r, p1).values, per(zb, p1).values)
        o["krit2_druhy_vzorek_zlepseni"] = round(o[f"sharpe_{p2}"] - res["zaklad"][p2], 3)
        rows, mo, md = (c_rows if nm == "C" else base_rows), (mA if nm == "A" else None), (mB if nm == "B" else None)
        for zn, kw in (("naklady_2x", dict(ticky=3.0)), ("cfd", dict(cfd_side=3.0))):
            rr = beh(D, be=(nm == "C"), **kw)
            o[f"krit3_{zn}_OOS"] = round(s14.sharpe(per(denni(rr, mo, md, kk)[0], "OOS")), 3)
        ro = per(r, "OOS").values; rmo = per(rmin, "OOS").values; ao = per(akt, "OOS").values
        o["krit5_ftmo_12m"] = round(float(s14.mc_ftmo(ro, np.minimum(rmo, ro), ao, 100000, 20, 252, 1)), 4)
        for n in N_LIST:
            dv, lat = s14.dsr(ro, n)
            o[f"krit6_dsr_N{n}"] = round(dv, 3); o[f"latka_N{n}"] = round(lat, 2)
        tr = pd.DataFrame([t for d in (c_rows if nm == "C" else base_rows) if d["den"] > IS_END for t in d["ob"]])
        o["obchodu_OOS"] = len(tr); o["win_OOS"] = round(float((tr.n > 0).mean()), 4)
        o["vyhra_ztrata"] = round(float(tr.n[tr.n > 0].mean() / -tr.n[tr.n <= 0].mean()), 3)
        if nm == "C":
            o["be_stop_spusten"] = int((tr.duvod == "be_stop").sum())
        # krit 8: alfa vůči intradennímu long-only (open 9:31 → close 15:59, stejná páka)
        dny, O, H, L, C, V, CR, KON = D
        lo = pd.Series(C[:, -1] / O[:, 1] - 1, index=dny).reindex(r.index)
        lev = pd.Series([d["lev"] for d in base_rows], index=pd.DatetimeIndex([d["den"] for d in base_rows]))
        y = per(r, "OOS"); x = (lo * lev * kk).reindex(y.index).fillna(0)
        X = np.column_stack([np.ones(len(x)), x.values]); b, *_ = np.linalg.lstsq(X, y.values, rcond=None)
        e = y.values - X @ b; se = np.sqrt((e @ e) / (len(e) - 2) * np.linalg.inv(X.T @ X)[0, 0])
        o["krit8_alfa_t"] = round(float(b[0] / se), 2)
        k1 = o["krit1_zlepseni"] > 0 and o["krit1_p"] < 0.10
        k2 = o["krit2_druhy_vzorek_zlepseni"] > 0
        k3 = o["krit3_naklady_2x_OOS"] > 0 and o["krit3_cfd_OOS"] > 0
        k4 = o["sharpe_OOS_1"] > 0 and o["sharpe_OOS_2"] > 0
        k5 = o["krit5_ftmo_12m"] >= res["zaklad"]["ftmo_12m"] + 0.10
        k6 = o["krit6_dsr_N150"] >= 0.95  # soud úprava 7: rozhoduje N = 150
        kr = dict(k1=k1, k2=k2, k3=k3, k4=k4, k5=k5, k6=k6)
        if nm == "A":
            kr["k1"] = o["krit1_zlepseni"] > 0 and o["krit1_p"] < 0.05
            kr["k0"] = res["A_krit0"]["splneno"]
            def expo(rows_, mo_, kk_, per_):
                e_v = [min(4.0, d["lev"] * kk_ * mo_(t)) for d in rows_ if per_(d["den"]) for t in d["ob"]]
                e_b = [min(4.0, d["lev"] * kk_) for d in rows_ if per_(d["den"]) for t in d["ob"]]
                cap = np.mean([d["lev"] * kk_ * mo_(t) >= 4.0 for d in rows_ if per_(d["den"]) for t in d["ob"]])
                return float(np.mean(e_v) / np.mean(e_b)), float(cap)
            o["expozice_IS"], o["strop_IS"] = expo(base_rows, mA, kk, lambda d: d <= IS_END)
            o["expozice_OOS"], o["strop_OOS"] = expo(base_rows, mA, kk, lambda d: d > IS_END)
            kr["k_expozice"] = 0.95 <= o["expozice_IS"] <= 1.05
        if nm == "B":
            kr["k_vyhodnotitelne"] = res["B_obchody_dny_zprav"]["OOS"] >= 100
        if nm in ("A", "B"):
            ro_s = per(r, "OOS")
            o["krit9_bez_10_nejlepsich"] = round(s14.sharpe(ro_s.drop(ro_s.nlargest(10).index)), 3)
            kr["k9"] = o["krit9_bez_10_nejlepsich"] > 0
            for zp in (1, 5):
                rz = beh(D, zp=zp)
                o[f"krit10_zpozdeni_{zp}"] = round(s14.sharpe(per(denni(rz, mo, md, kk)[0], "OOS")), 3)
            kr["k10"] = o["krit10_zpozdeni_1"] > 0 and o["krit10_zpozdeni_5"] > 0
        tr_bp = pd.DataFrame([dict(n=t["n"] * (mo(t) if mo else 1.0) * (md(d["den"]) if md else 1.0))
                              for d in (c_rows if nm == "C" else base_rows) if d["den"] > IS_END for t in d["ob"]])
        o["ciste_bp_obchod_OOS_vazene"] = round(float(tr_bp.n.mean() * 1e4), 2)
        o["kriteria"] = kr
        o["verdikt"] = "PROŠLA" if all(kr.values()) else f"NEPROŠLA ({sum(kr.values())}/{len(kr)})"
        if nm == "C":
            o["ftmo_rozdil_proti_zakladu"] = round(o["krit5_ftmo_12m"] - res["zaklad"]["ftmo_12m"], 4)
        res[nm] = o
    (OUT / "s14c_vysledky.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
