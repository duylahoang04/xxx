"""Stín S30: součet noh, násobek a denní stop na umělých datech."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "paper"), str(K / "scripts"), str(K / "tests")]
import s30_papir as Q  # noqa: E402
from test_s29_motor import data  # noqa: E402


def frankfurt(d):
    d = d.copy(); d.index = (d.index.tz_convert("America/New_York").tz_localize(None) - pd.Timedelta(minutes=30)).tz_localize("Europe/Berlin").tz_convert("UTC")
    e = d.copy(); e.index = e.index + pd.Timedelta(minutes=120); return pd.concat([d, e[~e.index.isin(d.index)]]).sort_index()


def test_soucet_noh_a_stop():
    n, d = data(60, 1), frankfurt(data(60, 2)); v = Q.vysledky(n, d, od="2015-01-01"); assert len(v) > 30 and v.ma_dax.any() and v.ma_nq.any()
    k = ~v["stop"].astype(bool); assert np.allclose(v.ucet_pct[k], (v.dax_pct + v.nq_pct)[k], atol=1e-3)
    z = Q.vysledky(n, d, od="2015-01-01", k=30.0); s = z["stop"].astype(bool); assert s.any() and np.allclose(z.ucet_pct[s], -(Q.STOP + Q.SKLUZ) * 100) and (z.ucet_pct >= -2.1).all()


def test_zprava_v_tydnech_s_jinym_casem():
    """10. 3. 2020: New York už má letní čas, Berlín ne, 8:30 NY = 13:30 Berlín. 11. 2. 2020 je to 14:30."""
    videl = {}; puvodni = Q.S30.M.rada, Q.S30.M.matice, Q.S30.ZPR
    dny = pd.DatetimeIndex(["2020-02-11", "2020-03-10", "2020-03-12"])
    try:
        Q.S30.M.matice = lambda *a, **k: {"dny": dny}; Q.S30.M.rada = lambda D, c, objem, nove: (videl.update(n=nove), (None, None))[1]; Q.S30.ZPR = set(dny[:2])
        Q.S30.noha_dax(d=1, zprava_dle_ny=True); assert videl["n"].tolist() == [[300, 330], [240, 270], [10 ** 6, -1]]
        Q.S30.noha_dax(d=1); assert videl["n"].tolist()[:2] == [[300, 330], [300, 330]]
    finally:
        Q.S30.M.rada, Q.S30.M.matice, Q.S30.ZPR = puvodni
