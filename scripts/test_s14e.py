"""Test S14e: risk pravidla R1 (denní stop), R2 (riziko na ½ v propadu), R3 (pauza) jako překryv na S14 základ.
Předregistrace docs/strategie-s14e-prereg.md (zámek commitem před během). Holdout se nečte (s14c.nacti)."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14  # noqa: E402
import test_s14c as s14c  # noqa: E402
import test_s14d as s14d  # noqa: E402

OUT = K / "vysledky"
IS_END, HALF = s14c.IS_END, s14c.HALF
TICK = 0.25
L_DEN, DD_PUL, PAUZA = 0.015, 0.03, 0.05
PATHS, BLOK, OKNO = 100000, 20, 252


def denni_r1(rows, k, L, ticky=1.5):
    """Denní řada účtu s R1: když hotové + nejhorší bod otevřeného obchodu <= -L, zavři na -L (minus výstupní náklad + 1 tick skluz)."""
    r, rmin, akt, idx, hit = [], [], [], [], []
    for d in rows:
        tot = 0.0; worst = 0.0; h1 = False
        for t in d["ob"]:
            e = min(4.0, d["lev"] * k)
            if L is not None and tot + e * t["adv"] <= -L:
                tot = -L - e * (ticky + 1.0) * TICK / t["vst"]; worst = min(worst, tot); h1 = True
                break
            worst = min(worst, tot + e * t["adv"])
            tot += e * t["n"]
        r.append(tot); rmin.append(min(worst, tot)); akt.append(len(d["ob"]) > 0); idx.append(d["den"]); hit.append(h1)
    ix = pd.DatetimeIndex(idx)
    return pd.Series(r, ix), pd.Series(rmin, ix), pd.Series(akt, ix), pd.Series(hit, ix)


@njit(cache=False)
def mc(rF, mF, rH, mH, akt, paths, blok, okno, seed, financovany, r2, r3):
    """Challenge (financovany=0): vrací [P(projití), P(porušení), P(pauza)]. Financovaný (1): [P(ztráta účtu), průměr E-1, 5% kvantil E-1]."""
    np.random.seed(seed)
    nd = len(rF); ok = 0; brk = 0; pz = 0
    konce = np.empty(paths)
    for p in range(paths):
        den = 0; prosel = False; konec = False; pauza = False
        nf = 1 if financovany else 2
        E = 1.0
        for faze in range(nf):
            cil = 1.10 if faze == 0 else 1.06
            E = 1.0; vrch = 1.0; obch = 0; hotovo = False
            while den < okno and not hotovo and not konec and not pauza:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    pul = r2 and E <= vrch * (1 - 0.03)
                    rr = rH[i] if pul else rF[i]
                    mm = mH[i] if pul else mF[i]
                    mn = E * (1 + mm)
                    if mn <= E - 0.03 or mn <= 0.90:
                        konec = True; break
                    E = E * (1 + rr)
                    vrch = max(vrch, E)
                    if akt[i]:
                        obch += 1
                    den += 1
                    if r3 and E <= 0.95:
                        pauza = True; break
                    if (not financovany) and E >= cil and obch >= 4:
                        hotovo = True; break
                    if den >= okno:
                        break
            if financovany:
                break
            if not hotovo:
                break
            if faze == 1:
                prosel = True
        if prosel:
            ok += 1
        if konec:
            brk += 1
        if pauza:
            pz += 1
        konce[p] = -0.10 if konec else E - 1.0
    out = np.empty(3)
    if financovany:
        out[0] = brk / paths; out[1] = konce.mean(); out[2] = np.quantile(konce, 0.05)
    else:
        out[0] = ok / paths; out[1] = brk / paths; out[2] = pz / paths
    return out


def per(s, nm):
    return {"IS": s[s.index <= IS_END], "OOS": s[s.index > IS_END],
            "OOS_1": s[(s.index > IS_END) & (s.index <= HALF)], "OOS_2": s[s.index > HALF]}[nm]


def vyhodnot(rows, kb, obdobi):
    rB, mB, aB, _ = denni_r1(rows, kb, None)
    rF, mF, aF, hF = denni_r1(rows, kb, L_DEN)
    rH, mH, _, _ = denni_r1(rows, kb / 2, L_DEN)
    rB2, mB2, _, _ = denni_r1(rows, kb / 2, None)
    o = {}
    P = lambda s: per(s, obdobi).values  # noqa: E731
    a = P(aB).astype(np.bool_)
    ser = {"B": (P(rB), np.minimum(P(mB), P(rB)), P(rB2), np.minimum(P(mB2), P(rB2))),
           "R1": (P(rF), np.minimum(P(mF), P(rF)), P(rH), np.minimum(P(mH), P(rH)))}

    def M(sr, fin, r2, r3):
        x = ser[sr]
        return mc(x[0], x[1], x[2], x[3], a, PATHS, BLOK, OKNO, 1, fin, r2, r3)
    zc, sc, zf, sf = M("B", 0, False, False), M("R1", 0, True, True), M("B", 1, False, False), M("R1", 1, True, False)
    o["zaklad_challenge"] = dict(projiti=float(zc[0]), poruseni=float(zc[1]))
    o["sada_challenge"] = dict(projiti=float(sc[0]), poruseni=float(sc[1]), pauza=float(sc[2]))
    o["zaklad_financovany"] = dict(ztrata_uctu=float(zf[0]), prumer=float(zf[1]), q5=float(zf[2]))
    o["sada_financovany_R1R2"] = dict(ztrata_uctu=float(sf[0]), prumer=float(sf[1]), q5=float(sf[2]))
    sf3 = M("R1", 1, True, True)
    o["info_financovany_R1R2R3"] = dict(ztrata_uctu=float(sf3[0]), prumer=float(sf3[1]))
    for nm, (sr, r2, r3) in {"jen_R1": ("R1", False, False), "jen_R2": ("B", True, False), "jen_R3": ("B", False, True)}.items():
        c_, f_ = M(sr, 0, r2, r3), M(sr, 1, r2, False)
        o[f"info_{nm}"] = dict(ch_projiti=float(c_[0]), ch_poruseni=float(c_[1]), fin_ztrata=float(f_[0]), fin_prumer=float(f_[1]))
    for nm, (r, m) in {"zaklad": (rB, mB), "jen_R1": (rF, mF)}.items():
        x = per(r, obdobi); eq = (1 + x).cumprod()
        o[f"{nm}_sharpe"] = round(s14.sharpe(x), 3)
        o[f"{nm}_maxdd_pct"] = round(float((1 - eq / eq.cummax()).max() * 100), 2)
        o[f"{nm}_nejhorsi_den_pct"] = round(float(per(m, obdobi).min() * 100), 2)
        o[f"{nm}_dny_pod_3pct"] = int((per(m, obdobi) <= -0.03).sum())
    o["dny_R1"] = int(per(hF, obdobi).sum())
    rel = lambda a_, b_: (a_ - b_) / b_ if b_ > 0 else float("nan")  # noqa: E731
    o["k1_fin_ztrata_rel"] = rel(o["sada_financovany_R1R2"]["ztrata_uctu"], o["zaklad_financovany"]["ztrata_uctu"])
    o["k1_fin_ztrata_pb"] = (o["sada_financovany_R1R2"]["ztrata_uctu"] - o["zaklad_financovany"]["ztrata_uctu"]) * 100
    o["k2_poruseni_pb"] = (o["sada_challenge"]["poruseni"] - o["zaklad_challenge"]["poruseni"]) * 100
    o["k2_poruseni_rel"] = rel(o["sada_challenge"]["poruseni"], o["zaklad_challenge"]["poruseni"])
    o["k3_projiti_pb"] = (o["sada_challenge"]["projiti"] - o["zaklad_challenge"]["projiti"]) * 100
    o["k4_sharpe_rozdil"] = o["jen_R1_sharpe"] - o["zaklad_sharpe"]
    o["k4_prumer_fin_rel"] = rel(o["sada_financovany_R1R2"]["prumer"], o["zaklad_financovany"]["prumer"])
    return o


def main():
    m = s14c.nacti()
    D = s14.matice(m)
    del m
    base = s14d.beh(D)
    kb = s14c.k_ftmo(lambda k: s14c.denni(base, None, None, k))
    res = {"k": kb}
    for ob in ("OOS", "IS", "OOS_1", "OOS_2"):
        res[ob] = vyhodnot(base, kb, ob)
    res["OOS_naklady_2x"] = vyhodnot(s14d.beh(D, ticky=3.0), kb, "OOS")
    o = res["OOS"]
    rep = abs(o["zaklad_challenge"]["projiti"] - 0.030) <= 0.003 and abs(o["zaklad_nejhorsi_den_pct"] + 1.79) <= 0.01
    res["kontrola_reprodukce"] = bool(rep)
    if not rep:
        res["verdikt"] = "BEZ VÝSLEDKU (základ se nereprodukoval)"
    else:
        smer = lambda x: x["k1_fin_ztrata_rel"] < 0 and x["k2_poruseni_rel"] < 0  # noqa: E731
        res["krit"] = {
            "k1": bool(o["k1_fin_ztrata_rel"] <= -0.25),
            "k2": bool(o["k2_poruseni_rel"] <= -0.25),
            "k3": bool(o["k3_projiti_pb"] >= -1.0),
            "k4": bool(o["k4_sharpe_rozdil"] >= -0.10 and o["k4_prumer_fin_rel"] >= -0.20),
            "k5": bool(smer(res["IS"]) and smer(res["OOS_naklady_2x"])),
            "uprava3_poloviny": bool(smer(res["OOS_1"]) and smer(res["OOS_2"])),
        }
        ok = all(res["krit"].values())
        if ok and o["zaklad_dny_pod_3pct"] < 1:
            res["verdikt"] = "DOPLNIT DŮKAZ (kritéria splněna, ale základ nemá v OOS historii den pod −3 %)"
        else:
            res["verdikt"] = "PROŠLA" if ok else "NEPROŠLA"
    (OUT / "s14e_vysledky.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
