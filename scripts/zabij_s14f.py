"""Pokus zabít S14f na NQ (diagnostika, žádný výběr varianty → N se nemění). Data 2010–11/2026 (vše už viděné)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402
S = F.S
S.OOS_END = pd.Timestamp("2026-11-30")


def den_horsi_plneni(o, h, l, c, v, cr, sig, pc, zp, cfd):
    """Jako S14f, ale vstup i výstup za nejhorší cenu minuty (long: vstup high, výstup low)."""
    O0 = o[0]; ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    poz = 0; vst = 0.0; vi = 0; kh = kn = worst = 0.0; ob = []

    def zavri(ie, px):
        nonlocal poz, kh, kn, worst
        seg = l[vi:ie + 1] if poz == 1 else h[vi:ie + 1]
        worst = min(worst, kn + ((seg / vst - 1) * poz).min())
        g = (px / vst - 1) * poz; cost = 2 * S.TICKY * S.TICK / cr[vi]
        kh += g; kn += g - cost; ob.append((poz, g, g - cost)); poz = 0

    for T in S.DEC:
        k = T - 571; px = c[k]; ex = min(k + 1, 389)
        cil = 1 if px > max(ub[k], vwap[k]) else (-1 if px < min(lb[k], vwap[k]) else 0)
        if cil != poz:
            if poz != 0:
                zavri(ex, l[ex] if poz == 1 else h[ex])
            if cil != 0:
                poz = cil; vst = h[ex] if cil == 1 else l[ex]; vi = ex
    if poz != 0:
        zavri(389, c[389])
    return kh, kn, min(worst, kn), len(ob), ob


def sh(x):
    return round(float(S.sharpe(x)), 3)


def main():
    D = S.matice(S.nacti())
    d, t = S.beh(D); x = d.lev * d.ciste
    res = {"zaklad_2010_2026": sh(x), "zaklad_2019_2026": sh(x["2019":])}
    for n in (5, 10, 20, 50):
        res[f"bez_top_{n}_dni"] = sh(x.drop(x.nlargest(n).index))
    for nx in (2, 3, 4, 6):
        dd, _ = S.beh(D, naklad_x=nx); res[f"naklady_{nx}x"] = sh(dd.lev * dd.ciste)
    orig = S.den_obchody; S.den_obchody = den_horsi_plneni
    dh, _ = S.beh(D); S.den_obchody = orig; res["nejhorsi_cena_minuty"] = sh(dh.lev * dh.ciste)
    t = t.set_index("den"); lev = d.lev.reindex(t.index)
    res["jen_long"] = sh((lev * t.ciste)[t.smer == 1].groupby(level=0).sum().reindex(x.index).fillna(0))
    res["jen_short"] = sh((lev * t.ciste)[t.smer == -1].groupby(level=0).sum().reindex(x.index).fillna(0))
    roky = x.groupby(x.index.year).apply(lambda s: float(S.sharpe(s)))
    res["roky_zaporne"] = [int(y) for y, v in roky.items() if v < 0]; res["roky"] = {int(k): round(v, 2) for k, v in roky.items()}
    rng = np.random.default_rng(5); E = []
    xv = x["2019":].values
    for _ in range(5000):
        idx = np.concatenate([np.arange(s, s + 20) % len(xv) for s in rng.integers(0, len(xv), len(xv) // 20 + 1)])[:252]
        e = np.cumprod(1 + xv[idx]); E.append((e / np.maximum.accumulate(e) - 1).min())
    res["mc_max_propad_rok_p50_p95_p99"] = [round(float(np.percentile(E, q)) * 100, 1) for q in (50, 5, 1)]
    for nm, (a, b) in {"krize_2020_02_04": ("2020-02-15", "2020-04-30"), "medved_2022": ("2022-01-01", "2022-12-31"),
                       "2018_q4": ("2018-10-01", "2018-12-31"), "klid_2017": ("2017-01-01", "2017-12-31")}.items():
        s = x[a:b]; res[nm] = dict(vynos_pct=round(float(((1 + s).prod() - 1) * 100), 1), sharpe=sh(s))
    (K / "vysledky/zabij_s14f.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
