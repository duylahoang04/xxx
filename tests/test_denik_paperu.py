import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper"))
import s14_papir as P


def test_datum_v_poznamce_neprekazi(tmp_path, monkeypatch):
    f = tmp_path / "d.md"; f.write_text("Záloha je ve složce zaloha-2026-12-23.\n"); monkeypatch.setattr(P, "DENIK_MD", f)
    v = dict(den="2026-12-23", obchody=[], ciste_bp=0., ucet_pct=0., nejhorsi_ucet_pct=0., ucet_A_pct=0., ucet_R12_pct=0., R1_zasah=False, R2_polovina=False)
    P.zapis_md(v); P.zapis_md(v)
    assert f.read_text().count("| 2026-12-23 |") == 1
