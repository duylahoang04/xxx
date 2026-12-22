"""Stín S32 (S14f s velikostí podle síly dne a směru noci) v paperu vedle S14f. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
Zapisuje /mnt/project-files/paper/s32_dny.csv: S32 i S14f stejným kódem, obě 1,25 % denní vol a denní stop −2 %, náklad 0,975 b na stranu. Pravidla docs/strategie-s32-prereg.md."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import test_s30 as S30, s32_motor as E, ftmo_soulad_s14f as FS  # noqa: E402
from s30_papir import priprav, STOP, SKLUZ, OD, SLOZKA  # noqa: E402

DENIK = SLOZKA / "s32_dny.csv"; MODEL = ("V2", "V6", "C")
K_CH = dict(s32=1.252, s14f=1.433)   # násobek páky na 1,25 % denní vol, 2019–11/2026, vysledky/s32_dny.csv


def vysledky(nq, od=OD):
    D, r0, _ = S30.noha_nq(priprav(nq)); n = len(D["dny"]); a = np.tile([10 ** 6, -1], (n, 1)); b = a.copy()
    for i, x in enumerate(D["dny"]):
        zak, ft = FS.zakaz_dne(x.date())
        if 900 in zak: a[i] = (330, 360)
        if ft: b[i] = (240, 270)
    dny = r0.index[r0.index >= od]; o = {}
    if not len(dny): return pd.DataFrame()
    for jm, kody in (("s32", MODEL), ("s14f", ())):
        X = (D, *E.beh(D, kody, True, a, b)); s = S30.slozeni(X, X, (0.0, 1.0), "body", dny); u, w = s.r * K_CH[jm], s.w * K_CH[jm]
        o[jm + "_pct"] = np.where(w <= -STOP, -STOP - SKLUZ, u) * 100
        if jm == "s32":
            q = np.abs(pd.DataFrame(X[2], index=X[1].index).loc[dny]); o["nasobek_max"] = q.max(axis=1).values; o["obchod"] = (q.max(axis=1) > 0).values
    return pd.DataFrame(o, index=pd.Index(dny.strftime("%Y-%m-%d"), name="den")).round(4)


def main():
    import s14_papir as P
    v = vysledky(P.bez_rolovani(pd.read_parquet(P.ARCHIV))); st = pd.read_csv(DENIK, index_col="den") if DENIK.exists() else pd.DataFrame()
    x = pd.concat([st, v[~v.index.isin(st.index)]]) if len(st) else v; x.to_csv(DENIK); e = lambda c: ((1 + x[c] / 100).prod() - 1) * 100
    print(f"Stín S32: {len(x)} dní, S32 {e('s32_pct'):+.2f} %, S14f stejným kódem {e('s14f_pct'):+.2f} %, s obchodem {int(x.obchod.sum())} dní.")


if __name__ == "__main__":
    main()
