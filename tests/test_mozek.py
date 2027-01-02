"""Když spadne: spusť python3 scripts/propoj_mozek.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import propoj_mozek as M


def test_nic_neplave():
    assert not any(M.plave().values()), M.plave()


def test_zamcena_zadani_bez_zmeny():
    assert not [f for f in M.soubory() if f.endswith(".md") and "prereg" in f and M.Z in (M.K / f).read_text(encoding="utf8")]
