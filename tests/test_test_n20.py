"""Kontrola enginu N20: pravidla plnění a to, že vstup nevidí budoucnost."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import test_n20 as T  # noqa: E402


def den(cesta):
    """Jeden den: do 9:30 cena 100, pak zadaná cesta po minutách (otevření = minulý závěr)."""
    c = np.full(1380, 100.); c[930:930 + len(cesta)] = cesta; c[930 + len(cesta):] = cesta[-1]; o = np.r_[100., c[:-1]]
    M = np.zeros((8, 1, 1380)); M[0, 0], M[1, 0], M[2, 0], M[3, 0] = o, np.maximum(o, c) + .5, np.minimum(o, c) - .5, c; M[4] = 100.; M[5:] = 50.; return M


def beh(M, **p):
    X = dict(M=M, A=np.array([20.]), D=[0]); ny = np.array([930]); return T._p(X, ny, *T.orb(X, ny, 5), np.zeros(1, np.int64), dict(zac=5, tf=5, sx=1., cil=2., **p))


def test_long_cil_a_stop():
    nahoru = beh(den([100, 101, 100, 99, 100, 100, 101, 102, 103, 104] + [104 + i for i in range(1, 30)]))
    assert len(nahoru) == 1; _, d, risk, x, w, j, t = nahoru[0]
    assert d == 1 and j == 940 and risk == 3. and x == 6.  # úvodní rozpětí 98,5–101,5; vstup na otevření minuty po závěru 5min svíčky
    dolu = beh(den([100, 101, 100, 99, 100, 100, 101, 102, 103, 104] + [104 - 2 * i for i in range(1, 30)]))
    assert dolu[0][3] == -3. and dolu[0][4] == -3.  # první obchod končí na stopu


def test_vstup_nevidi_budoucnost():
    a = den([100, 101, 100, 99, 100, 100, 101, 102, 103, 104] + [104] * 30); b = a.copy(); b[:4, 0, 940:] += np.linspace(0, -40, 440)
    r, s = beh(a), beh(b); assert (r[0][[1, 2, 5]] == s[0][[1, 2, 5]]).all()


def test_obchod_v_jedne_minute_ma_prednost_stop():
    o = np.array([10., 10.]); assert T.obchod(o, np.array([15., 15.]), np.array([5., 5.]), 0, 10., 1, 2., 3., 0., 1)[0] == -2.
