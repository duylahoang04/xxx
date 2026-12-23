"""Zkouška AI prognostika bez internetu a bez klíčů: falešný model, skutečná knihovna Metaculus."""
import asyncio
import pathlib
import sys

import pytest

ft = pytest.importorskip("forecasting_tools")
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from prognozy import bot as B  # noqa: E402


class Falesny(ft.GeneralLlm):
    def __init__(self, odpovedi):
        super().__init__(model="falesny/model")
        self.odpovedi, self.dotazy = odpovedi, []

    async def invoke(self, prompt, *a, **k):
        self.dotazy.append(prompt if isinstance(prompt, str) else str(prompt))
        return self.odpovedi(self.dotazy[-1])


def text(p):
    if "final forecaster" in p:
        return "ZAVER Percentile 10: 1\nPercentile 90: 9\nProbability: 30%"
    if "nezávislý kritik" in p:
        return "KRITIKA Probability: 20%"
    return "NAVRH Probability: 60%"


def spust(otazka, parser_json):
    hlavni, parser = Falesny(text), Falesny(lambda p: parser_json)
    b = B.postav_bota(False, {"default": hlavni, "researcher": Falesny(lambda p: "zprávy"), "summarizer": parser, "parser": parser})
    return asyncio.run(b.forecast_question(otazka)), hlavni, parser


def test_binarni_projde_kritikem():
    q = ft.BinaryQuestion(question_text="Will X happen?", page_url="https://example.com/1", id_of_post=1)
    r, hlavni, parser = spust(q, '{"prediction_in_decimal": 0.3}')
    assert r.prediction == pytest.approx(0.3)
    assert len(hlavni.dotazy) == 6  # 2 odhady × návrh, kritik, závěr
    assert "NAVRH" in hlavni.dotazy[1] and "KRITIKA" in hlavni.dotazy[2]
    assert all("ZAVER" in d for d in parser.dotazy)  # na čísla se převádí až závěr, ne návrh


def test_ciselna_da_platne_rozdeleni():
    q = ft.NumericQuestion(question_text="How many?", page_url="https://example.com/2", id_of_post=2, upper_bound=10, lower_bound=0,
                           open_upper_bound=False, open_lower_bound=False)
    r, *_ = spust(q, '[{"percentile": 0.1, "value": 1}, {"percentile": 0.5, "value": 5}, {"percentile": 0.9, "value": 9}]')
    h = [x.percentile for x in r.prediction.get_cdf()]
    assert len(h) == 201 and h[0] == 0 and h[-1] == 1 and all(b >= a for a, b in zip(h, h[1:]))


def test_bez_klicu_nic_nedela(monkeypatch):
    import subprocess
    import os
    env = {k: v for k, v in os.environ.items() if k not in B.POTREBA}
    o = subprocess.run([sys.executable, B.__file__, "--odesli"], env=env, capture_output=True, text=True, timeout=60)
    assert o.returncode == 0 and "není zapnutý" in o.stdout
