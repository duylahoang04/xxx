import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import risk_challenge as R


def cesty(seed):  # den z 60 kroků: nejhorší okamžik dne obsahuje i dny, které se vrátily
    e = np.random.default_rng(seed).standard_normal((6000, 60)).cumsum(1) / 60 ** .5; return e[:, -1], np.minimum(e.min(1), 0)


def test_bez_vyhody_nejvys_teoreticky_strop():
    r, w = R.posun(*cesty(1), 0.); p = (R.mc(r, w, .0125, .0125, 0, 0, .02, .0095 / 60 ** .5, 5000, 1, 8000, 3)[:, 0] > 0).mean()
    assert .24 < p < .335  # teorie: 10/20 × 10/16 = 31 %; skluz = o kolik hrubý krok přeskočí stop (0,58 kroku)


def test_mensi_velikost_s_vyhodou_projde_casteji_bez_limitu():
    r, w = R.posun(*cesty(2), 1.); f = lambda v: (R.mc(r, w, v, v, 0, 0, .02, 0., 5000, 1, 3000, 3)[:, 0] > 0).mean()
    assert f(.005) > f(.0125) + .1


def test_brzdy():
    assert R.krok(1.09, 0, .01, .01, 1, 0) == .005 and R.krok(.95, 0, .01, .01, 0, 2) == .005 and abs(R.krok(.95, 0, .01, .01, 0, 1) - .005) < 1e-9
