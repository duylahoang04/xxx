"""Stín S30 (NQ + DAX, rizika 2 : 1) v paperu, od 12/2026. Jen počítá, neobchoduje. Volá ho paper/s14_papir.py po svém deníku.
Data: NQ=F z archivu paperu, DAX ^GDAXI 1 min z Yahoo (index Xetra, zdarma, max. 30 dní zpět). Náklady: NQ 0,975 b, DAX 1,23/2 b + 0,1 bp na stranu.
Zapisuje /mnt/project-files/paper/s30_dny.csv: účet ve fázi 1 (1,25 % denní vol, denní stop −2 %), po nohách. Pravidla docs/strategie-s30-prereg.md."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import motor_s30 as M, test_s30 as S30, test_s29 as S29  # noqa: E402

SLOZKA = Path("/mnt/project-files/paper"); DAX, DENIK = SLOZKA / "dax_yahoo_1m.parquet", SLOZKA / "s30_dny.csv"
K_CH = 1.87        # násobek páky na 1,25 % denní vol; S30 2019–11/2026 mimo díru, vysledky/s30_dny*.csv
STOP, SKLUZ = 0.02, 0.0008   # denní stop a medián skluzu přes něj (0,065 × 1,25 %), docs/politika-challenge-s30.md
OD = "2026-12-16"  # stejný začátek jako paper S14f


def priprav(d):
    d = d.copy(); d["v"] = d.v if "v" in d else 1.0; d["c_raw"] = d.c; d["kontrakt"] = 1; return d[["o", "h", "l", "c", "v", "c_raw", "kontrakt"]].astype(float)


def vysledky(nq, dax, od=OD, k=K_CH):
    A, B = S30.noha_dax(priprav(dax), zprava_dle_ny=True), S30.noha_nq(priprav(nq)); dny = A[1].index.union(B[1].index); dny = dny[dny >= od]
    if not len(dny):
        return pd.DataFrame()
    c = {n: S30.slozeni(A, B, v, "body", dny) for n, v in (("r", S30.VAHY), ("dax", (S30.VAHY[0], 0.0)), ("nq", (0.0, S30.VAHY[1])))}
    u = c["r"].r * k; w = c["r"].w * k; zasah = w <= -STOP
    return pd.DataFrame(dict(ucet_pct=np.where(zasah, -STOP - SKLUZ, u) * 100, nejhorsi_pct=np.where(zasah, -STOP - SKLUZ, w) * 100, stop=zasah, dax_pct=c["dax"].r * k * 100, nq_pct=c["nq"].r * k * 100,
                             ma_dax=dny.isin(A[1].index), ma_nq=dny.isin(B[1].index)), index=pd.Index(dny.strftime("%Y-%m-%d"), name="den")).round(4)


def main():
    import s14_papir as P, time
    stary = pd.read_parquet(DAX) if DAX.exists() else pd.DataFrame(); ted = int(time.time()); od = ted - 29 * 86400 if stary.empty else int(stary.index.max().timestamp()) - 3600; kusy = []
    while od < ted:
        kusy.append(P.stahni_yahoo(od, min(od + 7 * 86400, ted), "%5EGDAXI")); od += 7 * 86400
    d = pd.concat([x for x in [stary] + kusy if len(x)]); d = d[~d.index.duplicated(keep="last")].sort_index(); d.to_parquet(DAX)
    v = vysledky(P.bez_rolovani(pd.read_parquet(P.ARCHIV)), d); hotove = pd.read_csv(DENIK, index_col="den") if DENIK.exists() else pd.DataFrame()
    v = v[v.ma_dax & v.ma_nq | (v.index < v.index.max())] if len(v) else v     # dnešek jen s oběma nohama; starší den s jednou nohou = svátek
    n = v[~v.index.isin(hotove.index)] if len(hotove) else v; x = pd.concat([hotove, n]) if len(hotove) else n
    x.to_csv(DENIK); e = (1 + x.ucet_pct / 100).prod() - 1
    print(f"Stín S30 (NQ + DAX, 1,25 % vol): {len(x)} dní, účet {e * 100:+.2f} %, z toho DAX {x.dax_pct.sum():+.2f}, NQ {x.nq_pct.sum():+.2f} p. b.; nejhorší den {x.nejhorsi_pct.min():+.2f} %, stopů {int(x['stop'].sum())}.")


if __name__ == "__main__":
    main()
