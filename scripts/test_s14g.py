"""Test S14g: walk-forward S14f (přelaďování délky okna σ a šířky pásma po roce, klouzavé okno 3 roky).
Předregistrace docs/strategie-s14g-prereg.md. Holdout 12/2025+ se nečte (S.nacti)."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402  (nastaví S.den_obchody na S14f)
import test_s14c as s14c  # noqa: E402

S = F.S
OUT = K / "vysledky"
OKNA = (7, 14, 28); SIRKY = (0.75, 1.0, 1.25)
ROKY_OKNO = 3


def beh(D, L, m, naklad_x=1.0):
    dny, O, H, L_, C, V, CR, KON = D
    nd = len(dny)
    rel = np.abs(C / O[:, :1] - 1)
    dret = np.full(nd, np.nan); dret[1:] = C[1:, -1] / C[:-1, -1] - 1
    t0 = S.TICKY; S.TICKY = t0 * naklad_x
    out = {}
    for i in range(29, nd):  # stejný začátek pro všechny kombinace (nejdelší okno 28)
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1]:
            continue
        if (dny[i] - dny[i - 14]).days > 40:
            continue
        sig = m * rel[i - L:i].mean(0)
        sd = np.nanstd(dret[i - 14:i], ddof=1)
        lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        gh, gn, w, n, ob = S.den_obchody(O[i], H[i], L_[i], C[i], V[i], CR[i], sig, C[i - 1, -1], 0, 0.0)
        out[dny[i]] = lev * gn
    S.TICKY = t0
    return pd.Series(out)


def walk(R, roky, rozsirujici=False):
    vyber = {}; parts = []
    for y in roky:
        okno = R[(R.index.year < y) & (R.index.year >= (R.index.year.min() if rozsirujici else y - ROKY_OKNO))]
        sh = {c: S.sharpe(okno[c]) for c in R.columns}
        best = max(sh, key=sh.get); vyber[y] = best
        parts.append(R.loc[R.index.year == y, best])
    return pd.concat(parts), vyber


def main():
    m = S.nacti(); D = S.matice(m); del m
    R = pd.DataFrame({f"{L}_{s}": beh(D, L, s) for L in OKNA for s in SIRKY})
    R2 = pd.DataFrame({f"{L}_{s}": beh(D, L, s, 2.0) for L in OKNA for s in SIRKY})
    roky = list(range(2013, 2026))
    wf, vyber = walk(R, roky); wf_e, vyber_e = walk(R, roky, True)
    wf2 = pd.concat([R2.loc[R2.index.year == y, vyber[y]] for y in roky])
    fix = R["14_1.0"]; fix = fix[fix.index.year >= 2013]
    res = {"vyber_3roky": vyber, "vyber_rozsirujici": vyber_e,
           "podil_let_vyber_studie": round(float(np.mean([v == "14_1.0" for v in vyber.values()])), 3)}
    for nm, (a, b) in {"2013_2025": (None, None), "2013_2018": (2013, 2018), "2019_2025": (2019, 2025), "2020_2025": (2020, 2025)}.items():
        msk = lambda s: s if a is None else s[(s.index.year >= a) & (s.index.year <= b)]  # noqa: E731
        res[nm] = dict(sharpe_wf=round(S.sharpe(msk(wf)), 3), sharpe_pevna=round(S.sharpe(msk(fix)), 3),
                       sharpe_wf_rozsirujici=round(S.sharpe(msk(wf_e)), 3),
                       vynos_wf_pct=round(float(((1 + msk(wf)).prod() - 1) * 100), 1),
                       vynos_pevna_pct=round(float(((1 + msk(fix)).prod() - 1) * 100), 1))
    rng = np.random.default_rng(7); kol = list(R.columns); nah = []
    for _ in range(1000):
        s = pd.concat([R.loc[R.index.year == y, kol[rng.integers(9)]] for y in roky]); nah.append(S.sharpe(s))
    res["nahodny_vyber"] = dict(median=round(float(np.median(nah)), 3), p90=round(float(np.percentile(nah, 90)), 3))
    v = list(vyber.values()); res["zmen_vyberu"] = int(sum(a != b for a, b in zip(v, v[1:]))); res["roku"] = len(v)
    fix2 = R2["14_1.0"]; fix2 = fix2[fix2.index.year >= 2013]
    res["sharpe_pevna_naklady_2x"] = round(S.sharpe(fix2), 3)
    res["dsr_wf_N122"], _ = S.dsr(wf.values, 122); res["dsr_wf_N130"], _ = S.dsr(wf.values, 130)
    res["k1_p"] = s14c.boot_p(wf.values, fix.reindex(wf.index).fillna(0).values)
    res["sharpe_wf_naklady_2x"] = round(S.sharpe(wf2), 3)
    res["mrizka_sharpe_2013_2025"] = {c: round(S.sharpe(R.loc[R.index.year >= 2013, c]), 3) for c in R.columns}
    o = res
    res["krit"] = {"k1": bool(o["2013_2025"]["sharpe_wf"] - o["2013_2025"]["sharpe_pevna"] >= 0.10 and o["k1_p"] < 0.10),
                   "k2": bool(all((o[p]["sharpe_wf"] - o[p]["sharpe_pevna"]) >= 0.05 for p in ("2013_2018", "2019_2025"))),
                   "k3": bool(o["sharpe_wf_naklady_2x"] >= 0.5 and o["sharpe_wf_naklady_2x"] >= o["sharpe_pevna_naklady_2x"]),
                   "k3b": bool(o["2013_2025"]["sharpe_wf"] > o["nahodny_vyber"]["p90"]),
                   "k3c_ne_sum": bool(o["zmen_vyberu"] <= 0.5 * (o["roku"] - 1))}
    res["verdikt"] = "PŘELAĎOVÁNÍ POMÁHÁ" if all(res["krit"].values()) else "PEVNÁ S14f ZŮSTÁVÁ"
    pd.DataFrame({"wf": wf, "pevna": fix.reindex(wf.index)}).to_csv(OUT / "s14g_dny.csv")
    (OUT / "s14g_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
