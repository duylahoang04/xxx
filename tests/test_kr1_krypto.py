"""KR1 krypto: žádný pohled do budoucnosti u všech tří noh, ruční přepočet obchodu po likvidaci, placebo 10 signálů."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from krypto_10_signalu import signaly, svicky  # noqa: E402
from krypto_strategie import likvidace_denne, likvidace_priprav, likvidace_udalosti, novacci, trend, vesmir  # noqa: E402


def panel(n=400, m=15, seed=1):
    r = np.random.default_rng(seed); t = pd.date_range("2022-01-01", periods=n, tz="UTC"); c = ["BTCUSDT"] + [f"M{i}USDT" for i in range(m - 1)]
    O = pd.DataFrame(100 * np.exp(r.normal(0, .03, (n, m)).cumsum(0)), t, c); O.iloc[:200, -2:] = np.nan
    Q = pd.DataFrame(r.uniform(1e7, 1e9, (n, m)), t, c).where(O.notna()); return O, Q, pd.DataFrame(1e-4, t, c)


def test_budoucnost_nemeni_minulost_denni_nohy():
    O, Q, F = panel(); O2, Q2 = O.copy(), Q.copy(); k = 300; O2.iloc[k + 1:] *= 1.3; Q2.iloc[k + 1:] *= 5
    for f in (trend, lambda *a: novacci(*a, od_data="2022-02-01")):
        a, b = f(O, Q, F), f(O2, Q2, F); assert np.allclose(a.iloc[:k], b.iloc[:k], equal_nan=True) and a.iloc[:k].abs().sum() > 0


def test_likvidace_rucne_a_bez_budoucnosti(tmp_path):
    r = np.random.default_rng(2); t = pd.date_range("2024-01-01", periods=288 * 20, freq="5min", tz="UTC"); c = 100 * np.exp(r.normal(0, .001, len(t)).cumsum()); p = 288 * 12 + 2
    c[p:] *= .95; o = np.r_[c[0], c[:-1]]; oi = np.full(len(t), 1e6); oi[p:] *= .9
    pd.DataFrame(dict(t=t, s="AUSDT", o=o, h=c, l=c, c=c)).to_parquet(tmp_path / "vesmir_5m.parquet")
    pd.DataFrame(dict(create_time=(t + pd.Timedelta("5min")).strftime("%Y-%m-%d %H:%M:%S"), symbol="AUSDT", sum_open_interest=oi)).to_parquet(tmp_path / "vesmir_oi.parquet")
    U = pd.DataFrame(True, pd.date_range("2024-01-01", periods=20, tz="UTC"), ["AUSDT"]); x = likvidace_priprav(tmp_path, U, "2024-01-10", "2024-01-20"); e = likvidace_udalosti(x)
    assert len(e) == 1 and e.t.iloc[0] == t[p]; assert np.isclose(e.hrube.iloc[0], o[p + 1 + 48] / o[p + 1] - 1)
    g = likvidace_denne(e, "2024-01-10", "2024-01-20"); assert np.isclose(g.sum(), .1 * (e.hrube.iloc[0] - 16e-4))


def test_10_signalu_nevidi_budoucnost():
    r = np.random.default_rng(3); n = 6000; c = 100 * np.exp(r.normal(0, .002, n).cumsum()); d = pd.DataFrame(dict(t=pd.date_range("2024-01-01", periods=n, freq="5min", tz="UTC"), o=c, h=c * 1.001, l=c * .999, c=c))
    d2 = d.copy(); k = 4500; d2.loc[k:, ["o", "h", "l", "c"]] *= 1.1; a, b = signaly(svicky(d, 15)), signaly(svicky(d2, 15))
    for j in a: assert np.array_equal(a[j][:k // 3], b[j][:k // 3]), j
