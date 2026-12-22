"""S32: základ = S14f, žádný pohled do budoucnosti, ruční přepočet násobku, stín v paperu."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "paper"), str(K / "scripts"), str(K / "tests")]
import motor_s30 as M, s32_motor as E, s32_papir as Q  # noqa: E402
from test_s29_motor import data  # noqa: E402

VSE = [("V1",), ("V2",), ("V3",), ("V4",), ("V5",), ("V6",), ("V2", "V6", "C")]


def test_bez_nasobku_je_s14f():
    D = M.matice(data(60), **M.NY); r, P = E.beh(D); r2, P2 = M.rada(D, [(0, 14, 1.0)]); assert np.array_equal(P, P2) and np.allclose(r.worst, r2.worst)


def test_budoucnost_nemeni_minulost():
    a = data(); b = a.copy(); hr = a.index[390 * 50 + 200]; b.loc[b.index > hr, ["o", "h", "l", "c", "c_raw"]] *= 1.05; d = pd.Timestamp(hr.tz_convert("America/New_York").date())
    for k in VSE:
        ra, pa = E.beh(M.matice(a, **M.NY), k); rb, pb = E.beh(M.matice(b, **M.NY), k); i = list(ra.index).index(d); assert np.array_equal(pa[:i], pb[:i]) and np.array_equal(pa[i, :201], pb[i, :201]), k


def test_nasobek_rucne():
    D = M.matice(data(80, 3), **M.NY); r, P = E.beh(D, ("V2", "V6", "C")); C = D["C"]; n = 0
    for i, den in enumerate(r.index):
        j = list(D["dny"]).index(den); t = int(np.argmax(P[i] != 0))
        if P[i, t] == 0: continue
        pc = C[j - 1, -1]; s = np.sign(P[i, t]); sd = np.std([C[j - q, -1] / C[j - q - 1, -1] - 1 for q in range(1, 15)], ddof=1); n += 1
        x = np.clip(abs(C[j, t - 1] / pc - 1) / sd, .5, 1.5) * (1.5 if s == np.sign(D["O"][j, 0] / pc - 1) else .5); assert np.isclose(abs(P[i, t]), min(np.clip(x, .5, 1.5), 4 / r.lev.iloc[i]))
    assert n > 10


def test_stin():
    v = Q.vysledky(data(60, 4), od="2015-01-01"); assert len(v) > 30 and v.obchod.any() and (v[["s32_pct", "s14f_pct"]] >= -2.1).all().all() and v.nasobek_max.max() <= 1.5
