"""S43: upravený model vantxr (Duy 23. 12. 2026 3:14 „zkus to“). NQ 1m, jeden obchod denně v 9:35 NY ve směru ceny vůči VWAP od 18:00.
  python3 scripts/test_s43.py vyvoj   -> 24 variant jen na 2010–2018, pravidlo výběru dané předem: pro každý ze 3 knoflíků úroveň s nejvyšším
                                         průměrným čistým Sharpe přes všechny ostatní kombinace (ne jedna nejlepší buňka).
  python3 scripts/test_s43.py test    -> vybraná varianta jednou na 2019–11/2026, jen se zamčenou předregistrací (strážce dat)."""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD, test_s42 as Z  # noqa: E402
P = "docs/strategie-s43-prereg.md"; BP = .7e-4; BODY = 1.95  # náklad na obchod tam a zpět: dnešní poměr k ceně (S30) a pevné body
FILTR, STOP, POSUN = (0., .1, .2, .3), (.25, .5, .75), (True, False)
sh = Z.sh


@njit
def den(o, h, l, c, m, A, d, j, st, posun):
    """Obchod se stopem st*A, cílem 1*A a volitelným posunem stopu na vstup po zisku st*A. Přísně: posun a návrat v jedné minutě = konec na nule."""
    e = o[j]; sl = e - d * st * A; T = min(np.searchsorted(m, 385), len(m) - 1); w = 0.0; be = False
    for q in range(j, T + 1):
        if q == T: return d * (o[q] - e), min(w, d * (o[q] - e)), 0
        a = l[q] if d > 0 else h[q]; b = h[q] if d > 0 else l[q]
        if d * (a - sl) <= 0:
            x = d * ((sl if d * (o[q] - sl) > 0 else o[q]) - e); return x, min(w, x), 1
        w = min(w, d * (a - e))
        if d * (b - e) >= A: return A, w, 2
        if posun and not be and d * (b - e) >= st * A:
            be = True; sl = e
            if d * (a - e) <= 0: return 0.0, w, 1
    return np.nan, np.nan, 0


def dny(od, do, zpozdeni=0):
    return priprav(Z.nacti("nq_1m", od, do), od, zpozdeni)


def priprav(x, od, zpozdeni=0):
    """Připraví dny z minut (index v čase NY, sloupce o h l c v kon): 9:30–16:00, A, vzdálenost od VWAP v 9:34. Stejná pravidla vyřazení jako S42."""
    loc = x.index.tz_localize(None); S = np.asarray((loc + pd.Timedelta(hours=6)).normalize()); m = np.asarray(loc.hour * 60 + loc.minute)
    vw = ((x.c * x.v).groupby(S).cumsum() / x.v.groupby(S).cumsum()).values; sk = (x.groupby(S).kon.transform("first") == x.kon).values
    r = (m >= 570) & (m < 960); g = x[r].groupby(S[r]); A = (g.h.max() - g.l.min()).rolling(14).mean().shift(1); o, h, l, c = (x[s].values.astype(float) for s in "ohlc"); V = []
    for D, i in pd.Series(np.flatnonzero(r)).groupby(S[r]):
        i = i.values; mm = m[i] - 570; a = A.get(D, np.nan)
        if len(i) < 200 or mm[0] != 0 or not np.isfinite(a) or not sk[i].all() or str(D)[:10] < str(od): continue
        j = int(np.searchsorted(mm, 5)); V.append((D, o[i], h[i], l[i], c[i], mm, a, (c[i[j - 1]] - vw[i[j - 1]]) / a, j + zpozdeni, o[i[j]]))
    return V


def beh(V, f, st, posun):
    """Tabulka po dnech v jednotkách A; den bez obchodu = 0."""
    out = []
    for D, o, h, l, c, mm, a, z, j, cena in V:
        s = 1 if z > 0 else -1
        x, w, k = den(o, h, l, c, mm, a, s, j, st, posun) if abs(z) >= f else (0., 0., -1)
        out.append((D, s * (k >= 0), x / a, w / a, k, BP * cena / a * (k >= 0), BODY / a * (k >= 0)))
    return pd.DataFrame(out, columns=["den", "smer", "hrube", "nejhorsi", "konec", "nbp", "nbody"]).set_index("den")


def vyvoj():
    od, do = SD.otevri("nq_1m", "IS", None, "S43"); V = dny(od, do); R = []
    for f, st, p in itertools.product(FILTR, STOP, POSUN):
        t = beh(V, f, st, p); n = t.hrube - t.nbp
        R.append(dict(filtr=f, stop=st, posun=p, obchodu=int((t.smer != 0).sum()), hrube=sh(t.hrube), ciste=sh(n), pevne_body=sh(t.hrube - t.nbody), do2014=sh(n[:"2014"]), od2015=sh(n["2015":])))
    SD.navrh("S43", len(R), "úpravy modelu vantxr na NQ 2010–2018 (filtr síly, stop, posun stopu)")
    R = pd.DataFrame(R); print(R.to_string(index=False)); v = {}
    for k in ("filtr", "stop", "posun"):
        g = R.groupby(k).ciste.mean(); print(g.round(3).to_dict()); v[k] = g.idxmax()
    print("VYBRÁNO", v); R.to_csv(K / "vysledky/s43_vyvoj.csv", index=False)


def s14f():
    """S14f po dnech: výnos v % ceny × páka; náklad pevně 0,975 b/stranu a v bp jako S43."""
    import test_s14f as F
    S = F.S; S.OOS_END = pd.Timestamp("2026-11-30"); d, t = S.beh(S.matice(S.nacti()), naklad_x=.975 / (S.TICKY * S.TICK))
    return pd.DataFrame(dict(a=d.lev * d.ciste, abp=d.lev * (d.hrube - d.n * BP), aw=np.minimum(d.lev * d.worst, d.lev * d.ciste), n=d.n)), t


def dd(x): e = np.cumsum(x); return float((e - np.maximum.accumulate(np.maximum(e, 0))).min())


def test():
    SD.zamek(P); z = [SD.otevri("nq_1m", q, P, "S43") for q in ("OOS", "HOLDOUT")]; V = dny("2010-06-01", z[1][1]); W = dny(z[0][0], z[1][1], 1)
    t = beh(V, .3, .25, True); u = beh(V, 0., .25, True); o = {}; t["cist"] = t.hrube - t.nbody; t["cbp"] = t.hrube - t.nbp; u["cist"] = u.hrube - u.nbody; y, yu = t["2019":], u["2019":]
    ob = y[y.smer != 0]; r = ob.cist * 4; w = beh(W, .3, .25, True)
    o["sharpe"] = {"2010-2018 pevně": sh(t.cist[:"2018"]), "2010-2018 bp": sh(t.cbp[:"2018"]), "2019-11/2026": sh(y.cist), "2019-2022": sh(y.cist[:"2022"]), "2023-11/2026": sh(y.cist["2023":]), "2019+ hrubě": sh(y.hrube), "2019+ bp": sh(y.cbp),
                   "2× náklady": sh(y.hrube - 2 * y.nbody), "o minutu později": sh(w.hrube - w.nbody), "bez 5 nejlepších": sh(y.cist.drop(y.cist.nlargest(5).index)), "neupravené": sh(yu.cist), "t": round(float(Z.hac(y.cist)[1][0]), 2)}
    o["obchody"] = dict(pocet=len(ob), rocne=round(len(ob) / 7.92, 1), vyher=round(float((r > 0).mean()), 3), prumer_R=round(float(r.mean()), 3), hrube_R=round(float(ob.hrube.mean() * 4), 3), rok_R=round(float(r.sum() / 7.92), 1), propad_R=round(dd(r.values), 1), stop=round(float((ob.konec == 1).mean()), 2), cil=round(float((ob.konec == 2).mean()), 2), long=round(float((ob.smer > 0).mean()), 2))
    o["roky_R"] = {int(k): [round(float(v.cist.sum() * 4), 1), int((v.smer != 0).sum())] for k, v in t.groupby(t.index.year)}
    s, tr = s14f(); J = s.join(t[["cist", "cbp", "smer", "nejhorsi", "nbody"]], how="left").fillna(0); J["b"], J["bw"] = J.cist, np.minimum(J.nejhorsi - J.nbody, J.cist)
    J["trh"] = tr.assign(k=tr.smer).groupby("den").k.first().reindex(J.index).fillna(0); v = J[:"2018"].std()
    for k, m in (("a", "a"), ("aw", "a"), ("b", "b"), ("bw", "b")): J[k + "n"] = J[k] / v[m]
    q = J["2019":]; e = q[q.smer != 0]; sp = (q.an + q.bn) / 2; rng = np.random.default_rng(43); D = []
    for _ in range(5000):
        i = (rng.integers(0, len(q), len(q) // 20 + 1)[:, None] + np.arange(20)).ravel()[:len(q)] % len(q); D.append(sh(sp.values[i]) - sh(q.a.values[i]))
    o["s14f"] = dict(sharpe_2010_2018=sh(J.a[:"2018"]), sharpe_2010_2018_bp=sh(J.abp[:"2018"]), sharpe_2019=sh(q.a), korelace_vse=round(float(q.a.corr(q.b)), 2), korelace_ve_dnech_obchodu=round(float(e.a.corr(e.b)), 2), dnu_S43=len(e), dnu_S14f=int((q.n > 0).sum()),
                     z_toho_obchoduje_i_S14f=round(float((e.n > 0).mean()), 2), stejny_smer=round(float((e.trh == e.smer)[e.n > 0].mean()), 2), S14f_prum_vynos_pct_v_techto_dnech=round(float(e.a.mean() * 100), 3), S14f_jinde=round(float(q.a[q.smer == 0].mean() * 100), 3))
    c = lambda a, b: Z.sance(a.values, b.values)
    o["spolu"] = dict(sharpe=sh(sp), rozdil=round(sh(sp) - sh(q.a), 3), p=round(float((np.array(D) <= 0).mean()), 3), sance_s14f=c(q.an, q.awn), sance_s43=c(q.bn, q.bwn), sance_spolu=c(sp, (q.awn + q.bwn) / 2), propad_s14f=round(dd(q.an.values), 1), propad_spolu=round(dd(sp.values), 1))
    o["strazce"] = SD.zapis("S43", "nq_1m", "OOS", P, y.cist[:"2025-11-30"]); h = o["sharpe"]
    k = [h["2019-11/2026"] >= .5 and h["2019-2022"] > 0 and h["2023-11/2026"] > 0, h["2019-11/2026"] > h["neupravené"], h["2× náklady"] >= .3, o["spolu"]["rozdil"] > 0 and o["spolu"]["p"] < .1 and o["spolu"]["sance_spolu"] - o["spolu"]["sance_s14f"] >= 3, o["strazce"]["dsr"] >= .95]
    o["kriteria"] = [bool(x) for x in k]; J.to_csv(K / "vysledky/s43_dny.csv"); (K / "vysledky/s43.json").write_text(json.dumps(o, ensure_ascii=False, indent=1, default=str)); print(json.dumps(o, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    {"vyvoj": vyvoj, "test": test}[sys.argv[1]]() if sys.argv[1:] else print(__doc__)
