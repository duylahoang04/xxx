import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper"))
import s14_papir as P


def test_datum_v_poznamce_neprekazi(tmp_path, monkeypatch):
    f = tmp_path / "d.md"; f.write_text("Záloha je ve složce zaloha-2026-12-23.\n"); monkeypatch.setattr(P, "DENIK_MD", f)
    v = dict(den="2026-12-23", obchody=[], ciste_bp=0., ucet_pct=0., nejhorsi_ucet_pct=0., ucet_A_pct=0., ucet_R12_pct=0., R1_zasah=False, R2_polovina=False)
    P.zapis_md(v); P.zapis_md(v)
    assert f.read_text().count("| 2026-12-23 |") == 1


def test_neukoncena_seance_se_neprijme():
    import numpy as np
    import pandas as pd
    t = pd.date_range("2027-05-03 09:30", periods=390, freq="min", tz=P.NY).tz_convert("UTC")
    m = pd.DataFrame({k: np.full(390, 20000.0) for k in ("o", "h", "l", "c", "v")}, index=t)
    assert len(P.matice_dnu(m)[0]) == 1
    assert len(P.matice_dnu(m[:380])[0]) == 0


def test_archiv_doplni_den_po_vypadku(tmp_path, monkeypatch):
    """Den, který Yahoo pošle až později, se doplní; hotové minuty zůstanou beze změny."""
    import pandas as pd
    ted = pd.Timestamp("2026-12-31 21:20", tz="UTC")
    cas = pd.date_range(ted - pd.Timedelta("3D"), ted, freq="1min")
    cely = pd.DataFrame({k: 2.0 for k in "ohlcv"}, index=cas)
    stary = cely.assign(c=1.0)[lambda x: x.index.day != 30]
    monkeypatch.setattr(P, "SLOZKA", tmp_path); monkeypatch.setattr(P, "ARCHIV", tmp_path / "a.parquet")
    monkeypatch.setattr(P.time, "time", lambda: ted.timestamp())
    monkeypatch.setattr(P, "stahni_yahoo", lambda od, do: cely[pd.Timestamp(od, unit="s", tz="UTC"):pd.Timestamp(do, unit="s", tz="UTC")])
    stary.to_parquet(P.ARCHIV)
    n = P.aktualizuj_archiv()
    assert (n.index.day == 30).sum() == 1440 and n.index.is_unique
    assert (n.c[n.index.day == 29] == 1.0).all() and n.c.iloc[-1] == 2.0
