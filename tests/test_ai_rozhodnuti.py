import sys
from datetime import datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper"))
import ai_rozhodnuti as ai  # noqa: E402


def cas(h, m, den=22):
    return datetime(2026, 12, den, h, m, tzinfo=ai.NY)


def test_zapis_jen_jednou_a_pred_uzaverkou(tmp_path):
    f = tmp_path / "a.csv"
    ai.zapis(0.5, "CPI", cas(8, 45), f)
    assert ai.nacti(f)[0]["nasobek"] == "0.5"
    for args in [(1, "zmena", cas(9, 0), f), (1, "pozde", cas(9, 25, 23), f), (1, "vikend", cas(8, 0, 26), f),
                 (2, "vic", cas(8, 0, 23), f), (1, " ", cas(8, 0, 23), f)]:
        with pytest.raises(ValueError):
            ai.zapis(*args)
    assert len(ai.nacti(f)) == 1


def test_vyhodnoceni_chybejici_den_je_jedna():
    r = [dict(den="2026-12-22", nasobek="0"), dict(den="2026-12-24", nasobek="0.5")]
    d = [dict(den="2026-12-21", ucet_pct="9"), dict(den="2026-12-22", ucet_pct="-1"),
         dict(den="2026-12-23", ucet_pct="2"), dict(den="2026-12-24", ucet_pct="1")]
    v = ai.vyhodnot(r, d, 500)
    assert (v["dnu"], v["zapsanych"], v["zasahu"]) == (3, 2, 2)
    assert v["s14f_pct"] == 2 and v["ai_pct"] == 2.5 and v["rozdil_pct"] == 0.5


def test_sance_az_po_rozhodnuti_a_jen_jednou(tmp_path):
    ted = datetime(2026, 12, 28, 8, 45, tzinfo=ai.NY)
    r, s = tmp_path / "r.csv", tmp_path / "s.csv"
    ai.zapis(1, "jiný den", datetime(2026, 12, 24, 8, 45, tzinfo=ai.NY), r)
    with pytest.raises(ValueError):
        ai.sance(.2, "x", ted, s, r)
    ai.zapis(1, "x", ted, r)
    ai.sance(.2, "x", ted, s, r)
    with pytest.raises(ValueError):
        ai.sance(.3, "x", ted, s, r)
    assert ai.nacti(s)[0]["p"] == "0.2"
