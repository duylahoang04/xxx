"""Společný účet stínů: podíly, čekání na Twin a začátek sledování."""
import json, sys
from pathlib import Path
import pytest
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
W = pytest.importorskip("tym_papir")
P = json.loads(W.OCEK.read_text())["podily"]


def test_soucet_podilu():
    x = W.slozit("2026-12-28", 1., -.5, .2); assert x["pct"] == pytest.approx(P["S14f"] - .5 * P["S43"] + .2 * P["Twin průlom"]) and sum(x["cast"].values()) == pytest.approx(x["pct"], abs=2e-4)


def test_zacatek_a_cekani_na_twin():
    s = {"2026-12-23": 5., "2026-12-28": 1., "2026-12-29": 2., "2026-12-30": 3.}
    assert list(W.ucet(s, {}, {}, {"2026-12-28", "2026-12-30"})) == ["2026-12-28"] and W.ucet(s, {}, {}, set()) == {}


def test_zprava():
    assert "zatím žádný" in W.zprava({}) and "KONCE SPLNĚNA" in W.zprava({"a": dict(pct=-20.)}) and "KONCE" not in W.zprava({"a": dict(pct=1.)})


def test_report_sklada_jen_prulom_kopie(tmp_path, monkeypatch):
    R = pytest.importorskip("report_papir"); import pandas as pd
    o = tmp_path / "o.csv"; monkeypatch.setattr(R.TW, "OBCHODY", o); z = lambda den, v, mo, pct: dict(den=den, verze=v, mo=mo, pct=pct)
    pd.DataFrame([z("2026-12-24", "kopie", 0, 1.), z("2026-12-28", "kopie", 1, 9.), z("2026-12-28", "maly_stop", 0, 9.), z("2026-12-28", "kopie", 0, 2.)]).to_csv(o, index=False)
    t = R.tym(pd.DataFrame(dict(den=["2026-12-28"], ucet_CH_pct=[0.])), pd.DataFrame(dict(den=[], ucet_pct=[])), {"2026-12-24", "2026-12-28"})
    assert t["2026-12-28"]["pct"] == pytest.approx(3 * P["Twin průlom"])
