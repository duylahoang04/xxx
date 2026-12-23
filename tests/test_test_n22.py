"""N22: umělé dny s ručně spočítaným výsledkem."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
T = pytest.importorskip("test_n22")


def den(cesta):
    """Cena po minutách podle bodů (minuta, cena); svíčka od závěru k závěru bez knotů."""
    c = np.interp(np.arange(390), *zip(*cesta)); o = np.r_[c[0], c[:-1]]; return o, np.maximum(o, c), np.minimum(o, c), c


def test_long_na_2R_a_zrcadlo():
    o, h, l, c = den([(0, 110), (20, 99), (30, 98), (60, 120), (389, 120)]); d = c - o
    e, sl, j, R, q = T.uroven(o, h, l, c, d, 100., 20., 5, .25, 60, 330, 385, .25, False)
    assert sl == pytest.approx(l[:j].min() - .25) and c[j - 1] > 100 and e == o[j] and R == 1.5 and h[q] >= e + 2 * (e - sl)
    D = pd.Timestamp("2020-01-02"); v = np.ones(390); m = lambda x: 220 - x
    A = T.beh([(D, (120., 100., 110.), (112., 108., 110.), o, h, l, c, v)]); B = T.beh([(D, (120., 100., 110.), (112., 108., 110.), m(o), m(l), m(h), m(c), v)])
    assert A[A.misto == "VAL v klidu"].R.iloc[0] == 1.5 and B[B.misto == "VAH v klidu"].R.iloc[0] == 1.5 and list(B.smer) == [-1]


def test_propad_zadny_obchod_a_stop():
    o, h, l, c = den([(0, 110), (20, 99), (40, 90), (389, 130)]); assert T.uroven(o, h, l, c, c - o, 100., 20., 5, .25, 60, 330, 385, .25, False)[2] == 0
    o, h, l, c = den([(0, 110), (20, 99), (30, 98), (40, 103), (60, 80), (389, 80)]); assert T.uroven(o, h, l, c, c - o, 100., 20., 5, .25, 60, 330, 385, .25, False)[3] == pytest.approx(-1)


def test_kontext():
    assert T.urovne((100, 90, 95), (110, 101, 105))[0][:2] == (1, 100) and T.urovne((100, 90, 95), (89, 80, 85))[0][:2] == (-1, 90) and [u[0] for u in T.urovne((100, 90, 95), (99, 91, 95))] == [1, -1]
