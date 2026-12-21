"""S25: Markovovy režimy (Hamilton 1989, 2 stavy) jako filtr S14f. Prereg docs/strategie-s25-prereg.md.
Bez pohledu do budoucnosti: rozšiřující se okno, přeodhad à 21 dní, signál = jednokroková předpověď z filtrovaných pravděpodobností.
"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression

warnings.filterwarnings("ignore")
K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD

PRE = "docs/strategie-s25-prereg.md"


def denni_vynosy():
    m = pd.read_parquet(SD._cfg()["nq_1m"]["soubor"], columns=["c"])
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    c = m.c[keep]; d = ny[keep].tz_localize(None).normalize()
    cl = c.groupby(d).last()
    cl = cl[cl.index <= "2026-11-30"]
    return (cl.pct_change() * 100).dropna()


def signal_hmm(r, start="2012-12-31", krok=21):
    """P(vysoká vol v den t | data do t-1) pro každý den po startu."""
    y = r.values; idx = r.index
    t0 = int(np.searchsorted(idx, pd.Timestamp(start), side="right"))
    out = pd.Series(np.nan, index=idx)
    for a in range(t0, len(y), krok):
        mod = MarkovRegression(y[:a], k_regimes=2, switching_variance=True)
        np.random.seed(25)
        res = mod.fit(search_reps=20, disp=False)
        sig = np.array([res.params[mod.param_names.index(f"sigma2[{k}]")] for k in range(2)])
        hi = int(np.argmax(sig))
        b = min(a + krok, len(y))
        f = MarkovRegression(y[:b], k_regimes=2, switching_variance=True).filter(res.params)
        fp = np.asarray(f.filtered_marginal_probabilities)  # (T, 2)
        P = np.asarray(f.regime_transition)[:, :, 0]  # P[i, j] = P(st=i | st-1=j)
        for t in range(a, b):
            pred = P @ fp[t - 1]
            out.iloc[t] = pred[hi]
    return out


def sharpe(x):
    x = np.asarray(x, float); return float(x.mean() / x.std(ddof=1) * np.sqrt(252))


def main():
    r = denni_vynosy()
    p = signal_hmm(r)
    s = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den")
    s["r1"] = s.lev * s.ciste; s["r2"] = s.lev * (2 * s.ciste - s.hrube)
    # základna: 14denní realizovaná vol nad svým rozšiřujícím se mediánem (vše do t-1)
    rv = r.rolling(14).std().shift(1)
    base = (rv > rv.expanding(250).median()).astype(float).where(rv.notna())
    s = s.join(p.rename("p_hi")).join(base.rename("base"))
    s = s[s.index > "2012-12-31"].dropna(subset=["p_hi", "base"])
    s["f_hmm"] = (s.p_hi >= 0.5).astype(float); s["f_base"] = s.base
    out = {}
    per = {"IS_2013_18": (s.index <= "2018-12-31"), "OOS_2019_2511": (s.index > "2018-12-31") & (s.index <= "2025-11-30"),
           "HOLDOUT_info": s.index > "2025-11-30"}
    for nm, msk in per.items():
        b = s[msk]; akt = b[b.n > 0]
        hi = akt.r1[akt.f_hmm == 1]; lo = akt.r1[akt.f_hmm == 0]
        t, pv = stats.ttest_ind(hi, lo, equal_var=False)
        out[nm] = dict(dnu=len(b), podil_vysoka=round(float(b.f_hmm.mean()), 3),
                       s14f_1x=round(sharpe(b.r1), 3), s25_1x=round(sharpe(b.r1 * b.f_hmm), 3),
                       s14f_2x=round(sharpe(b.r2), 3), s25_2x=round(sharpe(b.r2 * b.f_hmm), 3),
                       zakladna_1x=round(sharpe(b.r1 * b.f_base), 3),
                       bp_den_vysoka=round(float(hi.mean() * 1e4), 2), bp_den_nizka=round(float(lo.mean() * 1e4), 2),
                       p_rozdil_jednostranne=round(float(pv / 2 if t > 0 else 1 - pv / 2), 4),
                       zmen_rezimu_rocne=round(float((b.f_hmm.diff().abs() > 0).sum() / len(b) * 252), 1))
    o, i = out["OOS_2019_2511"], out["IS_2013_18"]
    SD.otevri("nq_1m", "OOS", PRE, "S25-HMM")
    oos = s[per["OOS_2019_2511"]]
    st = SD.zapis("S25-HMM", "nq_1m", "OOS", PRE, (oos.r1 * oos.f_hmm).values)
    kr = {"1 lepší než S14f 1× i 2×": o["s25_1x"] > o["s14f_1x"] and o["s25_2x"] > o["s14f_2x"],
          "2 rozdíl režimů p<0,05 v IS i OOS": i["p_rozdil_jednostranne"] < 0.05 and o["p_rozdil_jednostranne"] < 0.05,
          "3 lepší než základna": o["s25_1x"] > o["zakladna_1x"],
          "4 strážce DSR>=0,95": st["dsr"] >= 0.95}
    out["strazce"] = st; out["kriteria"] = kr; out["proslo"] = f"{sum(kr.values())}/4"
    (K / "vysledky/s25_hmm.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    s[["p_hi", "f_hmm", "base", "r1"]].to_csv(K / "vysledky/s25_signal.csv")
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
