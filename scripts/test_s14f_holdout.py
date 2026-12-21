"""S14f jednorázově na holdoutu 12/2025–11/2026 (prereg docs/strategie-s14f-holdout-prereg.md, zámek f5ef8d7)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402
S = F.S
H0, H1 = pd.Timestamp("2025-12-01"), pd.Timestamp("2026-11-30")
S.OOS_END = H1  # jediné místo, kde se holdout otevírá


def boot_ci(x, n=5000, blok=20, seed=3):
    rng = np.random.default_rng(seed); T = len(x); out = []
    for _ in range(n):
        idx = []; 
        while len(idx) < T:
            st = rng.integers(0, T); L = int(rng.geometric(1 / blok)); idx += [(st + j) % T for j in range(L)]
        out.append(S.sharpe(x[np.array(idx[:T])]))
    return [round(float(np.percentile(out, 5)), 2), round(float(np.percentile(out, 95)), 2)]


def challenge(a, m, akt, r2=True):
    """Jedna cesta od 1. 12. 2025: fáze 1 +10 %, fáze 2 +6 % (FTMO 2-Step Swing od 17. 12. 2026), denní limit 3 % poč. kapitálu, max ztráta 10 %."""
    den = 0
    for faze, cil in enumerate((1.10, 1.06)):
        E = vrch = 1.0; obch = 0
        while den < len(a):
            pul = r2 and E <= vrch * 0.97; k = 0.5 if pul else 1.0
            if m[den] * k <= -0.03 or E * (1 + m[den] * k) <= 0.90: return f"PORUŠENÍ fáze {faze+1}, den {den+1}"
            E *= 1 + a[den] * k; vrch = max(vrch, E); obch += int(akt[den]); den += 1
            if E >= cil and obch >= 4: break
        else:
            return f"nedokončeno ve fázi {faze+1} (E {round((E-1)*100,1)} %)"
    return f"PROŠLA za {den} obch. dní"


def main():
    m = S.nacti(); D = S.matice(m); del m
    d, _ = S.beh(D); d2, _ = S.beh(D, naklad_x=2.0)
    x = d.lev * d.ciste; xw = d.lev * np.minimum(d.worst, d.ciste); x2 = d2.lev * d2.ciste
    h = (x.index >= H0) & (x.index <= H1); IS = x.index <= S.IS_END
    xh = x[h]; res = {"dni": int(h.sum()), "od": str(xh.index.min().date()), "do": str(xh.index.max().date()),
                      "sharpe": round(S.sharpe(xh), 3), "sharpe_2x_naklady": round(S.sharpe(x2[(x2.index >= H0)]), 3),
                      "ci90": boot_ci(xh.values), "kontrola_oos_2019_2025": round(S.sharpe(x[(x.index > S.IS_END) & (x.index < H0)]), 3),
                      "dni_s_obchodem": int((d.n[h] > 0).sum())}
    c = D[4][:, -1]; dn = pd.Series(c, index=D[0]); bh = dn.pct_change()[(dn.index >= H0)]
    res["nq_kup_a_drz"] = dict(sharpe=round(S.sharpe(bh.dropna()), 2), vynos_pct=round(float((dn[dn.index <= H1].iloc[-1] / dn[dn.index < H0].iloc[-1] - 1) * 100), 1))
    for vol in (0.005, 0.0075):
        k = vol / x[IS].std(); a = (k * x[h]).values; mm = np.minimum((k * xw[h]).values, a)
        hit = mm <= -0.015; a1 = np.where(hit, -0.0152, a); m1 = np.where(hit, -0.0152, mm)
        E = np.cumprod(1 + a1); dd = float((E / np.maximum.accumulate(np.maximum(E, 1)) - 1).min())
        res[f"ftmo_{vol*100}pct"] = dict(vynos_pct=round(float((E[-1] - 1) * 100), 1), max_propad_pct=round(dd * 100, 1),
                                        nejhorsi_den_pct=round(float(m1.min() * 100), 2), r1_zasahy=int(hit.sum()),
                                        challenge_R1R2=challenge(a1, m1, (d.n[h] > 0).values))
    mes = xh.groupby(xh.index.to_period("M")).apply(lambda s: round(float(((1 + s).prod() - 1) * 100), 1))
    res["mesice_pct_plna_velikost"] = {str(k): v for k, v in mes.items()}
    s = res["sharpe"]
    res["verdikt"] = "POTVRZENO" if s >= 0.5 else ("SLABÉ" if s > 0 else "NEPOTVRZENO")
    res["krit"] = {"k1_sharpe_nad_0": s > 0, "k2_nad_0_5": s >= 0.5, "k3_2x_naklady_nad_0": res["sharpe_2x_naklady"] > 0}
    (K / "vysledky" / "s14f_holdout.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
