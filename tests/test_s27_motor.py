"""Umělá data: motor S27 musí najít vložený obrat, nenajít nic v šumu a počítat náklady ručně ověřitelně."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import test_s27 as T27  # noqa: E402


def svet(fi, seed=0):
    dny = pd.bdate_range("2011-12-01", "2025-11-28"); n = len(dny); g = np.random.default_rng(seed)
    gex = pd.Series(np.repeat(g.choice([-1.0, 1.0], n // 10 + 1, p=[.2, .8]), 10)[:n], index=dny); vix = pd.Series(16.0, index=dny)
    p = np.empty(n); p[0] = 10_000; r = np.zeros(n)
    for i in range(1, n):
        obrat = -fi * r[i - 1] if i > 1 and gex.iloc[i - 2] < 0 else 0
        r[i] = obrat + g.normal(0, .01); p[i] = p[i - 1] * (1 + r[i])
    return dny, T27.tabulka(dny, p, p, p, p, [("A", "A")] * n, gex.to_dict(), vix.to_dict(), p, p, set())


def test_najde_vlozeny_obrat_a_nic_v_sumu():
    d, t = svet(.4); r, _ = T27.hodnot(t, d)
    assert r["sharpe_oos"] > .5 and r["krit"]["k4"] and r["krit"]["k5"] and abs(r["sklon_neg"] + .4) < .15
    s = [T27.hodnot(t2, d2)[0] for d2, t2 in (svet(0, k) for k in range(1, 6))]
    assert np.mean([x["sharpe_oos_hrube"] for x in s]) < .5 and sum(x["krit"]["k5"] for x in s) <= 1


def test_naklady_a_noc_rucne():
    d = pd.DatetimeIndex(["2024-01-08", "2024-01-09", "2024-01-10", "2024-01-11", "2024-01-12", "2024-01-15"])
    p = np.array([100., 99, 100, 100, 100, 100]) * 100; k = [("A", "A")] * 6
    t = T27.tabulka(d, p, p, p, p, k, {x: -1. for x in d}, {x: 16. for x in d}, p, p, set())
    assert list(t.vstup) == list(d[1:4])  # pátek -> pondělí se nedrží
    w = min(.01 / (16 / 252 ** .5 / 100), T27.OREZ) * T27.CIL / (16 / 252 ** .5 / 100)
    assert abs(t.w0[0] - w) < 1e-9
    _, c, _ = T27.ucet(t.iloc[:1], np.ones(1), d)
    assert abs(c[d[2]] - (w * (10000 / 9900 - 1) - w * .975 / 9900 - w * .975 / 10000 - w * 2.6e-4)) < 1e-12
