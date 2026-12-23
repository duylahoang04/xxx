import sys
from pathlib import Path

import numpy as np, pandas as pd
from scipy.special import expit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import test_velky_den as T
from velky_den_ai import cislo


def _svet(sila_ai, s=4):
    g = np.random.default_rng(s); i = pd.bdate_range("2012-01-02", "2026-11-30"); n = len(i)
    v = np.exp(2.9 + .3 * g.standard_normal(n)); zprava = g.standard_normal(n)
    velky = (g.random(n) < expit(-1.2 + 3 * (np.log(v) - 2.9) + zprava)).astype(int)
    t = pd.DataFrame(dict(vix=v, noc=.005 * g.standard_normal(n), m5=np.exp(-5 + .3 * g.standard_normal(n)), m22=np.exp(-5 + .3 * g.standard_normal(n)), udalost=np.where(g.random(n) < .1, "CPI", ""), velky=velky), i)
    ai = pd.Series(expit(-1.2 + 3 * (np.log(v) - 2.9) + sila_ai * zprava + .5 * g.standard_normal(n)), i)["2024-08":]
    return T.vyhodnot(t, ai)[0]


def test_ai_se_zpravou_pozna_a_bez_ni_ne():
    assert _svet(1.0)["B_prosla"]
    assert sum(_svet(0.0, s)["B_prosla"] for s in range(10, 22)) <= 2  # falešně projde asi 5 % světů


def test_cteni_odpovedi():
    assert cislo("text Probability: 32%") == .32 and cislo("nic") is None
