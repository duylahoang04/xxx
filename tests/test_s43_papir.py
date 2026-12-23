"""Stín S43 v paperu: umělá data, ruční výpočet výsledku."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
S43 = pytest.importorskip("s43_papir")


def data(skok, posledni_minuta=959):
    """20 dnů s rozpětím 100 bodů a cenou 20 000; poslední den začne o `skok` bodů jinde a roste o 1 bod za minutu."""
    kusy = []
    for i, d in enumerate(pd.bdate_range("2026-11-02", periods=20)):
        t = pd.date_range(d - pd.Timedelta(hours=6), d + pd.Timedelta(minutes=959), freq="min", tz="America/New_York")
        c = np.full(len(t), 20000.0); r = (t.normalize() == pd.Timestamp(d, tz=t.tz)) & (t.hour * 60 + t.minute >= 570); h, l = c.copy(), c.copy()
        k = np.flatnonzero(r); h[k[100]] = 20050; l[k[200]] = 19950
        if i == 19:
            c[k] = 20000 + skok + np.arange(len(k)); h, l = c.copy(), c.copy()
        x = pd.DataFrame(dict(o=c, h=h, l=l, c=c, v=1.0), index=t); m = t.hour * 60 + t.minute
        kusy.append(x if i < 19 else x[(~r) | (m <= posledni_minuta)])
    x = pd.concat(kusy); return x[~x.index.duplicated()].tz_convert("UTC")


def test_silny_den_dojde_na_cil():
    v = S43.vysledky(data(60), "2026-11-27").iloc[-1]
    assert v.smer == 1 and v.hrube_R == pytest.approx(4.0) and v.ciste_R == pytest.approx(4 - 1.95 / 25, abs=1e-3) and v.ucet_pct == pytest.approx(v.ciste_R / 2, abs=1e-3)


def test_slaby_den_se_neobchoduje():
    v = S43.vysledky(data(5), "2026-11-27").iloc[-1]
    assert v.smer == 0 and v.ciste_R == 0


def test_nedokoncena_seance_se_nezapise():
    assert S43.vysledky(data(60, 800), "2026-11-27").empty


def test_podminka_konce():
    x = pd.DataFrame(dict(smer=1, ciste_R=-1.0, ucet_pct=-.5), index=[f"d{i}" for i in range(25)])
    assert "PODMÍNKA KONCE" in S43.zprava(x) and "PODMÍNKA KONCE" not in S43.zprava(x[:5])
