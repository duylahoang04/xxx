"""Test S21: S14f na NQ s potvrzením ES (cíl NQ jen když ES má stejný cíl). Prereg docs/strategie-s21-prereg.md."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402
import test_s14b as B  # noqa: E402
import test_s14c as s14c  # noqa: E402
import strazce_dat as SD  # noqa: E402
S = F.S
PREREG = "docs/strategie-s21-prereg.md"


def cile(o, h, l, c, v, sig, pc):
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    out = []
    for T in S.DEC:
        k = T - 571; px = c[k]
        out.append(1 if px > max(ub[k], vwap[k]) else (-1 if px < min(lb[k], vwap[k]) else 0))
    return np.array(out)


def den_s_cilem(o, h, l, cr, c, cil_vec):
    """Simulace NQ s vnějším vektorem cílů (stejné náklady a horší průběh jako test_s14f.den_obchody)."""
    poz = 0; vst = 0.0; vi = 0; kh = kn = worst = 0.0; n = 0

    def zavri(ie, px):
        nonlocal poz, kh, kn, worst, n
        seg = l[vi:ie + 1] if poz == 1 else h[vi:ie + 1]
        worst = min(worst, kn + ((seg / vst - 1) * poz).min() - S.TICKY * S.TICK / cr[vi])
        g = (px / vst - 1) * poz; cost = 2 * S.TICKY * S.TICK / cr[vi]
        kh += g; kn += g - cost; n += 1; poz = 0

    for j, T in enumerate(S.DEC):
        k = T - 571; ex = min(k + 1, 389); cil = cil_vec[j]
        if cil != poz:
            if poz != 0:
                zavri(ex, o[ex])
            if cil != 0:
                poz = cil; vst = o[ex]; vi = ex
    if poz != 0:
        zavri(389, c[389])
    return kh, kn, min(worst, kn), n


def beh(DN, DE, filtr, naklad_x=1.0):
    t0 = S.TICKY; S.TICKY = t0 * naklad_x
    dn, O, H, L, C, V, CR, KON = DN; de, Oe, He, Le, Ce, Ve, CRe, KONe = DE
    ie = {d: i for i, d in enumerate(de)}
    rel = np.abs(C / O[:, :1] - 1); rele = np.abs(Ce / Oe[:, :1] - 1)
    dret = np.full(len(dn), np.nan); dret[1:] = C[1:, -1] / C[:-1, -1] - 1
    rows = []; vyr = tot = 0
    for i in range(15, len(dn)):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1] or (dn[i] - dn[i - 14]).days > 40:
            continue
        j = ie.get(dn[i])
        if j is None or j < 15 or KONe[j][0] != KONe[j - 1][1] or KONe[j - 1][0] != KONe[j - 1][1]:
            continue
        sd = np.nanstd(dret[i - 14:i], ddof=1); lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        cn = cile(O[i], H[i], L[i], C[i], V[i], rel[i - 14:i].mean(0), C[i - 1, -1])
        if filtr:
            ce = cile(Oe[j], He[j], Le[j], Ce[j], Ve[j], rele[j - 14:j].mean(0), Ce[j - 1, -1])
            cil = np.where(ce == cn, cn, 0); vyr += int(((cn != 0) & (cil == 0)).sum()); tot += int((cn != 0).sum())
        else:
            cil = cn
        kh, kn, w, n = den_s_cilem(O[i], H[i], L[i], CR[i], C[i], cil)
        rows.append(dict(den=dn[i], ciste=lev * kn, worst=lev * min(w, kn), n=n))
    S.TICKY = t0
    return pd.DataFrame(rows).set_index("den"), (vyr / tot if tot else 0)


def sh(x):
    return round(float(S.sharpe(x)), 3)


def main():
    SD.otevri("nq_1m", "OOS", PREREG, "S21")
    DN = S.matice(S.nacti()); DE = S.matice(B.nacti(B.ES))
    a, vyr = beh(DN, DE, True); b, _ = beh(DN, DE, False)
    a2, _ = beh(DN, DE, True, 2.0); b2, _ = beh(DN, DE, False, 2.0)
    res = {"podil_vyrazenych_rozhodnuti": round(vyr, 3), "obchodu_den_S21": round(a.n.mean(), 2), "obchodu_den_S14f": round(b.n.mean(), 2)}
    for nm, (od, do) in {"2010_2018": ("2010", "2018-12-31"), "2019_2025": ("2019", "2025-11-30"), "2019_2022": ("2019", "2022-12-31"),
                         "2023_2025": ("2023", "2025-11-30"), "vse": ("2010", "2025-11-30")}.items():
        res[nm] = dict(S21=sh(a.ciste[od:do]), S14f=sh(b.ciste[od:do]))
    res["kontrola_S14f_OOS_1_33"] = res["2019_2025"]["S14f"]
    res["p_boot"] = s14c.boot_p(a.ciste.values, b.ciste.reindex(a.index).values)
    res["naklady_2x"] = dict(S21=sh(a2.ciste), S14f=sh(b2.ciste))
    o = res
    import challenge_do_roka as CH
    def sance(dd):
        dd = dd["2019":]; x = dd.ciste.values; w = np.minimum(dd.worst.values, x); sd = x.std()
        return CH.mc(x / sd, w / sd, (dd.n > 0).values.astype(np.int64), 0.0125, 0.0075, 20000, 1, True, False, 0.02)[1] * 100
    res["challenge_do_roka_pct"] = dict(S21=round(sance(a), 1), S14f=round(sance(b), 1))
    res["krit"] = dict(k0=vyr >= 0.10, k1=all(o[p]["S21"] - o[p]["S14f"] >= 0.10 for p in ("2010_2018", "2019_2025", "2019_2022", "2023_2025")),
                       k2=o["p_boot"] < 0.05, k3=o["naklady_2x"]["S21"] >= o["naklady_2x"]["S14f"],
                       k4=res["challenge_do_roka_pct"]["S21"] >= res["challenge_do_roka_pct"]["S14f"] + 10)
    res["strazce"] = SD.zapis("S21", "nq_1m", "OOS", PREREG, a.ciste["2019":].values)
    res["verdikt"] = "KANDIDÁT" if all(res["krit"].values()) else "NEPROŠLO – S14f beze změny"
    a.to_csv(K / "vysledky/s21_dny.csv")
    (K / "vysledky/s21_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
