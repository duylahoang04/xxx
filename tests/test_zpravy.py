from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from zpravy import bot, hodnoceni, kalendar, zdroje

NY = ZoneInfo("America/New_York")
F = Path(__file__).parent / "fixtures"
KOREN = Path(__file__).resolve().parent.parent
V1 = {"pred_minut": 30, "po_minut": 30, "drzeni_pres_udalost": "povolit", "zavrit_minut_pred": 5,
      "konec_drzeni_ny": "16:00"}
V2 = {**V1, "drzeni_pres_udalost": "zakazat"}


def ny(*a):
    return datetime(*a, tzinfo=NY)


@pytest.fixture
def cpi():
    return [kalendar.Udalost("CPI", ny(2027, 1, 13, 8, 30).astimezone(timezone.utc))]


def test_kalendar_se_nacte_a_cas_je_utc():
    ud = kalendar.nacti_kalendar(KOREN / "config/kalendar_udalosti.yaml")
    fomc = [u for u in ud if u.typ == "FOMC" and u.cas.date().isoformat() == "2027-01-27"][0]
    assert fomc.cas.hour == 19  # 14:00 NY v zimě = 19:00 UTC
    leto = [u for u in ud if u.typ == "FOMC" and u.cas.date().isoformat() == "2027-06-09"][0]
    assert leto.cas.hour == 18  # letní čas: 14:00 NY = 18:00 UTC
    assert ud == sorted(ud, key=lambda u: u.cas)


def test_chybejici_mesice_hlasi_neuplny_kalendar():
    ud = kalendar.nacti_kalendar(KOREN / "config/kalendar_udalosti.yaml")
    chybi = kalendar.chybejici_mesice(ud, ["CPI", "NFP"], 2027)
    assert 6 in chybi["CPI"] and 1 in chybi["NFP"]


@pytest.mark.parametrize("h,m,povoleno", [(7, 59, True), (8, 0, False), (8, 30, False), (8, 59, False), (9, 0, True)])
def test_okno_30_30(cpi, h, m, povoleno):
    assert kalendar.rozhodni(ny(2027, 1, 13, h, m), cpi, V1).nove_vstupy is povoleno


def test_v1_povoli_londynsky_obchod_ktery_drzi_pres_cpi(cpi):
    # Londýn 09:00 London = 04:00 NY; pozice drží do 16:00 NY -> překryje CPI v 8:30
    r = kalendar.rozhodni(ny(2027, 1, 13, 4, 0), cpi, V1)
    assert r.nove_vstupy and r.zavrit_otevrene_do is None


def test_navrh_v2_zakaze_drzeni_pres_zpravu(cpi):
    r = kalendar.rozhodni(ny(2027, 1, 13, 4, 0), cpi, V2)
    assert not r.nove_vstupy
    assert r.zavrit_otevrene_do == ny(2027, 1, 13, 8, 25).astimezone(timezone.utc)


def test_v2_po_zprave_zase_povoli(cpi):
    assert kalendar.rozhodni(ny(2027, 1, 13, 9, 30), cpi, V2).nove_vstupy


def test_cas_bez_zony_je_chyba(cpi):
    with pytest.raises(ValueError):
        kalendar.rozhodni(datetime(2027, 1, 13, 8, 30), cpi, V1)


def test_rss_fed():
    zp = zdroje.parsuj_rss((F / "fed.xml").read_bytes(), "fed", datetime(2027, 1, 27, 19, 0, 20, tzinfo=timezone.utc))
    assert len(zp) == 2 and zp[0].titulek.startswith("Federal Reserve issues FOMC")
    assert zp[0].zpozdeni_s() == 20


def test_atom_a_bybit():
    t = datetime(2027, 1, 27, 19, 1, tzinfo=timezone.utc)
    a = zdroje.parsuj_rss((F / "atom.xml").read_bytes(), "status", t)
    assert a[0].odkaz == "https://status.example.com/1" and a[0].publikovano.minute == 0
    b = zdroje.parsuj_bybit((F / "bybit.json").read_text(), "bybit", t)
    assert b[0].titulek.startswith("Bybit Will Delist") and b[0].publikovano is not None


def test_hodnoceni_rozlisi_dulezite_a_nedulezite():
    fomc = hodnoceni.ohodnot_pravidly("Federal Reserve issues FOMC statement",
                                      "lower the target range for the federal funds rate", 3)
    zapis = hodnoceni.ohodnot_pravidly("Minutes of the Board's discount rate meetings", "", 1)
    hack = hodnoceni.ohodnot_pravidly("Exchange hacked, BTC withdrawals suspended", "", 1)
    assert fomc.skore >= 8 and hack.skore >= 8
    assert zapis.skore <= 2


def test_spoj_stav_neplanovana_pauza(cpi):
    ted = ny(2027, 1, 13, 10, 0).astimezone(timezone.utc)
    pl = kalendar.rozhodni(ted, cpi, V1)
    s = bot.spoj_stav(pl, ny(2027, 1, 13, 11, 0).astimezone(timezone.utc), "hack", ted)
    assert s["nove_vstupy_povoleny"] is False and "hack" in s["duvod"]
    assert bot.spoj_stav(pl, None, "", ted)["nove_vstupy_povoleny"] is True
