"""Report paperu: časy obchodů v grafu musí dát stejný výsledek jako výpočet deníku (náhodná data)."""
import sys, datetime as dt
from pathlib import Path
import numpy as np, pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
R = pytest.importorskip("report_papir")


def den(rng, krok):
    c = 20000 + np.cumsum(rng.normal(0, krok, 390)); o = np.r_[20000, c[:-1]]; return o, np.maximum(o, c) + 2, np.minimum(o, c) - 2, c, np.ones(390)


@pytest.mark.parametrize("d", [dt.date(2026, 12, 22), dt.date(2026, 12, 18)])  # běžný den a pátek
def test_s14f_sedi_s_denikem(d):
    rng = np.random.default_rng(7); n = 0
    for _ in range(60):
        o, h, l, c, v = den(rng, 6); sig = np.linspace(.0005, .004, 390); pc = 20000 + rng.normal(0, 20); zak, fl = R.P.fs.zakaz_dne(d)
        _, kn, _, k, ob = R.P.fs.den_obchody_den(d, o, h, l, c, v, c, sig, pc, 0, 0.0); x = R.obchody_s14f(o, h, l, c, v, sig, pc, zak, fl)[0]
        assert len(x) == k and sum(t["ciste"] for t in x) == pytest.approx(kn * 1e4, abs=1e-6) and [t["smer"] for t in x] == [p for p, _, _ in ob]; n += k
    assert n > 30


def test_s43_sedi_s_vypoctem():
    rng = np.random.default_rng(8); konce = set()
    for _ in range(80):
        o, h, l, c, _ = den(rng, 5); A = 160.0; z = rng.choice([-1, 1]) * .4; mm = np.arange(390); t = R.obchod_s43((None, o, h, l, c, mm, A, z, 5, 0))
        x = R.T43.den(o, h, l, c, mm, A, t["smer"], 5, .25, True)[0]; konce.add(t["proc"])
        assert t["R"] == pytest.approx((x - R.T43.BODY) / A * 4) and l[t["i2"]] - 1e-6 <= t["vystup"] <= h[t["i2"]] + 1e-6 or t["proc"] == "stop na vstupu"
    assert len(konce) >= 3
