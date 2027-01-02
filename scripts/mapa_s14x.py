"""Mapa cílů zisku S14f po 0,1 % a dvojic cíl × denní stop. Jen popis známých dat, nic se podle ní nevybírá (docs/test-s14x.md).
python3 scripts/mapa_s14x.py -> vysledky/s14x_mapa.json. Trvá minuty: jeden běh bez cíle na každý stop, cíle se dopočítají z nejlepšího bodu každého obchodu."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import ftmo_soulad_s14f as fs, test_s14x as X  # noqa: E402
CILE = [round(x / 10, 1) for x in range(1, 101)]; STOPY = [.5, .75, 1, 1.5, 2, 3, 0]; OBD = {"2010–2018": slice(None, "2018"), "2019–2026": slice("2019", "2026-11-30")}


def s_cilem(d, t, druh, cil):
    """Denní výsledky s cílem z běhu bez cíle. Stop má v téže minutě přednost (nej u stopnutého obchodu jeho minutu nepočítá)."""
    c = cil / 100 if druh == "cena" else cil / 100 / t.L.values; nakl = t.smer * (t.vystup / t.vstup - 1) - t.g; zas = (t.nej.values * t.vstup.values >= c * t.vstup.values + X.S.TICK)
    po = pd.Series(zas).groupby(t.den.values).cumsum().values; drive = po - zas; g = np.where(zas, c - nakl, t.g)[drive == 0]; q = t[drive == 0]
    r = (pd.Series(g * q.L.values).groupby(q.den.values).sum()).reindex(d.index, fill_value=0.); return r, q.den.values, zas[drive == 0], g * q.L.values


def popis(r, den, zas, z, s):
    y = r[s]; m = (den >= y.index[0]) & (den <= y.index[-1]); e = y.cumsum(); return dict(sharpe=round(X.sh(y), 3), rocne=round(float(y.mean() * 25200), 1), propad=round(float((e - np.maximum(e.cummax(), 0)).min() * 100), 1), usp=round(float((z[m] > 0).mean() * 100), 1), cil=int(zas[m].sum()), obchodu=int(m.sum()))


if __name__ == "__main__":
    D = X.S.matice(X.S.nacti()); X.ZAK = [fs.zakaz_dne(x.date()) for x in D[0]]; V = pd.read_pickle("/tmp/s14x.pkl"); m = 0.
    for j, v in zip(X.JM[1:], X.VERZE[1:]): m = max(m, np.abs(s_cilem(*V["bez"], *v)[0].values - V[j][0].r.values).max())
    print("kontrola proti testu S14x, 16 cílů, největší rozdíl:", m); assert m < 1e-9
    o = {}; zaklad = {}
    for st in STOPY:
        X.STOP = st / 100; d, t = V["bez"] if st == 1.5 else X.beh(D, "bez", 0, stop=bool(st)); zaklad[st] = (d, t)
        o[f"{st}"] = {f"{a}_{c}": {n: popis(*s_cilem(d, t, a, c), s) for n, s in OBD.items()} for a in ("cena", "ucet") for c in CILE} | {"bez": {n: popis(*s_cilem(d, t, "cena", 1e6), s) for n, s in OBD.items()}}
        print("stop", st or "žádný", o[f"{st}"]["bez"], flush=True)
    (K / "vysledky/s14x_mapa.json").write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":"))); pd.to_pickle(zaklad, "/tmp/s14x_mapa.pkl")
    for a in ("cena", "ucet"):
        print(a); [print(c, *[(v["sharpe"], v["rocne"], v["propad"], v["usp"], v["cil"]) for v in o["1.5"][f"{a}_{c}"].values()]) for c in CILE if c <= 3 or c % 1 == 0]
    for a in ("cena", "ucet"):
        for n in OBD: print(a, n, "řádky stop, sloupce cíl .3 .5 .7 1 1.5 2 3 bez"); [print(f"{st or 'žádný':>6}", *[f"{o[str(st)][k][n]['sharpe']:.2f}" for k in [f"{a}_{c}" for c in (.3, .5, .7, 1.0, 1.5, 2.0, 3.0)] + ["bez"]]) for st in STOPY]
