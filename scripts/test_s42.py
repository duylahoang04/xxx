"""NESPUŠTĚNO, zamítnuto soudem 23. 12. 2026. Známé vady před případným zámkem jsou v runs/S42-soud/verdikt.md.
S42: ranní směr podle VWAP (pravidlo z účtu vantxr). Prereg docs/strategie-s42-prereg.md. Bez zámku nejde spustit (strážce dat).
Kontrola kódu na už viděném NQ proti prvnímu pohledu: python3 scripts/test_s42.py kontrola"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD  # noqa: E402
P = "docs/strategie-s42-prereg.md"; DATA = Path("/mnt/project-files/data"); NY = "America/New_York"
TRHY = {"nq_1m": ("nq_1m_2010-2026_adj.parquet", 1.95), "es_1m": ("s14b/es_1m_bez_holdoutu.parquet", 1.10),
        "ym_1m": ("s24/ym_1m.parquet", 4.10), "rty_1m": ("s24/rty_1m.parquet", 1.20)}


@njit
def den(o, h, l, c, m, A, d, j, prisne):
    """Jeden obchod: směr d, vstup open[j]. Vrací (výsledek v bodech, nejhorší průběžný stav v bodech)."""
    e = o[j]; sl = e - d * .25 * A; T = min(np.searchsorted(m, 385), len(m) - 1); w = 0.0; be = False
    for q in range(j, T + 1):
        if q == T:
            return d * (o[q] - e), min(w, d * (o[q] - e))
        a = l[q] if d > 0 else h[q]; b = h[q] if d > 0 else l[q]
        if d * (a - sl) <= 0:
            x = d * ((sl if d * (o[q] - sl) > 0 else o[q]) - e); return x, min(w, x)
        w = min(w, d * (a - e))
        if d * (b - e) >= A:
            return A, w
        if not be and d * (b - e) >= .25 * A:
            be = True; sl = e
            if prisne and d * (a - e) <= 0:
                return 0.0, w
    return np.nan, np.nan


def nacti(trh, od, do):
    f = DATA / TRHY[trh][0]; t0 = pd.Timestamp(od, tz=NY) - pd.Timedelta(days=40); t1 = pd.Timestamp(do, tz=NY) + pd.Timedelta(days=1)
    x = pd.read_parquet(f, filters=[("ts_event", ">=", t0.tz_convert("UTC")), ("ts_event", "<", t1.tz_convert("UTC"))])
    if "ts_event" in x: x = x.set_index("ts_event")
    x = x.sort_index().tz_convert(NY)
    if "c_raw" in x:
        k = x.c_raw / x.c
        for s in "ohlc": x[s] = x[s] * k
        x["kon"] = pd.factorize(x.kontrakt)[0]
    else:
        x = x.rename(columns=dict(open="o", high="h", low="l", close="c", volume="v")); x["kon"] = x.instrument_id
    return x


def dny(x, od, jen_stejny_kontrakt=True, zpozdeni=0):
    """Tabulka po dnech: A, směr pravidla a výsledky long/short v bodech (přísně i základně)."""
    loc = x.index.tz_localize(None); S = np.asarray((loc + pd.Timedelta(hours=6)).normalize()); m = np.asarray(loc.hour * 60 + loc.minute)
    g = x.groupby(S); vw = ((x.c * x.v).groupby(S).cumsum() / x.v.groupby(S).cumsum()).values
    sk = (g.kon.transform("first") == x.kon).values; rth = (m >= 570) & (m < 960); r = x[rth].groupby(S[rth])
    A = (r.h.max() - r.l.min()).rolling(14).mean().shift(1); v = []
    ix = pd.Series(np.flatnonzero(rth)).groupby(S[rth])
    o, h, l, c = (x[s].values.astype(float) for s in "ohlc")
    for D, i in ix:
        i = i.values; mm = m[i] - 570; a = A.get(D, np.nan); j = int(np.searchsorted(mm, 5)) + zpozdeni
        if len(i) < 200 or mm[0] != 0 or not np.isfinite(a) or (jen_stejny_kontrakt and not sk[i].all()) or str(D)[:10] < str(od): continue
        jj = j - 1 - zpozdeni; s = 1 if c[i[jj]] > vw[i[jj]] else -1; T = min(np.searchsorted(mm, 385), len(mm) - 1)
        z = dict(den=D, A=a, smer=s, trh=(o[i[T]] - o[i[j]]) / a, cena=c[i[jj]])
        for n, pr in (("p", True), ("z", False)):
            for dd, nn in ((1, "L"), (-1, "S")):
                z[nn + n], z["w" + nn + n] = (q / a for q in den(o[i], h[i], l[i], c[i], mm, a, dd, j, pr))
        v.append(z)
    t = pd.DataFrame(v).set_index("den")
    for n in "pz":
        t["r" + n] = np.where(t.smer > 0, t["L" + n], t["S" + n]); t["w" + n] = np.where(t.smer > 0, t["wL" + n], t["wS" + n])
        t["info" + n] = t["r" + n] - (t["L" + n] + t["S" + n]) / 2
    return t


def sh(x): x = np.asarray(x, float); return round(float(x.mean() / x.std(ddof=1) * 252 ** .5), 3)


def hac(y, X=None, L=5):
    """Regrese s Newey-West chybami; vrací koeficienty a t. X=None = jen průměr."""
    y = np.asarray(y, float); X = np.ones((len(y), 1)) if X is None else np.column_stack([np.ones(len(y)), X])
    XX = np.linalg.inv(X.T @ X); b = XX @ X.T @ y; u = (y - X @ b)[:, None] * X; M = u.T @ u
    for k in range(1, L + 1):
        G = u[k:].T @ u[:-k]; M += (1 - k / (L + 1)) * (G + G.T)
    return b, b / np.sqrt(np.diag(XX @ M @ XX))


def sance(r, w, paths=20000):
    import challenge_do_roka as C
    s = r.std(ddof=1); return round(C.mc(r / s, np.minimum(w, r) / s, np.ones(len(r), np.int64), .0125, .0075, paths, 1, True, False, .02)[1] * 100, 1)


def main():
    out = {}; T = {}
    # 1) cizí trhy (slepé)
    for t, zony in (("es_1m", ("IS", "OOS")), ("ym_1m", ("IS", "OOS")), ("rty_1m", ("IS", "OOS"))):
        z = [SD.otevri(t, q, P, "S42") for q in zony]; T[t] = dny(nacti(t, z[0][0], z[-1][1]), z[0][0])
        T[t]["cist"] = T[t].rp - TRHY[t][1] / T[t].A
        SD.zapis("S42", t, "OOS", P, T[t].cist["2019":])
    I = pd.DataFrame({t: x.infop for t, x in T.items()}); pr = I.mean(axis=1)
    out["k1"] = dict(prumer_R=round(float(pr.mean() * 4), 4), t=round(float(hac(pr)[1][0]), 2), do2018_R=round(float(pr[:"2018"].mean() * 4), 4), od2019_R=round(float(pr["2019":].mean() * 4), 4),
                     trhy={t: dict(R=round(float(x.infop.mean() * 4), 4), t=round(float(hac(x.infop)[1][0]), 2), hruby_sharpe=sh(x.rp), cisty_od2019=sh(x.cist["2019":])) for t, x in T.items()})
    # 2–5, 7) NQ
    z = [SD.otevri("nq_1m", q, P, "S42") for q in ("IS", "OOS", "HOLDOUT")]; n = dny(nacti("nq_1m", z[0][0], z[-1][1]), z[0][0])
    nak = 1.95 / n.A; n["cist"] = n.rp - nak; y = n["2019":]
    out["k2"] = dict(sharpe=sh(y.cist), zakladni_verze=sh(y.rz - nak["2019":]), do2022=sh(y.cist[:"2022"]), od2023=sh(y.cist["2023":]), t=round(float(hac(y.cist)[1][0]), 2))
    b, t = hac(y.cist, y.trh.values); out["k3"] = dict(alfa_R=round(float(b[0] * 4), 4), t=round(float(t[0]), 2), beta=round(float(b[1]), 3))
    out["k4"] = sh(y.rp - 2 * nak["2019":]); pom = float((1.95 / n.A)["2025-12":].median()); out["k5"] = dict(pomer_nakladu=round(pom, 5), sharpe=sh(n.rp[:"2018"] - pom), pevnych_195=sh(n.cist[:"2018"]))
    out["info"] = dict(long=sh(y.cist.where(y.smer > 0, 0)), short=sh(y.cist.where(y.smer < 0, 0)), klidne_dny_R=round(float(y.cist[y.trh.abs() < .5].mean() * 4), 3), podil_klidnych=round(float((y.trh.abs() < .5).mean()), 2),
                       smer_info_NQ_t=round(float(hac(y.infop)[1][0]), 2), vyher=round(float((y.rp > 0).mean()), 3), roky={int(k): sh(v) for k, v in n.cist.groupby(n.index.year)})
    # 6) společný účet se S14f při stejném nákladu 0,975 b/stranu
    import test_s14f as F
    S = F.S; S.OOS_END = pd.Timestamp("2026-11-30"); d, _ = S.beh(S.matice(S.nacti()), naklad_x=.975 / (S.TICKY * S.TICK)); a = (d.lev * d.ciste); aw = d.lev * d.worst
    J = pd.DataFrame(dict(a=a, aw=np.minimum(aw, a), b=n.cist, bw=n.wp - nak)); J[["b", "bw"]] = J[["b", "bw"]].fillna(0); J = J.dropna()
    v = J[:"2018"].std(); J["a"] /= v.a; J["aw"] /= v.a; J["b"] /= v.b; J["bw"] /= v.b; q = J["2019":]
    s = (q.a + q.b) / 2; sw = (q.aw + q.bw) / 2; rng = np.random.default_rng(42); D = []
    for _ in range(5000):
        i = (rng.integers(0, len(q), len(q) // 20 + 1)[:, None] + np.arange(20)).ravel()[:len(q)] % len(q); D.append(sh(s.values[i]) - sh(q.a.values[i]))
    out["k6"] = dict(s14f=sh(q.a), s42=sh(q.b), spolu=sh(s), rozdil=round(sh(s) - sh(q.a), 3), p=round(float((np.array(D) <= 0).mean()), 3), korelace=round(float(q.a.corr(q.b)), 3),
                     sance_s14f=sance(q.a.values, q.aw.values), sance_spolu=sance(s.values, sw.values))
    out["k7"] = SD.zapis("S42", "nq_1m", "OOS", P, y.cist[:"2025-11-30"])
    k = out["k1"]; ok = [k["t"] >= 2 and k["do2018_R"] > 0 and k["od2019_R"] > 0 and sum(x["R"] > 0 for x in k["trhy"].values()) >= 2,
                         out["k2"]["sharpe"] >= .5 and out["k2"]["do2022"] > 0 and out["k2"]["od2023"] > 0, out["k3"]["t"] >= 2, out["k4"] >= .3, out["k5"]["sharpe"] > 0,
                         out["k6"]["rozdil"] > 0 and out["k6"]["p"] < .10 and out["k6"]["sance_spolu"] - out["k6"]["sance_s14f"] >= 3, out["k7"]["dsr"] >= .95]
    out["kriteria"] = [bool(x) for x in ok]; out["proslo"] = f"{sum(ok)}/7"
    n.to_csv(K / "vysledky/s42_dny_nq.csv"); (K / "vysledky/s42.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str)); print(json.dumps(out, ensure_ascii=False, indent=1, default=str))


def kontrola():
    """Základní verze musí dát totéž co první pohled (rok 2019, NQ, už viděno)."""
    import overeni_n17_vantor_nq as V
    od, do = "2019-01-01", "2019-12-31"; D = V.dny(V.nacti(pd.Timestamp("2018-11-22"), "2020-01-01")); a = pd.Series({k: V.den(v)[1] / v["adr"] for k, v in D.items() if str(k)[:10] >= od})
    b = dny(nacti("nq_1m", od, do), od, jen_stejny_kontrakt=False).rz; j = pd.concat([a, b], axis=1).dropna(); print("dní", len(a), len(b), "| největší rozdíl", float((j[0] - j.rz).abs().max()))


if __name__ == "__main__":
    kontrola() if sys.argv[1:] == ["kontrola"] else main()
