"""Agenti a robot na jednom zkušebním účtu: každý půlku, cizí obchod se neplete."""
import sys
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace as N
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "agenti"))
import agent_4_exekuce as E, mt5_spojeni as P, spolecne as S  # noqa: E402

TED = datetime(2027, 1, 5, 15, 30, 3, tzinfo=timezone.utc)  # 10:30:03 New York


class Falesny:
    """Nejmenší MT5: jeden trh, hedging, příkazy se hned vyplní."""
    def __init__(s, cizi=(), hedging=True):
        s.poz = [N(symbol="US100.cash", magic=m, type=0, volume=1., ticket=i, profit=0.) for i, m in enumerate(cizi, 1)]; s.prikazy = []; s.h = hedging
    def __getattr__(s, j):
        if j.isupper(): return {"ACCOUNT_MARGIN_MODE_RETAIL_HEDGING": 2, "TRADE_RETCODE_DONE": 10009, "POSITION_TYPE_BUY": 0, "ORDER_TYPE_BUY": 0, "ORDER_TYPE_SELL": 1}.get(j, -abs(hash(j)) - 1)
        raise AttributeError(j)
    def account_info(s): return N(login=1, trade_mode=s.ACCOUNT_TRADE_MODE_DEMO, margin_mode=2 if s.h else 0)
    def positions_get(s): return tuple(s.poz)
    def symbol_select(s, *a): return True
    def symbol_info(s, x): return N(trade_tick_size=.01, trade_tick_value=.01, volume_max=1000., volume_min=.01, volume_step=.01, trade_stops_level=0, point=.01, digits=2, filling_mode=1)
    def symbol_info_tick(s, x): return N(bid=20000., ask=20001.)
    def order_send(s, r): s.prikazy.append(r); s.poz.append(N(symbol=r["symbol"], magic=r["magic"], type=r["type"], volume=r["volume"], ticket=99, profit=0.)); return N(retcode=10009, price=r["price"], comment="")


def beh(tmp_path, monkeypatch, vedle, cizi, hedging=True):
    f = Falesny(cizi, hedging); monkeypatch.setattr(P, "pripoj", lambda *a: f); monkeypatch.setattr(S, "DATA", tmp_path)
    b = E.Mt5(dict(ucet=1, strategie="S14f", symbol="US100.cash", max_zpozdeni_min=5, vedle_robota=vedle), TED)
    d = dict(den="2027-01-05", vynechat="", cil=dict(smer=1, vstup_ny="10:30", cena=20000.), paka=2.)
    b.srovnej(dict(strategie=dict(S14f=dict(dnes=d, konec=960, stop=None, cil=None))), dict(zavrit_vse=False, povoleno=True, duvod="", equity=100000., zbyva_dnes=1500., max_paka=4)); return f


def test_sami_maji_plnou_velikost(tmp_path, monkeypatch):
    p, = beh(tmp_path, monkeypatch, False, []).prikazy
    assert p["volume"] == pytest.approx(200000 / 20001, abs=.01)


def test_bez_nastaveni_cizi_obchod_zastavi(tmp_path, monkeypatch):
    with pytest.raises(RuntimeError, match="cizí"): beh(tmp_path, monkeypatch, False, [P.MAGIC_ROBOTA])


def test_vedle_robota_pulka_a_stejny_stop(tmp_path, monkeypatch):
    plny = beh(tmp_path, monkeypatch, False, []).prikazy[0]; (tmp_path / "exekuce.json").unlink(missing_ok=True)
    f = beh(tmp_path, monkeypatch, True, [P.MAGIC_ROBOTA]); p, = f.prikazy
    assert p["volume"] == pytest.approx(plny["volume"] / 2, abs=.01) and p["sl"] == pytest.approx(plny["sl"], abs=.5)
    assert any(x.magic == P.MAGIC_ROBOTA for x in f.poz)


def test_vedle_robota_rucni_obchod_porad_zastavi(tmp_path, monkeypatch):
    with pytest.raises(RuntimeError, match="cizí"): beh(tmp_path, monkeypatch, True, [0])


def test_slucujici_ucet_odmitne(tmp_path, monkeypatch):
    with pytest.raises(RuntimeError, match="slučuje"): beh(tmp_path, monkeypatch, True, [], hedging=False)


def test_cislo_robota_sedi():
    assert f"#define MAGIC {P.MAGIC_ROBOTA}" in (S.Path(__file__).resolve().parent.parent / "mt5/S14f_robot.mq5").read_text(encoding="utf8")


def test_nastaveni_v_repu_je_vypnute():
    e = S.nacti_exekuci(); assert e["kam"] == "nanecisto" and e["vedle_robota"] is False
