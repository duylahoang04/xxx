"""Stín Twin: umělé minuty, skončená a neskončená seance."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
W = pytest.importorskip("twin_papir")


def minuty(konec, rust=0.):
    """Klidný trh 40 dnů v pásmu ±0,2 %, den 11. 3. 2026 roste od 8:45 Chicaga o rust; data končí v čase konec."""
    t = pd.date_range("2026-01-20 17:00", konec, freq="1min", tz="America/Chicago"); m = t.hour * 60 + t.minute; t = t[(m < 960) | (m >= 1020)]; t = t[~((t.dayofweek == 5) | ((t.dayofweek == 4) & (t.hour >= 16)) | ((t.dayofweek == 6) & (t.hour < 17)))]
    c = 20000 * (1 + .002 * np.sin(np.arange(len(t)) / 300)); c *= np.where(t >= pd.Timestamp("2026-03-11 08:45", tz="America/Chicago"), 1 + rust, 1); o = np.r_[c[0], c[:-1]]; return pd.DataFrame(dict(o=o, h=np.maximum(o, c), l=np.minimum(o, c), c=c), t.tz_convert("UTC"))


def test_momentum_se_zapise_po_konci_seance():
    D, O = W.vysledky(minuty("2026-03-11 15:59", .01), "2026-03-11"); assert set(D.verze) == {"kopie", "maly_stop"} and set(D.den) == {"2026-03-11"}
    r = O[(O.mo == 1) & (O.verze == "kopie")].iloc[0]; assert r.smer == 1 and r.cas1.endswith("15:00") and r.cas2.endswith("20:50") and r.proc == "konec dne" and r.ciste_bp == pytest.approx((r.vystup / r.vstup - 1) * 1e4 - .78, abs=.01) and r.pct == pytest.approx(r.paka * r.ciste_bp / 100, abs=.001)


def test_neskoncena_seance_se_nezapise():
    assert "2026-03-11" not in set(W.vysledky(minuty("2026-03-11 13:00", .01), "2026-03-10")[0].den)
    assert "2026-03-11" in set(W.vysledky(minuty("2026-03-11 18:00", .01), "2026-03-10")[0].den)


def test_propad_a_zprava():
    assert W.propad([1, -2, -1, 3]) == -3 and W.propad([-1, -1]) == -2
    D = pd.DataFrame(dict(den=["2026-12-24"], verze=["kopie"], obchodu=[1], ciste_bp=[-10.], pct=[-9.])); assert "PODMÍNKA KONCE SPLNĚNA" in W.zprava(D) and "zatím žádný" in W.zprava(D[:0])
