"""Stín „Tým“: S14f + Twin průlom (věrná kopie, bez ranní části) + S43 na jednom účtu. Jen skládá výsledky, které už zapsaly ostatní stíny. Neobchoduje.
Duy schválil 23. 12. 2026 21:19 kartou, i když tým testem neprošel. Pravidla a kdy se rozhodne: docs/tym-stin.md.
Podíly jsou pevné: každý model stejné riziko, celý účet 0,75 % denně podle let 2019–11/2026. Bez společného denního stopu, stejně jako v testu; S14f má svůj vlastní.
  python3 paper/tym_papir.py ocekavani -> paper/tym_ocekavani.json (podíly a čísla z backtestu)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
OCEK = K / "paper/tym_ocekavani.json"; OD, VOL = "2026-12-24", .75; MODELY = ("S14f", "S43", "Twin průlom")


def slozit(den, s14f, s43, twin):
    """Den účtu v %: součet podílů. Vstupy jsou % účtu, jak je zapisují jednotlivé stíny."""
    w = json.loads(OCEK.read_text())["podily"]; c = {"S14f": w["S14f"] * s14f, "S43": w["S43"] * s43, "Twin průlom": w["Twin průlom"] * twin}
    return dict(den=den, pct=sum(c.values()), cast={k: round(v, 4) for k, v in c.items()})


def ucet(s14f, s43, twin, twin_mam):
    """s14f, s43, twin = {den: % účtu}; twin_mam = dny, které už stín Twin zapsal. Účet končí před prvním dnem, kterému výsledek Twin ještě chybí."""
    o = {}
    for d in sorted(s14f):
        if d < OD: continue
        if d not in twin_mam: break
        o[d] = slozit(d, s14f[d], s43.get(d, 0.), twin.get(d, 0.))
    return o


def zprava(t):
    if not t: return "Tým: zatím žádný den."
    from twin_papir import propad
    p = [q["pct"] for q in t.values()]; E = json.loads(OCEK.read_text()); q = propad(p); s = f"Tým S14f + Twin + S43: {len(p)} dní, účet {((1 + pd.Series(p) / 100).prod() - 1) * 100:+.2f} %, propad {q:.1f} %."
    return s + (" PODMÍNKA KONCE SPLNĚNA (docs/tym-stin.md)." if q <= -E["propad_konec_pct"] else " ČAS NA VYHODNOCENÍ (docs/tym-stin.md)." if len(p) >= 250 else "")


def historie():
    """Denní řady 2011–11/2026 v jednotkách stínů (% účtu): S14f velikost challenge, S43 riziko 0,5 %, Twin velikost podle volatility."""
    import test_n23 as N23, twin_papir as TW, s43_papir as S43
    kon = json.loads((K / "paper/konfigurace.json").read_text()); s = pd.read_csv(K / "vysledky/s43_dny.csv", index_col=0, parse_dates=True); s = s[~s.index.duplicated()]
    a = pd.concat([s.abp[:"2019"], s.a["2020":]]) * 100 * kon["k_challenge"]
    b = pd.concat([s.cbp[:"2019"], s.cist["2020":]]) * 4 * S43.RIZIKO  # cist = zisk v násobku běžného rozpětí, stop je jeho čtvrtina = 1 R
    X = N23.Data(N23.nacti()); O = TW.obchody(X, 8.); c = O[O.mo == 0].groupby("den").pct.sum(); D = a["2011":"2026-11-30"].index; return pd.DataFrame({"S14f": a, "S43": b, "Twin průlom": c}).reindex(D).fillna(0.)


def ocekavani():
    from twin_papir import propad
    R = historie(); q = R["2019":]; w = 1 / q.std(); w *= VOL / (q * w).sum(axis=1).std(); x = (R * w).sum(axis=1); f = lambda y: dict(rocne_pct=round(float(y.mean() * 252), 1), sharpe=round(float(y.mean() / y.std() * 252 ** .5), 2), propad_pct=round(propad(y.values), 1))
    y = x["2019":].values; rng = np.random.default_rng(24); n = len(y); z = [propad(y[(rng.integers(0, n, 13)[:, None] + np.arange(20)).ravel()[:250] % n]) for _ in range(5000)]
    o = dict(podily={k: round(float(v), 4) for k, v in w.items()}, tym={"2011-18": f(x[:"2018"]), "2019+": f(x["2019":])}, s14f={"2011-18": f(R.S14f[:"2018"]), "2019+": f(R.S14f["2019":])}, sd={k: round(float(v), 3) for k, v in q.std().items()}, korelace=q.corr().round(2).to_dict(), dnu_pod_15_rocne=round(float((x["2019":] <= -1.5).mean() * 252), 1), propad_konec_pct=round(float(-np.percentile(z, 1)), 1))
    u = pd.Series(y); k = [u.values[(rng.integers(0, n, 13)[:, None] + np.arange(20)).ravel()[:250] % n].sum() for _ in range(5000)]; o["rok_sum_5_50_95"] = [round(float(v), 1) for v in np.percentile(k, [5, 50, 95])]
    OCEK.write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False)); return R


if __name__ == "__main__" and sys.argv[1:] == ["ocekavani"]:
    R = ocekavani(); import test_tym2 as T; print(R.corrwith(T.rady()[list(MODELY)].reindex(R.index)))
