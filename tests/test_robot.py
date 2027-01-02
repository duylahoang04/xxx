"""Robot v repu musí být složený z aktuálního indikátoru."""
import sys
from pathlib import Path
M = Path(__file__).parent.parent / "mt5"; sys.path.insert(0, str(M))
import vyrob_robota  # noqa: E402


def test_robot_odpovida_zdroji():
    assert (M / "S14f_robot.mq5").read_text(encoding="utf-8-sig") == vyrob_robota.sloz()


def test_robot_bez_cisla_uctu_neobchoduje():
    s = vyrob_robota.sloz(); assert "InpUcet       = 0;" in s and s.index("InpUcet <= 0") < s.index("Limity(dnes);")
