"""Test S14f: S14 s opravenou logikou vstupu (cílová pozice podle studie). Prereg docs/strategie-s14f-prereg.md.
Vše ostatní (data, náklady, velikost, 8 kritérií) beze změny ze scripts/test_s14_noise_area.py. Holdout se nečte.
"""
import numpy as np
import test_s14_noise_area as S

S.N_EFF = 121
S.OUT = S.K / "vysledky" / "s14f"; S.OUT.mkdir(exist_ok=True)


def den_obchody(o, h, l, c, v, cr, sig, pc, zp, cfd):
    O0 = o[0]
    ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3
    cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    poz = 0; vst = 0.0; vst_i = 0; kum_h = 0.0; kum_n = 0.0; worst = 0.0; obch = []

    def zavri(i_exit, px, extra):
        nonlocal poz, kum_h, kum_n, worst
        seg = l[vst_i:i_exit + 1] if poz == 1 else h[vst_i:i_exit + 1]
        adv = (seg / vst - 1) * poz
        worst = min(worst, kum_n + adv.min() - (S.TICKY * S.TICK / cr[vst_i]))
        g = (px / vst - 1) * poz
        cost = (2 * S.TICKY + extra) * S.TICK / cr[vst_i]
        kum_h += g; kum_n += g - cost
        obch.append((poz, g, g - cost))
        poz = 0

    for T in S.DEC:
        k = T - 570 - 1
        px = c[k]
        ex = min(k + 1 + zp, 389)
        cil = 1 if px > max(ub[k], vwap[k]) else (-1 if px < min(lb[k], vwap[k]) else 0)
        if cil != poz:
            if poz != 0:
                zavri(ex, o[ex], cfd)
            if cil != 0:
                poz = cil; vst = o[ex]; vst_i = ex
    if poz != 0:
        zavri(389, c[389], cfd)
    worst = min(worst, kum_n)
    return kum_h, kum_n, worst, len(obch), obch


S.den_obchody = den_obchody

if __name__ == "__main__":
    S.main()
