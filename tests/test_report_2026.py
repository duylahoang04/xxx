"""Report 2026: denní stop, challenge a součet dnů."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
Q = pytest.importorskip("report_2026")


def test_stop_a_challenge():
    d, z = Q.stopni(np.array([.01, .03]), np.array([-.005, -.015])); assert list(z) == [False, True] and d[1] == pytest.approx(-.0152)
    D = pd.bdate_range("2026-01-05", periods=60); r = np.full(60, .01); s = Q.challenge(D, r, np.minimum(r, 0), 0); assert s[0] == "prošla" and s[4] == D[11]  # 8 dnů po 1 % a pak poloviční velikost
    r = np.full(60, -.014); s = Q.challenge(D, r, r, 0); assert s[0] == "padla" and s[2] == D[11]  # každý týden konec po třech ztrátách


def test_ulozeny_vysledek_sedi():
    o = json.loads((K / "vysledky/report_2026.json").read_text())["sestavy"]
    for s in o.values(): assert sum(s["mesice"]) == pytest.approx(s["rok"], abs=.1) and sum(s["den"]) == pytest.approx(s["rok"], abs=.1) and min(s["den"]) >= -1.53
