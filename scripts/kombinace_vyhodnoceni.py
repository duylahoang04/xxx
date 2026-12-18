"""Vyhodnocení hromadného testu kombinací podle předregistrovaného plánu (knihovna/v6-kombinace.md §5).

1. Výběr JEN na IS (2021–2023): >= 100 obchodů, čistý zisk/obchod > 0, seřadit podle IS Sharpe, top 10.
2. Ověření na OOS (2024–11/2026): win rate + Wilsonova dolní mez, bps, PF, Sharpe, max DD.
3. Deflated Sharpe (Bailey & López de Prado 2014) na OOS denních výnosech, N = počet všech testovaných kombinací,
   rozptyl Sharpe z IS rozdělení všech kombinací s >= 100 obchody.
4. Permutační test: stejné časy signálů, náhodný směr, 2 000 opakování -> p-hodnota čistého zisku.
5. Prop challenge Monte Carlo (100 000 cest, bootstrap OOS dnů): HyroTrader/FTMO 2-Step (10 % + 5 %, denní 5 %,
   max 10 % statická) a HyroTrader 1-Step (10 %, denní 4 %, max 8 %). Limit 365 dní na fázi.
Výhra = OOS Wilson LB > 50 % A OOS čistý zisk > 0 A DSR > 0,95 (předregistrováno).
"""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import kombinace_test as KT

KOREN = KT.KOREN; OUT = KT.OUT
rng = np.random.default_rng(42)


def dsr(daily, sr_var, N):
    T = len(daily); sr = daily.mean() / daily.std()
    g3 = stats.skew(daily); g4 = stats.kurtosis(daily, fisher=False)
    e = 0.5772156649
    sr0 = math.sqrt(sr_var) * ((1 - e) * stats.norm.ppf(1 - 1 / N) + e * stats.norm.ppf(1 - 1 / (N * math.e)))
    zz = (sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr)
    return float(stats.norm.cdf(zz)), float(sr0 * math.sqrt(365))


def challenge(day_sum, day_min, cil, denni, maxz, paths=100_000, maxdni=365):
    """Bootstrap dnů. Vrací podíl cest, které dosáhly cíle dřív, než porušily denní nebo celkový limit."""
    nd = len(day_sum)
    idx = rng.integers(0, nd, size=(paths, maxdni))
    s = day_sum[idx]; m = day_min[idx]
    eq_start = np.concatenate([np.zeros((paths, 1)), np.cumsum(s, axis=1)[:, :-1]], axis=1)
    poruseni_den = m <= -denni
    poruseni_max = (eq_start + m) <= -maxz
    eq_end = eq_start + s
    hit = eq_end >= cil
    spatne = poruseni_den | poruseni_max
    prvni_hit = np.where(hit.any(1), hit.argmax(1), maxdni + 1)
    prvni_spatne = np.where(spatne.any(1), spatne.argmax(1), maxdni + 1)
    ok = prvni_hit < prvni_spatne
    # (cíl a porušení ve stejný den = porušení, protože minimum dne přijde dřív než konec dne: konzervativně)
    return float(ok.mean()), float(np.median(prvni_hit[ok]) + 1) if ok.any() else None


def main():
    df = pd.read_csv(OUT / "kombinace_vysledky.csv")
    N = len(df)
    platne = df[df.is_n >= 100]
    sr_var = float((platne.is_sharpe / math.sqrt(365)).var())
    kand = platne[platne.is_bps > 0].sort_values("is_sharpe", ascending=False).head(10)

    z = dict(np.load(KT.D / "rysy.npz"))
    o, h, l, c, t = z["o"], z["h"], z["l"], z["c"], z["t"]
    den_utc = ((t - t[0]) // 1440).astype(np.int64)
    split = int(np.searchsorted(t, KT.TSPLIT)); d0 = int(den_utc[split]); nd = int(den_utc[-1]) + 1 - d0
    radky = []
    for _, r in kand.iterrows():
        lvls = [z[k] for k in sorted(z) if k.startswith(r.uroven + "_")]
        ev = [KT.udalosti(lv, KT.TRIG[r.spoust], o, h, l, c, z["qv"], z["delta"], z["cvd"], z["avgv30"], z["avgr30"],
                          z["zratio"], z["low30"], z["high30"], z["cvdmin30p"], z["cvdmax30p"], z["oichg5"]) for lv in lvls]
        S = np.concatenate([e[0] for e in ev]); DIR = np.concatenate([e[1] for e in ev]); LV = np.concatenate([e[2] for e in ev])
        p = np.argsort(S, kind="stable"); S, DIR, LV = S[p], DIR[p], LV[p]
        xk = KT.XK[r.vystup]
        F, E, NET, SF, TY = KT.simuluj(S, DIR, LV, xk, o, h, l, c, z["vwap"], z["atr5"], KT.NAKLADY)
        vyb = KT.hladove(S, F, E, z[r.rezim] & z[r.cas])
        vyb = vyb[F[vyb] >= split]
        net = NET[vyb]; req = np.minimum(KT.RISK / np.maximum(SF[vyb], 1e-6), KT.PAKA) * net
        dny = den_utc[E[vyb]] - d0
        daily = np.bincount(dny, weights=req, minlength=nd)
        # minimum dne (průběžně po obchodech; vnitroobchodní propad neznáme -> + celý stop jako horší případ níže)
        day_min = np.zeros(nd); cum = {}
        for dd_, x in zip(dny, req):
            cum[dd_] = cum.get(dd_, 0.0) + x
            day_min[dd_] = min(day_min[dd_], cum[dd_])
        day_min = np.minimum(day_min, daily)
        d_p, sr0 = dsr(daily, sr_var, N)
        # permutace: stejné časy signálů, náhodný směr
        Ssel, LVsel = S[vyb], LV[vyb]
        perm = []
        for _ in range(2000):
            Dr = rng.choice(np.array([-1, 1], np.int8), size=len(Ssel))
            Fp, Ep, NETp, SFp, TYp = KT.simuluj(Ssel, Dr, LVsel, xk, o, h, l, c, z["vwap"], z["atr5"], KT.NAKLADY)
            perm.append(NETp[Fp >= 0].mean() if (Fp >= 0).any() else 0)
        p_perm = float((np.array(perm) >= net.mean()).mean())
        ch2, dni2 = challenge(daily, day_min, 0.10, 0.05, 0.10)
        ch2b, _ = challenge(daily, day_min, 0.05, 0.05, 0.10)
        ch1, dni1 = challenge(daily, day_min, 0.10, 0.04, 0.08)
        # srovnání: stejné obchody bez hrany (průměr dne odečten) = kolik by prošla čistá náhoda se stejným rozptylem
        aktivni = daily != 0
        dm = daily.copy(); dm[aktivni] -= daily[aktivni].mean()
        ch_n, _ = challenge(dm, np.minimum(day_min, dm), 0.10, 0.05, 0.10)
        ch_nb, _ = challenge(dm, np.minimum(day_min, dm), 0.05, 0.05, 0.10)
        wlb = r.oos_wilson_lb
        radky.append(dict(id=r.id, rezim=r.rezim, uroven=r.uroven, spoust=r.spoust, cas=r.cas, vystup=r.vystup,
                          is_n=r.is_n, is_win=r.is_win, is_bps=r.is_bps, is_sharpe=r.is_sharpe,
                          oos_n=r.oos_n, oos_win=r.oos_win, oos_wilson_lb=wlb, oos_bps=r.oos_bps, oos_pf=r.oos_pf,
                          oos_sharpe=r.oos_sharpe, oos_ret_rok=r.oos_ret_rok, oos_maxdd=r.oos_maxdd,
                          dsr=d_p, p_permutace=p_perm, p_2step=ch2 * ch2b, p_2step_faze1=ch2, dni_faze1=dni2,
                          p_1step=ch1, p_2step_nahoda=ch_n * ch_nb,
                          vyhra=bool(wlb > 0.5 and r.oos_bps > 0 and d_p > 0.95)))
        print(radky[-1], flush=True)
    vys = pd.DataFrame(radky)
    vys.to_csv(OUT / "kombinace_finale.csv", index=False)
    souhrn = dict(testovano=N, s_alespon_100_obchody_is=len(platne), kladne_is=int((platne.is_bps > 0).sum()),
                  kladne_is_i_oos=int(((platne.is_bps > 0) & (platne.oos_bps > 0) & (platne.oos_n >= 30)).sum()),
                  median_is_bps=float(platne.is_bps.median()), median_oos_bps=float(platne.oos_bps.median()),
                  sharpe_prah_dsr_rocni=sr0, vitezu=int(vys.vyhra.sum()))
    json.dump(souhrn, open(OUT / "kombinace_souhrn.json", "w"), indent=1, ensure_ascii=False)
    print(souhrn)


if __name__ == "__main__":
    main()
