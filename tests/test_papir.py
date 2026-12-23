"""Hlídá výpočet paperu: nezávislý přepis S14f na umělých datech, náklad 0,975 bodu/stranu a velikost režimu challenge."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

K = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(K / "paper"), str(K / "scripts")]
import s14_papir as P  # noqa: E402


def umela_data(seed, n=40):
    g = np.random.default_rng(seed)
    dny = pd.bdate_range("2027-05-03", periods=n)  # bez svátku do 31. 5.
    x = 20000 * np.exp(np.cumsum(g.normal(0, 0.0007, n * 390))).reshape(n, 390)
    o = np.c_[x[:, :1], x[:, :-1]]; o[1:, 0] = x[:-1, -1]
    h = np.maximum(o, x) + 1; low = np.minimum(o, x) - 1
    return dny, o, h, low, x, g.integers(1, 500, (n, 390)).astype(float)


def prepis(D, i):
    """Vlastní výpočet dne bez použití kódu strategie: vrací (čistý výsledek, počet obchodů)."""
    dny, O, H, L, C, V = D
    pc = C[i - 1][-1]; poz = 0; vstup = 0.0; zisk = 0.0; n = 0
    for t in range(600, 931, 30):
        k = t - 571
        sig = sum(abs(C[j][k] / O[j][0] - 1) for j in range(i - 14, i)) / 14
        vwap = sum((H[i][m] + L[i][m] + C[i][m]) / 3 * V[i][m] for m in range(k + 1)) / sum(V[i][:k + 1])
        c = C[i][k]
        cil = 1 if c > max(max(O[i][0], pc) * (1 + sig), vwap) else -1 if c < min(min(O[i][0], pc) * (1 - sig), vwap) else 0
        if dny[i].weekday() == 4 and t >= 900 and cil != poz:
            cil = 0
        if cil != poz:
            cena = O[i][k + 1]
            if poz:
                zisk += poz * (cena / vstup - 1) - 2 * 0.975 / vstup0; n += 1
            poz = cil; vstup = cena; vstup0 = C[i][k + 1]
    if poz:
        zisk += poz * (C[i][-1] / vstup - 1) - 2 * 0.975 / vstup0; n += 1
    return zisk, n


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_shoda_s_nezavislym_prepisem(seed):
    D = umela_data(seed); obchodu = 0
    for i in range(15, 19):  # 24.–27. 5. 2027, před svátkem 31. 5.
        v, _ = P.prehraj_den(D, i, 0.4)
        z, n = prepis(D, i); obchodu += n
        assert v["obchodu"] == n
        assert v["ciste_bp"] == pytest.approx(z * 1e4, abs=0.011)
    assert obchodu > 0


def test_naklad_a_velikost_challenge():
    assert P.s14.TICKY * P.s14.TICK == pytest.approx(0.975)
    D = umela_data(1)
    for i in range(15, 19):
        v, _ = P.prehraj_den(D, i, 0.4)
        if v["obchodu"] and not v["CH_R1_zasah"]:
            lev = min(4.0, 0.02 / np.std(np.diff(D[4][:, -1])[i - 15:i - 1] / D[4][i - 15:i - 1, -1], ddof=1))
            assert v["ucet_CH_pct"] == pytest.approx(lev * P.CH_K * v["ciste_bp"] / 100, abs=0.001)


def test_prechod_kontraktu():
    """Skok prémie o 1 % se najde a očistí, stejně velký skutečný pohyb trhu (i v indexu) zůstane."""
    t = pd.date_range("2027-03-15 14:00", periods=300, freq="min", tz="UTC"); g = np.random.default_rng(3)
    x = 27000 * np.exp(np.cumsum(g.normal(0, 0.0002, 300))); x[60:] *= 1.012  # skutečný skok trhu v minutě 60
    kon = np.where(np.arange(300) < 150, 1.001, 1.0113)                       # přechod v minutě 150
    f = lambda c: pd.DataFrame({k: c for k in "ohlc"} | {"v": 1.0}, index=t)
    m, ndx = f(x * kon), f(x); r = P.najdi_rolovani(m, ndx)
    assert list(r.index) == [t[150]] and abs(r.iloc[0] - 1.0113 / 1.001) < 1e-6
    o = P.bez_rolovani(m, r)
    assert np.allclose(o.c, x * 1.0113) and m.c.iloc[0] == x[0] * 1.001  # vstup se nemění


def test_stred_prepocte_i_starsi_dny():
    d = pd.DataFrame(dict(ucet_CH_pct=[1.4273, 1.0], CH_k=[np.nan, P.CH_K])); x = P.ucet_ch(d)
    assert list(x.round(4)) == [round(P.CH_K, 4), 1.0] and P.CH_R1 == 0.015
    assert P.ucet_ch(d[["ucet_CH_pct"]]).iloc[0] == pytest.approx(P.CH_K)


def test_denik_zapise_den_i_kdyz_je_datum_v_poznamce(tmp_path, monkeypatch):
    import s14_papir as P
    f = tmp_path / "denik.md"; f.write_text("Poznámka: záloha-2026-12-23\n| Den |\n"); monkeypatch.setattr(P, "DENIK_MD", f)
    v = dict(den="2026-12-23", obchody=[], ciste_bp=0., ucet_pct=0., nejhorsi_ucet_pct=0., ucet_A_pct=0., ucet_R12_pct=0., R1_zasah=False, R2_polovina=False)
    P.zapis_md(v); P.zapis_md(v); assert f.read_text().count("| 2026-12-23 |") == 1
