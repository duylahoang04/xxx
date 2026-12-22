import json, subprocess, sys
from pathlib import Path
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import strazce_dat as SD  # noqa: E402


@pytest.fixture
def repo(tmp_path, monkeypatch):
    g = lambda *a: subprocess.run(["git", "-C", str(tmp_path), *a], check=True, capture_output=True)  # noqa: E731
    g("init", "-q"); g("config", "user.email", "t@t"); g("config", "user.name", "t")
    (tmp_path / "config").mkdir()
    cfg = {"n_historie": 10, "d": {"zony": {"IS": ["2010-01-01", "2015-12-31"], "OOS": ["2016-01-01", "2020-12-31"]},
                                   "videno": {}}}
    (tmp_path / "config" / "zony_dat.json").write_text(json.dumps(cfg))
    (tmp_path / "p.md").write_text("laťka"); g("add", "."); g("commit", "-qm", "x")
    monkeypatch.setattr(SD, "K", tmp_path); monkeypatch.setattr(SD, "CFG", tmp_path / "config" / "zony_dat.json")
    monkeypatch.setattr(SD, "REG", tmp_path / "reg.jsonl")
    return tmp_path


def dobre():
    return np.random.default_rng(0).normal(0.002, 0.01, 1500)


def test_oos_bez_prereg_zakazano(repo):
    with pytest.raises(SD.Zakazano):
        SD.otevri("d", "OOS", None, "A")


def test_necommitnuta_prereg_zakazana(repo):
    (repo / "p.md").write_text("změna")
    with pytest.raises(SD.Zakazano):
        SD.otevri("d", "OOS", "p.md", "A")


def test_cisty_test_prosel_a_n_roste(repo):
    SD.otevri("d", "OOS", "p.md", "A")
    z = SD.zapis("A", "d", "OOS", "p.md", dobre())
    assert z["verdikt"] == "PROŠLO" and z["n"] == 11
    assert SD.pocet_pokusu() == 11


def test_zmena_prereg_po_otevreni_je_neplatna(repo):
    SD.otevri("d", "OOS", "p.md", "A")
    (repo / "p.md").write_text("posunutá laťka")
    subprocess.run(["git", "-C", str(repo), "commit", "-qam", "y"], check=True)
    assert SD.zapis("A", "d", "OOS", "p.md", dobre())["verdikt"].startswith("NEPLATNÝ")


def test_videna_zona_jen_informace(repo):
    SD.oznac_videno("d", "OOS", "test")
    SD.otevri("d", "OOS", "p.md", "B")
    assert SD.zapis("B", "d", "OOS", "p.md", dobre())["verdikt"].startswith("KANDIDÁT")


def test_nahoda_neprojde(repo):
    SD.otevri("d", "OOS", "p.md", "C")
    sum_ = np.random.default_rng(1).normal(0, 0.01, 1500)
    assert SD.zapis("C", "d", "OOS", "p.md", sum_)["verdikt"] == "NEPROŠLO"


def test_vic_pokusu_zvedne_latku(repo):
    x = dobre()
    assert SD.dsr(x, 1000)[1] > SD.dsr(x, 10)[1]


def test_latka_neklesne_kdyz_je_vzorek_delsi(repo):
    SD.otevri("d", "OOS", "p.md", "A"); a = SD.zapis("A", "d", "OOS", "p.md", dobre()[:500])
    SD.otevri("d", "OOS", "p.md", "B"); b = SD.zapis("B", "d", "OOS", "p.md", dobre())
    assert b["latka_nahody"] >= a["latka_nahody"]


def test_spodni_mez_rozptylu(repo):
    x = np.random.default_rng(3).normal(0.0005, 0.01, 20000)  # 79 let: bez meze by laťka spadla na ~0,3
    assert SD.dsr(x, 100)[1] > 0.8


def test_opakovany_beh_s_jinym_vysledkem_je_pokus(repo):
    SD.otevri("d", "OOS", "p.md", "A")
    a = SD.zapis("A", "d", "OOS", "p.md", dobre()); b = SD.zapis("A", "d", "OOS", "p.md", dobre())
    c = SD.zapis("A", "d", "OOS", "p.md", dobre()[:-10])
    assert (a["n"], b["n"], c["n"]) == (11, 11, 12)


def test_navrh_zveda_n_a_n_neklesne(repo):
    SD.navrh("A", 7, "varianty na IS"); assert SD.pocet_pokusu() == 17
    SD.otevri("d", "OOS", "p.md", "A"); SD.zapis("A", "d", "OOS", "p.md", dobre())
    c = json.loads(SD.CFG.read_text()); c["n_historie"] = 1; SD.CFG.write_text(json.dumps(c))
    assert SD.pocet_pokusu() == 18
