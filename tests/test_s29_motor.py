"""Umělá data pro motor S29/S30: kontrola plnění, nákladů, pohledu do budoucnosti a koše."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import motor_s30 as M  # noqa: E402


def data(dni=60, seed=1, trend=0.0):
    r = np.random.default_rng(seed); fr = []; p = 100.0
    for d in pd.bdate_range("2015-01-05", periods=dni):
        t = pd.date_range(d + pd.Timedelta(minutes=570), periods=390, freq="min", tz="America/New_York").tz_convert("UTC")
        x = p * np.exp(np.cumsum(r.normal(trend, 4e-4, 390))); o = np.r_[p, x[:-1]]; p = x[-1]
        fr.append(pd.DataFrame(dict(o=o, h=np.maximum(o, x) * 1.0001, l=np.minimum(o, x) * 0.9999, c=x, v=1.0, c_raw=x, kontrakt=1), index=t))
    return pd.concat(fr)


def test_budoucnost_nemeni_minulost():
    a = data(); b = a.copy(); hr = a.index[390 * 50 + 200]
    b.loc[b.index > hr, ["o", "h", "l", "c", "c_raw"]] *= 1.05
    ra, pa = M.rada(M.matice(a, **M.NY), [(0, 14, 1.0)]); rb, pb = M.rada(M.matice(b, **M.NY), [(0, 14, 1.0)])
    d = pd.Timestamp(hr.tz_convert("America/New_York").date()); i = list(ra.index).index(d)
    assert np.allclose(ra.iloc[:i], rb.iloc[:i]); assert (pa[i, :201] == pb[i, :201]).all()


def test_plneni_a_naklad_rucne():
    a = data(40); D = M.matice(a, **M.NY); r, P = M.rada(D, [(0, 14, 1.0)], npts=0.02, nbp=1e-4)
    i = int(np.argmax(r.obrat.values > 0)); d = r.index[i]; j = list(D["dny"]).index(d); p = P[i]; hr = ob = oc = 0.0; q = 0
    for t in range(390):
        if p[t] != q:
            ob += abs(p[t] - q); oc += abs(p[t] - q) / D["CR"][j, t]; q = p[t]
        hr += q * ((D["O"][j, t + 1] if t < 389 else D["C"][j, t]) - D["O"][j, t]) / D["O"][j, 0]
    ob += abs(q); oc += abs(q) / D["CR"][j, 389]
    assert r.hrube.iloc[i] == pytest.approx(hr) and r.obrat.iloc[i] == pytest.approx(ob)
    assert r.ciste.iloc[i] == pytest.approx(hr - 0.02 * oc - 1e-4 * ob); assert (r.worst <= r.ciste + 1e-12).all()
    assert (P[:, :30] == 0).all()  # první rozhodnutí po 30 minutách


def test_trend_vydela_a_nahoda_ne():
    t, _ = M.rada(M.matice(data(300, 3, 2e-5), **M.NY), [(0, 14, 1.0)]); n, _ = M.rada(M.matice(data(300, 4), **M.NY), [(0, 14, 1.0)])
    assert M.sh(t.hrube) > 1.5 and abs(M.sh(n.hrube)) < 1.6


def test_minuta_bez_obchodu_nemeni_pozici():
    a = data(40); lo = a.index.tz_convert("America/New_York"); b = a[~((lo.hour == 11) & (lo.minute == 29))]
    _, p = M.rada(M.matice(b, **M.NY), [(0, 14, 1.0)]); assert (p[:, 120] == p[:, 119]).all()


def test_dira_v_datech_ma_novy_rozjezd():
    a = data(60); d = a.index.tz_convert("America/New_York").tz_localize(None).normalize(); u = d.unique()
    b = a[(d < u[25])]; c = a[d >= u[25]].copy(); c.index = (c.index.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta(days=364)).tz_localize("America/New_York").tz_convert("UTC"); r, _ = M.rada(M.matice(pd.concat([b, c]), **M.NY), [(0, 14, 1.0)])
    po = r[r.index > "2015-12-01"]; assert len(po) == 35 - 14 and po.lev.min() > 0.3 * po.lev.median()


def test_spolecna_cesta_sedi_s_jednou_nohou_a_souctem():
    a = data(40, 5); D = M.matice(a, **M.NY); r, P = M.rada(D, [(0, 14, 1.0)], nbp=1e-4); g = D["dny"].get_indexer(r.index); n = len(r); X = [P] + [D[k][g] for k in ("O", "H", "L", "C")]
    nul, jed, nak, pos = np.zeros(n), np.ones(n), np.full(n, 1e-4), np.full(n, 390)
    R = M.spolecna_cesta(*X, nul, nak, *X, jed, nak, pos); assert np.allclose(R[:, 0], r.ciste) and np.allclose(R[:, 1], np.minimum(r.worst, r.ciste), atol=2e-4)
    R = M.spolecna_cesta(*X, jed, nak, *X, jed, nak, pos); assert np.allclose(R[:, 0], 2 * r.ciste)  # nohy za sebou, nepřekrývají se
    R = M.spolecna_cesta(*X, jed, nak, *X, jed, nak, np.full(n, 100)); assert np.allclose(R[:, 0], 2 * r.ciste)
