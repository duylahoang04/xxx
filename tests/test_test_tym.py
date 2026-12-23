import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import test_tym as T


def test_protipozice_se_vyrusi_a_nejhorsi_okamzik_se_meri_spolecne():
    c = np.full((1, 390), 100.); c[0, 10:20] = 90.; c[0, 20:] = 105.; l, h = c - 1, c + 1
    lo = np.array([[0, 1., 100., 0, 30, 5., 1., 0.]]); sh = np.array([[0, -1., 100., 0, 30, -5., 1., 0.]])
    U = {"L": T.cesta(lo, l, h, c, 1), "S": T.cesta(sh, l, h, c, 1)}
    d, m, net, gr = T.ucet(U, {"L": 1.}); assert d[0] == 5 and m[0] == -11
    d, m, net, gr = T.ucet(U, {"L": 1., "S": 1.}); assert d[0] == 0 and m[0] == 0 and net[0] == 0 and gr[0] == 210


def test_naklad_a_vysledek_po_konci():
    c = np.full((1, 390), 100.); U = {"L": T.cesta(np.array([[0, 1., 100., 5, 6, 3., 2., .5]]), c, c, c, 1)}
    d, m, *_ = T.ucet(U, {"L": 1.}); assert d[0] == 5 and m[0] == -1


def test_funded_bez_rizika_se_nerusi():
    r = np.full(500, .001); assert T.funded(r, r, 1., 50, 1)[0] == 0


def test_start_challenge():
    r = np.full(400, 1.); assert T.start(r, r * 0, 0)[0] == "prošla"
    r = np.full(400, -1.); assert T.start(r, r, 0)[0] == "padla"
    r = np.zeros(400); assert T.start(r, r, 0)[0] == "nestihla rok" and T.start(r, r, 300)[0] == "běží"
