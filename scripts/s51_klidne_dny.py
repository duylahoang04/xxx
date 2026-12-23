"""S51: model na klidné dny na NQ vedle S14f, jen data do 2018. Pravidla docs/vyvoj-s51-plan.md. Spuštění: python3 scripts/s51_klidne_dny.py"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import norm, rankdata
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_s43 as T # noqa: E402


# lr, auc, cisla: stejné jako scripts/test_velky_den.py (VD1), ten je zatím v jiné větvi; po sloučení importovat odtud
def lr(X, y):
    m, s = X.mean(0), X.std(0); Z = lambda A: np.c_[np.ones(len(A)), (A - m) / s]; A = Z(X)
    b = minimize(lambda b: np.logaddexp(0, A @ b).sum() - y @ (A @ b), np.zeros(A.shape[1]), jac=lambda b: A.T @ (expit(A @ b) - y), method="BFGS").x
    return lambda Q: expit(Z(Q) @ b)


def auc(p, y): r = rankdata(p); n = y.sum(); return float((r[y == 1].sum() - n * (n + 1) / 2) / (n * (len(y) - n)))


def cisla(t): return np.c_[np.log(t.vix), t.noc.abs(), np.log(t.m5), np.log(t.m22), (t.udalost != "").astype(float)]


def obchod(o, h, l, c, mm, j, s, cil, stop):
    """Vstup na otevření j, stop má přednost, mezera se plní otevřením. Vrací body a index konce."""
    for q in range(j, len(o)):
        if mm[q] >= 385: return s * (o[q] - o[j]), q
        if (l[q] if s > 0 else -h[q]) <= s * stop: return min(s * (o[q] - o[j]), s * (stop - o[j])), q
        if (h[q] if s > 0 else -l[q]) >= s * cil: return s * (cil - o[j]), q
    return s * (c[-1] - o[j]), len(o) - 1


def den(pravidlo, o, h, l, c, mm, A):
    """Seznam (body, vstupní cena) za den."""
    n = len(o); at = lambda m: int(np.searchsorted(mm, m)); r = []
    if pravidlo == "R1":
        j = at(60); x = c[j - 1] - o[0]
        if j < n and abs(x) >= .25 * A:
            s = -int(np.sign(x))
            if s * (o[0] - o[j]) > 0: r.append((obchod(o, h, l, c, mm, j, s, o[0], o[j] - s * .25 * A)[0], o[j]))
    elif pravidlo == "R2":
        av = np.cumsum(c) / np.arange(1, n + 1); volno = 0
        for m in range(30, 331, 30):
            j = at(m)
            if j >= n or j <= volno: continue
            x = c[j - 1] - av[j - 1]; s = -int(np.sign(x))
            if abs(x) >= .25 * A and s * (av[j - 1] - o[j]) > 0:
                b, volno = obchod(o, h, l, c, mm, j, s, av[j - 1], o[j] - s * .25 * A); r.append((b, o[j]))
    else:
        k = at(60); H, L = h[:k].max(), l[:k].min()
        v = np.flatnonzero(((c > H) | (c < L)) & (mm >= 60) & (mm < 330))
        if len(v) and v[0] + 1 < n:
            j = v[0] + 1; s = -1 if c[j - 1] > H else 1; st = (H + L) / 2
            if s * (st - o[j]) > 0: r.append((obchod(o, h, l, c, mm, j, s, st, o[j] - s * (H - L) / 2)[0], o[j]))
    return r


def sh(x): return round(float(x.mean() / x.std(ddof=1) * 252 ** .5), 2) if x.std() > 0 else 0.


def kontrola():
    o = np.full(390, 100.); h = o + .1; l = o - .1; mm = np.arange(390); h[50] = 103; l[50] = 97
    assert obchod(o, h, l, o, mm, 10, 1, 102, 98) == (-2., 50) and obchod(o, h, l, o, mm, 10, -1, 97.5, 104) == (2.5, 50) and obchod(o, h, l, o, mm, 60, 1, 102, 98) == (0., 385)


def main():
    kontrola(); od, do = SD.otevri("nq_1m", "IS", strategie="S51"); assert str(do) <= "2018-12-31"
    V = T.dny(od, do)
    t = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True, keep_default_na=False)[:"2018-12-31"]
    p = pd.concat([pd.Series(lr(cisla(u := t[:f"{r-1}-12-31"]), u.velky.values)(cisla(t.loc[str(r)])), t.loc[str(r)].index) for r in range(2012, 2019)])
    klid = (p < p.rolling(250, min_periods=200).median().shift(1))["2013":]; velky = t.velky.reindex(klid.index)
    a = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True)["abp"]  # náklad v bp stejně jako S51; sloupec a má pevné body a před 2020 S14f přehnaně trestá
    dny = klid.index.intersection(pd.DatetimeIndex([v[0] for v in V])).intersection(a.index); klid, velky, a = klid[dny], velky[dny], a[dny]
    out = dict(dni=len(dny), auc=round(auc(p[dny].values, velky.values), 3), podil_klid=round(float(klid.mean()), 2), velkych_v_klidu=round(float(velky[klid].mean()), 3), velkych_jinde=round(float(velky[~klid].mean()), 3), S14f=sh(a), S14f_klid_bp=round(float(a[klid].mean() * 1e4), 1), S14f_jinde_bp=round(float(a[~klid].mean() * 1e4), 1))
    rng = np.random.default_rng(0); sum_ = rng.standard_normal((40, len(dny)))
    for R in ("R1", "R2", "R3"):
        z = {}
        for D, o, h, l, c, mm, A, *_ in V:
            if pd.Timestamp(D) in klid.index:
                r = den(R, o, h, l, c, mm, A); z[pd.Timestamp(D)] = (sum(b for b, _ in r) / A, sum(T.BP * e for _, e in r) / A, len(r))
        z = pd.DataFrame(z, index=["hrube", "nakl", "n"]).T.reindex(dny); cist = z.hrube - z.nakl
        def popis(m):
            x = cist * m; sp = a / a.std() + .5 * x / x.std()
            return dict(obchodu_rok=round(float((z.n * m).sum() / len(dny) * 252)), hrube=sh(z.hrube * m), ciste=sh(x), pul=[sh(x[:"2015"]), sh(x["2016":])], kor=round(float(x.corr(a)), 2), spolu=sh(sp))
        out[R] = dict(klidne=popis(klid), vsechny=popis(klid | True), strop_dokonaly=popis(velky == 0))
        for au in (.7, .8, .9):   # umělý odhad: velký den posunutý o √2·Φ⁻¹(AUC), obchoduje se klidnější polovina
            S = sum_ + 2 ** .5 * norm.ppf(au) * velky.values; q = [popis(pd.Series(s < np.median(s), dny)) for s in S]
            out[R][f"umely_{au}"] = {k: round(float(np.mean([w[k] for w in q])), 2) for k in ("ciste", "spolu")}
        w = out[R]["klidne"]; out[R]["postupuje"] = bool(min(w["pul"]) > .5 and w["ciste"] > out[R]["vsechny"]["ciste"] and w["spolu"] >= out["S14f"] + .1 and w["kor"] <= .2)
    if not any(z["typ"] == "navrh" and z["strategie"] == "S51" for z in SD._zaznamy()): SD.navrh("S51", 6, "3 pravidla návratu na NQ × klidné/všechny dny, IS do 2018")
    (K / "vysledky/s51.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n"); print(json.dumps(out, ensure_ascii=False).replace('"R', '\n"R'))


if __name__ == "__main__": main()
