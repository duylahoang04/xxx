"""N23: umělé minuty s ručně spočítaným výsledkem."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
T = pytest.importorskip("test_n23")


def beh(c, sig=None, lh=110., ll=90., at=1., zac=600, **k):
    """Cena po minutách (svíčka od závěru k závěru), hladiny a ATR stálé, začátek v minutě zac."""
    c = np.asarray(c, float); o = np.r_[c[0], c[:-1]]; n = len(c); f = lambda x: np.full(n, float(x)); m = (zac + np.arange(n)) % 1440; s = np.zeros(n)
    for i, z in (sig or {}).items(): s[i] = z
    return T.beh(o, np.maximum(o, c), np.minimum(o, c), c, m, m == 1020, s, f(lh), f(ll), f(at), 1020, .0025, **k)


def test_pivot_se_zna_az_po_potvrzeni():
    H = np.array([1, 2, 3, 9, 3, 2, 1, 1, 1.]); p = T.pivoty(H, 3); assert np.isnan(p[5]) and p[6] == 9 and p[8] == 9


def test_prulom_cil_a_hladina_jen_jednou():
    R = beh([109, 109.5, 111, 112.5, 109, 111, 113]); assert len(R) == 1 and R[0][2:4] == (1, 0) and R[0][4] == 110 and R[0][5] == 112
    Z = beh([91, 90.5, 89, 87.5, 91, 89, 87]); assert len(Z) == 1 and Z[0][2] == -1 and Z[0][4] == 90 and Z[0][5] == 88


def test_stop_prulomu():
    R = beh([109, 110.5, 105, 101, 100]); assert R[0][4] == 110 and R[0][5] == pytest.approx(102)


def test_konec_prulomu_na_zavreni_1545():
    R = beh([109, 110.5] + [110.5] * 60, zac=890); assert R[0][5] == 110.5 and (890 + R[0][1]) == T.KON_BO


def test_momentum_vstup_stop_a_vystup_na_otevreni():
    c = [100.] * 3 + list(np.linspace(100, 104, 60)); R = beh(c, {3: 1}, 1e9, -1e9, zac=840); assert R[0][3] == 1 and R[0][4] == 100 and 840 + R[0][1] == T.KON_MO and R[0][5] == pytest.approx(c[R[0][1] - 1])
    R = beh([100, 100, 100, 99, 98], {2: 1}, 1e9, -1e9); assert R[0][5] == pytest.approx(99.75)


def test_dotyk_behem_pozice_hladinu_spotrebuje():
    c = [100, 100, 100, 111, 105, 100, 99.7, 105, 111]; assert [r[3] for r in beh(c, {2: 1}, ll=-1e9)] == [1]
