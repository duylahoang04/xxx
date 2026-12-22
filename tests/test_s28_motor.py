import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import test_s28 as T


def test_casy_letni_a_zimni():
    c = T.casy(pd.DatetimeIndex(["2024-01-15", "2024-07-15"]))
    f = lambda x: [t.strftime("%H:%M") for t in x.round("min")]
    assert f(c["T"][0]) == ["00:55", "00:55"] and f(c["T"][1]) == ["07:00", "06:00"] and f(c["E"][1]) == ["13:00", "12:00"]


def test_noha_smer_a_prubeh():
    i = pd.date_range("2024-01-15 07:00", periods=11, freq="min", tz="UTC"); o = np.linspace(100, 101, 11)
    d = pd.DataFrame(dict(o=o, h=o + .5, l=o - .5, c=o), index=i)
    r, w = T.noha(d, i[:1], i[10:], -1)
    assert np.isclose(r[0], -.01) and w[0] < r[0]
