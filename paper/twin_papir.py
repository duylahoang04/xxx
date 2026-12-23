"""Stín „Twin“ (N23, TikTok @matfinaps) vedle S14f: průlom swingu + ranní momentum na NQ, dvě verze. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
Duy schválil 23. 12. 2026 19:03 kartou, i když strategie testem neprošla. Pravidla a kdy se rozhodne: docs/twin-stin.md. Stejný výpočet jako scripts/test_n23.py.
  kopie = pravidla autora (stop průlomu 8 × ATR), maly_stop = stop 2 × ATR, stejně velký jako cíl.
Zapisuje /mnt/project-files/paper/twin_dny.csv (den, počet obchodů, čistý výsledek v bp a v % účtu) a twin_obchody.csv.
  python3 paper/twin_papir.py            -> dopíše skončené seance
  python3 paper/twin_papir.py ocekavani  -> čísla z backtestu 2018–11/2026 pro obě verze -> paper/twin_ocekavani.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import test_n23 as N  # noqa: E402

SLOZKA = Path("/mnt/project-files/paper"); DENIK, OBCHODY, OCEK = SLOZKA / "twin_dny.csv", SLOZKA / "twin_obchody.csv", K / "paper/twin_ocekavani.json"
OD = "2026-12-24"; VERZE = {"kopie": 8., "maly_stop": 2.}; NAZEV = {"kopie": "Twin", "maly_stop": "Twin s malým stopem"}; PAKA_MAX = 4.


def obchody(X, stop):
    """Obchody jedné verze. Velikost jako v testu: 1 % děleno denní volatilitou posledních 20 dnů."""
    S, druh, mo, od = N.ZAKLAD; T = pd.DataFrame(N.beh(*X.a, X.m, X.nova, X.ranni(druh), *X.hladiny(S), X.at, od, mo, True, True, 900, N.CIL, stop), columns=["i", "j", "smer", "mo", "vstup", "vystup"])
    T["den"] = X.ses[T.i]; T["hrube_bp"] = T.smer * (T.vystup / T.vstup - 1) * 1e4; T["ciste_bp"] = T.hrube_bp - N.BP * 1e4; T["paka"] = np.minimum(PAKA_MAX, .01 / X.vol.reindex(T.den).values); T["pct"] = T.paka * T.ciste_bp / 100
    cil = T.smer * (T.vystup - T.vstup) >= N.CIL * X.at[T.i] - 1e-6; m = X.m[T.j]
    T["proc"] = np.select([(T.mo == 1) & (m == N.KON_MO), T.mo == 1, cil, m == N.KON_BO, X.nova[np.minimum(T.j + 1, len(X.nova) - 1)]], ["konec dne", "stop", "cíl", "konec dne", "konec dne"], "stop"); return T


def vysledky(m, od=OD):
    """m = minuty z archivu (UTC, po očištění přechodu kontraktu). Vrací (dny, obchody) jen za skončené seance: buď už běží další, nebo je po 15:00 Chicaga a žádná pozice není otevřená."""
    x = m.tz_convert("America/Chicago")[["o", "h", "l", "c"]].dropna(); t = x.index[-1]; konec = (t.tz_localize(None) + pd.Timedelta(hours=7)).normalize() + pd.Timedelta(hours=17, minutes=1)
    x.loc[konec.tz_localize("America/Chicago")] = x.c.iloc[-1]; X = N.Data(x.assign(c_raw=x.c)); p = len(X.m) - 2; posl = X.ses[p]; D, O = [], []  # poslední řádek je umělý, zavře otevřenou pozici, aby šla poznat
    for v, stop in VERZE.items():
        T = obchody(X, stop); bezi = bool((T.j == p).any() and X.m[p] != N.KON_BO); hotove = [d for d in X.D.index if d >= pd.Timestamp(od) and X.vol[d] > 0 and (d < posl or (d == posl and 900 <= X.m[p] < 1020 and not bezi))]
        T = T[T.den.isin(hotove)]; g = T.groupby("den"); D.append(pd.DataFrame(dict(verze=v, obchodu=g.size(), ciste_bp=g.ciste_bp.sum(), pct=g.pct.sum()), index=pd.DatetimeIndex(hotove)).fillna(dict(obchodu=0, ciste_bp=0., pct=0.)))
        c = lambda i: X.x.index[i].tz_convert("Europe/Prague").strftime("%Y-%m-%d %H:%M"); O.append(T.assign(verze=v, cas1=[c(i) for i in T.i], cas2=[c(i) for i in T.j]))
    D = pd.concat(D); D.index = D.index.strftime("%Y-%m-%d"); D.index.name = "den"; O = pd.concat(O); O["den"] = O.den.dt.strftime("%Y-%m-%d"); return D.reset_index().round(4), O[["den", "verze", "mo", "smer", "cas1", "vstup", "cas2", "vystup", "proc", "ciste_bp", "paka", "pct"]].round(4)


def propad(p): c = np.cumsum(p); return float((c - np.maximum.accumulate(np.maximum(c, 0))).min()) if len(c) else 0.


def zprava(D):
    if not len(D): return "Stín Twin: zatím žádný den."
    E = json.loads(OCEK.read_text()); s = []
    for v, g in D.groupby("verze"):
        n = int(g.obchodu.sum()); u = float(g.pct.sum()); bp = g.ciste_bp.sum() / n if n else 0.; q = propad(g.pct.values); s.append(f"{NAZEV[v]}: {len(g)} dní, {n} obchodů, účet {u:+.2f} %, {bp:+.1f} bp na obchod (backtest {E[v]['ciste_bp']:+.1f}), propad {q:.1f} %." + (" PODMÍNKA KONCE SPLNĚNA (docs/twin-stin.md)." if q <= -E[v]["propad_konec_pct"] or (n >= 100 and u < 0) else " ČAS NA VYHODNOCENÍ (docs/twin-stin.md)." if n >= 100 else ""))
    return "Stín " + " ".join(s)


def ocekavani():
    X = N.Data(N.nacti()); o = {}
    for v, stop in VERZE.items():
        T = obchody(X, stop); o[v] = {}
        for k, (a, b) in {"2010-17": ("2010-10", "2018"), "2018+": ("2018", "2027")}.items():
            t = T[(T.den >= a) & (T.den < b)]; d = t.groupby("den").pct.sum().reindex(X.D[a:str(int(b) - 1)].index).fillna(0); o[v][k] = dict(obchodu_rocne=round(len(t) / len(d) * 252, 1), uspesnost_pct=round(float((t.ciste_bp > 0).mean() * 100), 1), ciste_bp=round(float(t.ciste_bp.mean()), 2), sd_bp=round(float(t.ciste_bp.std()), 1), sharpe=N.sh(d), denni_vol_pct=round(float(d.std()), 3))
        dn = int(100 / o[v]["2018+"]["obchodu_rocne"] * 252); n = len(d); rng = np.random.default_rng(23); y = d.values; q = [propad(y[(rng.integers(0, n, dn // 10 + 1)[:, None] + np.arange(10)).ravel()[:dn] % n]) for _ in range(5000)]
        o[v].update(ciste_bp=o[v]["2018+"]["ciste_bp"], uspesnost_pct=o[v]["2018+"]["uspesnost_pct"], dnu_na_100=dn, propad_konec_pct=round(float(-np.percentile(q, 1)), 1))
    OCEK.write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False, indent=1))


def main():
    import s14_papir as P
    D, O = vysledky(P.bez_rolovani(pd.read_parquet(P.ARCHIV))); st = pd.read_csv(DENIK) if DENIK.exists() else pd.DataFrame(columns=["den", "verze"]); mam = set(zip(st.den, st.verze)); f = lambda x: x[[z not in mam for z in zip(x.den, x.verze)]]; D, O = f(D), f(O)
    if len(D):
        so = pd.read_csv(OBCHODY) if OBCHODY.exists() else None; D = pd.concat([st, D]) if len(st) else D; D.to_csv(DENIK, index=False); (pd.concat([so, O]) if so is not None else O).to_csv(OBCHODY, index=False)
    else: D = st
    print(zprava(D))


if __name__ == "__main__":
    ocekavani() if sys.argv[1:] == ["ocekavani"] else main()
