"""Podklady reportu Tým 2 (popis po testu, docs/test-tym2.md). Navíc tříčlenný tým z modelů, které už běží nanečisto. Čísla jsou bez denního stopu, stejně jako v zamčeném testu; denní stop −1,5 % se počítá jen v simulaci challenge.
  python3 scripts/report_tym2.py SLOŽKA -> vysledky/report_tym2.json a stránka index.html"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import test_tym2 as T, report_2026 as Q, strazce_dat as SD  # noqa: E402
OBD = {"2011–2018": ("2011", "2018"), "2019–2026": ("2019", "2026"), "2026": ("2026", "2026")}


def main():
    R = T.rady(); L = list(R); S = {"S14f": ["S14f"], "Tým 5 modelů": L, "Tým 3 modelů": ["S14f", "Twin průlom", "S43"]}; t2 = json.loads((K / "vysledky/tym2.json").read_text()); D = R["2011":].index; D26 = D[D >= "2026"]
    dn = pd.read_csv("/mnt/project-files/data/velky_den/dny.csv", index_col=0, parse_dates=True); o = dict(dny=[str(d.date()) for d in D26], ucty={}, modely=L, mezery=t2["mezery"], mes=t2["mesice_ztraty_s14f"], mesm=t2["mesice_ztraty_modely"], trh=[round(float(v) * 100, 2) for v in (dn.c / dn.o - 1).reindex(D26).fillna(0)])
    # výsledek každého modelu po obdobích ve stejném riziku a dvojice období, kdy jeden kryje druhého
    sd = R["2019":].std(); o["roky_modely"] = {n: {int(k): round(float(v), 1) for k, v in (R[n]["2011":].dropna() / sd[n] * .75).groupby(lambda i: i.year).sum().items()} for n in L}
    for n, m in S.items():
        x, v = T.tym(R, m); M = R.index.to_period("M"); C = pd.DataFrame(0., R.index, m)  # podíly modelů stejnými vahami jako v T.tym
        for k in M.unique():
            i = M == k; h = R[M < k]
            for q in v[str(k)]: y = h[q].dropna(); y = y[y.ne(0).cummax()]; C.loc[i, q] = R[q][i] / y.std() / len(v[str(k)]) ** .5
        assert np.allclose(C.sum(axis=1), x, atol=1e-9); s = .75 / x["2019":].std(); C, x = C["2011":] * s, x["2011":] * s; e = x; a = dict(mesice={str(k): round(float(q), 2) for k, q in e.groupby(e.index.to_period("M")).sum().items()}, obd={}, clenove=m)
        for k, (b, c) in OBD.items():
            y = e[b:c]; let = len(y) / 252; me = y.groupby(y.index.to_period("M")).sum(); z = np.sort(y.values)[::-1]; se = mx = 0
            for q in me: se = se + 1 if q < 0 else 0; mx = max(mx, se)
            a["obd"][k] = dict(rocne=round(float(y.sum() / let), 1), soucet=round(float(y.sum()), 1), sharpe=T.sh(y), propad=T.dd(y), dnu_plus=round(float((y > 0).sum() / (y != 0).sum() * 100), 0), zisk=round(float(y[y > 0].mean() * 1000)), ztrata=round(float(y[y < 0].mean() * 1000)), rr=round(float(-y[y > 0].mean() / y[y < 0].mean()), 2), obch_dnu=round(float((y != 0).mean() * 100)), mesicu_plus=int((me > 0).sum()), mesicu=len(me), mes_nej=round(float(me.max()), 1), mes_hor=round(float(me.min()), 1), serie_mes=mx, nejlepsi=round(float(y.max()), 1), nejhorsi=round(float(y.min()), 1), bez_nej={str(w): round(float(z[round(w * let):].sum() / let), 1) for w in (1, 3, 5, 10)})
        a["den"] = e["2026":].round(3).tolist(); a["cast"] = {q: C[q]["2026":].round(3).tolist() for q in m}; k = e.resample("W").sum().cumsum(); a["krivka"] = k.round(1).tolist(); o["tydny"] = [str(b.date()) for b in k.index]
        r = x.values / 100; w = np.minimum(r, 0); per = D.to_period("M"); st = [int(np.flatnonzero(per == q)[0]) for q in per.unique()]; ch = {str(per[i]): Q.challenge(D[:min(len(D), i + 252)], r, w, i) for i in st}; pln = [str(per[i]) for i in st if i + 252 <= len(D)]
        a["challenge"] = {q: [str(z.date()) if hasattr(z, "date") else z for z in ch[q][:4]] for q in ch if q >= "2026"}; a["challenge_rok"] = {f: {s_: sum(ch[q][0] == s_ for q in pln if lo <= q <= hi) for s_ in ("prošla", "padla", "běží")} for f, lo, hi in (("2011–2018", "2011", "2018-12"), ("2019–2025", "2019", "2025-12"))}; o["ucty"][n] = a; print(n, a["obd"], a["challenge_rok"], "\n")
    if not any(z["typ"] == "navrh" and z["strategie"] == "Tým 3" for z in SD._zaznamy()): SD.navrh("Tým 3", 1, "S14f + Twin průlom + S43, popis po testu Tým 2")
    (K / "vysledky/report_tym2.json").write_text(json.dumps(o, ensure_ascii=False))
    if len(sys.argv) > 1: t = (K / "reporty/tym2_sablona.html").read_text().replace("__DATA__", json.dumps(o, ensure_ascii=False, separators=(",", ":"))); C = Path(sys.argv[1]); C.mkdir(parents=True, exist_ok=True); (C / "index.html").write_text(t)


if __name__ == "__main__": main()
