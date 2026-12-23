"""N21: ruční den, na kterém musí průlom, stop, cíl a konec vyjít přesně."""
import sys
from pathlib import Path
import numpy as np, pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
T = pytest.importorskip("test_n21")


def den(cena):  # 390 minut, svíčka ±0 kolem dané ceny; prvních 30 minut rozpětí 100–110
    c = np.full(390, 105.); c[0], c[1] = 100, 110; c[30:] = cena; return c[None].copy()


def beh(c, h=None, l=None, **k):
    a = dict(roz=np.array([30]), cil=np.array([2.]), stop=np.array([1.]), kon=np.array([300])); a.update(k); return T.mrizka(c, c if h is None else h, c if l is None else l, c, a["roz"], a["cil"], a["stop"], a["kon"])


def test_cil_stop_konec_a_zadny_obchod():
    c = den(105.); c[0, 40] = 110.25; c[0, 41:] = 131; R, S, Q, E = beh(c); assert E[0, 0] == 110.25 and S[0, 0] == 1 and R[0, 0, 0, 0, 0] == 20  # cíl 2 × šířka 10
    c[0, 41:] = 100.; assert beh(c)[0][0, 0, 0, 0, 0] == pytest.approx(-10.25)  # stop 100,25 přeskočen, plní se otevření 100
    c[0, 41:] = 115.; assert beh(c)[0][0, 0, 0, 0, 0] == pytest.approx(4.75)  # konec ve 14:30
    assert np.isnan(beh(den(105.))[0]).all()  # bez průrazu


def test_short_a_prednost_stopu():
    c = den(105.); c[0, 40] = 99.75; c[0, 41:] = 99; R, S, _, E = beh(c); assert S[0, 0] == -1 and E[0, 0] == 99.75 and R[0, 0, 0, 0, 0] == pytest.approx(.75)
    h, l = c.copy(), c.copy(); h[0, 50], l[0, 50] = 120, 70; assert beh(c, h, l)[0][0, 0, 0, 0, 0] == pytest.approx(-10)  # v téže minutě stop i cíl
