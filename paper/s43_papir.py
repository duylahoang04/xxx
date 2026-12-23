"""Stín S43 (upravený model vantxr: 9:35 NY podle VWAP, jen silné dny) vedle S14f. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
Duy schválil 23. 12. 2026 3:21 kartou, i když S43 testem neprošla. Pravidla a podmínky konce: docs/test-s43.md. Stejný výpočet jako scripts/test_s43.py.
Zapisuje /mnt/project-files/paper/s43_dny.csv: vzdálenost od VWAP v násobcích běžného rozpětí, směr, výsledek v R (1 R = stop) a v % účtu při riziku 0,5 % na obchod."""
import sys
from pathlib import Path
import pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import test_s43 as T  # noqa: E402

DENIK = Path("/mnt/project-files/paper/s43_dny.csv"); OD = "2026-12-23"  # první seance po zamčení pravidel
RIZIKO, PROPAD_R, MIN_OBCHODU = 0.5, 24.2, 50


def vysledky(m, od=OD):
    """m = minuty z archivu (UTC, po očištění přechodu kontraktu). Vrací jen skončené seance."""
    x = m.tz_convert("America/New_York").assign(kon=0); V = T.priprav(x, od)
    V = [v for v in V if v[5][-1] >= 385]  # seance musí dojít aspoň do 15:55
    if not V: return pd.DataFrame()
    t = T.beh(V, .3, .25, True); r = ((t.hrube - t.nbody) * 4)
    o = pd.DataFrame(dict(vzdalenost=[v[7] for v in V], smer=t.smer, hrube_R=t.hrube * 4, ciste_R=r, ucet_pct=r * RIZIKO))
    o.index = pd.Index(t.index.strftime("%Y-%m-%d"), name="den"); return o.round(4)


def zprava(x):
    if not len(x): return "Stín S43: zatím žádný den."
    c = x.ciste_R.cumsum(); p = float((c - c.cummax().clip(lower=0)).min()); n = int((x.smer != 0).sum()); d = x.iloc[-1]
    dnes = "bez obchodu" if d.smer == 0 else f"{'long' if d.smer > 0 else 'short'} {d.ciste_R:+.2f} R"
    s = f"Stín S43 ({x.index[-1]}: {dnes}): {len(x)} dní, {n} obchodů, {c.iloc[-1]:+.1f} R, účet {x.ucet_pct.sum():+.2f} % při riziku {RIZIKO} % na obchod, propad {p:.1f} R. Backtest: +0,25 R na obchod, 51 obchodů ročně."
    if p <= -PROPAD_R or (n >= MIN_OBCHODU and c.iloc[-1] < 0): s += " PODMÍNKA KONCE SPLNĚNA, sledování ukončit (docs/test-s43.md)."
    return s


def main():
    import s14_papir as P
    v = vysledky(P.bez_rolovani(pd.read_parquet(P.ARCHIV))); st = pd.read_csv(DENIK, index_col="den") if DENIK.exists() else pd.DataFrame()
    x = pd.concat([st, v[~v.index.isin(st.index)]]) if len(st) else v
    if len(x): x.to_csv(DENIK)
    print(zprava(x))


if __name__ == "__main__":
    main()
