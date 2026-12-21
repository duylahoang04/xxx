"""Test S23: S14f (FTMO V3) + páka ×1,5 v den reakce na výsledky 7 megafirem. Prereg docs/strategie-s23-prereg.md (zámek 7941ae9)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import ftmo_soulad_s14f as FS  # noqa: E402
import strazce_dat as SD  # noqa: E402
import challenge_do_roka as C  # noqa: E402
S = FS.S; PRE = "docs/strategie-s23-prereg.md"; NAS = 1.5


def reakce():
    E = pd.read_csv(K / "config/vysledky_firem.csv"); E["t"] = pd.to_datetime(E.zverejneni_ny)
    return E


def main():
    for z in ("IS", "OOS", "HOLDOUT"):
        SD.otevri("nq_1m", z, PRE if z != "IS" else None, "S23")
    D = S.matice(S.nacti()); dlist = [pd.Timestamp(x).date() for x in D[0]]
    for d in dlist:
        FS.ZAKAZ[d] = FS.zakaz_dne(d)
    idx = {(float(D[1][i][0]), float(D[4][i][-1]), float(np.nanmax(D[2][i]))): dlist[i] for i in range(len(dlist))}

    def wrap(o, h, l, c, *a):
        FS.STAV["den"] = idx.get((float(o[0]), float(c[-1]), float(np.nanmax(h)))); return FS.den_obchody(o, h, l, c, *a)
    S.den_obchody = wrap
    d, _ = S.beh(D, naklad_x=2.0)
    dny = pd.DatetimeIndex(d.index).normalize()
    E = reakce(); re = set()
    for t in E.t:
        den = pd.Timestamp(t.date())
        if t.hour >= 12:
            nx = dny[dny > den]
            if len(nx): re.add(nx[0])
        else:
            re.add(den)
    m = dny.isin(re)
    lev23 = np.where(m, np.minimum(4.0, d.lev * NAS), d.lev)
    b = pd.Series((d.lev * d.ciste).values, dny); s = pd.Series(lev23 * d.ciste.values, dny)
    wb = np.minimum((d.lev * d.worst).values, b.values); ws = np.minimum(lev23 * d.worst.values, s.values)
    sh = lambda x: float(x.mean() / x.std() * np.sqrt(252))
    def per(a, o, do): return sh(s[a:do]) - sh(b[a:do]) if o else None
    res = {"dni_reakce": int(m.sum()), "dni_reakce_rocne_2015plus": round(float(m[dny >= "2015"].sum() / (len(dny[dny >= "2015"]) / 252)), 1)}
    for nm, (a, do) in {"IS": ("2010", "2018"), "OOS_HOLD": ("2019", "2026-11-30"), "pol1": ("2019", "2022"), "pol2": ("2023", "2026-11-30")}.items():
        res[nm] = dict(zaklad=round(sh(b[a:do]), 3), s23=round(sh(s[a:do]), 3), rozdil=round(sh(s[a:do]) - sh(b[a:do]), 3))
    def dd(x):
        x = x / x.std() * 0.01; e = (1 + x).cumprod(); return float((e / e.cummax() - 1).min() * 100)
    res["maxdd_2019_stejna_vol"] = dict(zaklad=round(dd(b["2019":]), 2), s23=round(dd(s["2019":]), 2))
    akt = (d.n > 0).values.astype(np.int64); o = dny >= "2019-01-01"
    ch = {}
    for nm, r, w in (("zaklad", b.values, wb), ("s23", s.values, ws)):
        sd_ = r[o].std(); a = C.mc(r[o] / sd_, w[o] / sd_, akt[o], 0.0125, 0.0075, 20000, 1, True, False, 0.02, 252)
        ch[nm] = round(a[1] * 100, 1)
    res["challenge_do_roka_pct"] = ch
    k = [res["OOS_HOLD"]["rozdil"] >= 0.03, res["IS"]["rozdil"] >= 0, res["pol1"]["rozdil"] >= 0 and res["pol2"]["rozdil"] >= 0,
         res["maxdd_2019_stejna_vol"]["s23"] >= res["maxdd_2019_stejna_vol"]["zaklad"] - 1, ch["s23"] >= ch["zaklad"]]
    res["kriteria_1_5"] = [bool(x) for x in k]
    res["strazce"] = SD.zapis("S23", "nq_1m", "OOS", PRE, s["2019":"2025-11-30"].values)
    res["verdikt"] = "KANDIDÁT (prošlo 5/5 na viděných datech)" if all(k) else f"NEPROŠLO ({sum(k)}/5)"
    (K / "vysledky/s23.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
