"""Přehrání challenge: cíl, brzda před cílem, denní stop a pevných −10 % na umělých dnech."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
C = pytest.importorskip("challenge_2026")
D = lambda x, w: pd.DataFrame(dict(x=x, w=w, n=1), index=pd.bdate_range("2026-01-01", periods=len(x)))


def test_projde_a_brzda_zpomali():
    d = D([1.] * 40, [0.] * 40); a, b = C.challenge(d, 0, 1, 1, False)[0], C.challenge(d, 0, 1, 1, True)[0]
    assert a["stav"] == b["stav"] == "PROŠLA" and a["do"] == str(d.index[15])[:10] and b["do"] > a["do"]  # 10 + 6 dní po 1 %


def test_stop_a_celkova_ztrata():
    d = D([-5.] * 20, [-6.] * 20); q = C.challenge(d, 0, 1, 1)[0]
    assert q["stav"] == "−10 %" and q["do"] == str(d.index[5])[:10]  # každý den −2,02 % díky dennímu stopu, šestý den pod −10 %
    assert C.challenge(d, 0, 1, 1, stop=99)[0]["stav"] == "denní limit" and len(C.challenge(d, 0, 1, 1, pokusy=9)) == 4
