"""S9 příprava dat: denní svíčky 30 futures (Databento .v.0 + .v.1) -> zpětně upravené řady bez skoků při rolování.
- Neděle (krátká večerní seance CME v UTC) se slučuje do pondělí (open z neděle, high/low max/min, close pondělí).
- Výnos dne = close předního kontraktu dnes / close TÉHOŽ kontraktu včera (z .v.0 nebo .v.1). Rolování tak nevytvoří skok
  a reálný pohyb dne se nezahodí (oprava chyby z S8, kde .c.0 + poměr nulovaly pohyb).
- Upravená cena = kumulativní součin výnosů, OHLC přeškálované poměrem upravená/skutečná cena.
Výstup: data/s9_upravene.parquet (date, trh, o,h,l,c upravené, c_raw, id, roll, nahradni)
"""
from pathlib import Path
import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent


def main():
    d = pd.read_parquet(K / "data" / "s9_1d.parquet")
    d["date"] = d.index.tz_localize(None).normalize()
    ned = d.date.dt.dayofweek == 6
    d.loc[ned, "date"] += pd.Timedelta(days=1)
    d = d[d.date.dt.dayofweek < 5]
    d["trh"] = d.symbol.str.split(".").str[0]; d["poz"] = d.symbol.str.split(".").str[2].astype(int)
    vys = []; stat = []
    for trh, g in d.groupby("trh"):
        # agregace (neděle + pondělí) po kontraktu
        g = g.sort_index()
        posl = g.groupby(["poz", "date"]).instrument_id.transform("last")
        smis = int(((g.instrument_id != posl) & (g.poz == 0)).sum())
        g = g[g.instrument_id == posl]  # sloučený den jen z kontraktu, který platí na konci dne
        a = (g.groupby(["poz", "date"])
             .agg(id=("instrument_id", "last"), o=("open", "first"), h=("high", "max"), l=("low", "min"),
                  c=("close", "last"), ids=("instrument_id", "nunique")))
        v0 = a.loc[0].copy()
        px = {}
        for poz in (0, 1):
            if poz in a.index.get_level_values(0):
                for (dt, r) in a.loc[poz].iterrows():
                    px[(dt, r.id)] = r.c
        dates = v0.index; ids = v0.id.values; c = v0.c.values
        r = np.zeros(len(v0)); roll = np.zeros(len(v0), bool); nahr = np.zeros(len(v0), bool)
        for i in range(1, len(v0)):
            if ids[i] != ids[i - 1]:
                roll[i] = True
            p = px.get((dates[i - 1], ids[i]))
            if p is None or p <= 0 or c[i] <= 0:
                nahr[i] = True  # chybí včerejší cena téhož kontraktu -> výnos 0 (počítáno, hlášeno)
                continue
            r[i] = c[i] / p - 1
        P = np.cumprod(1 + r) * (c[0] if c[0] > 0 else 1.0)
        s = P / v0.c.values
        out = pd.DataFrame({"trh": trh, "o": v0.o.values * s, "h": v0.h.values * s, "l": v0.l.values * s, "c": P,
                            "c_raw": v0.c.values, "r": r, "id": ids, "roll": roll, "nahradni": nahr}, index=dates)
        vys.append(out)
        stat.append(dict(trh=trh, dni=len(out), od=dates[0].date(), do=dates[-1].date(), rolovani=int(roll.sum()),
                         chybi_cena=int(nahr.sum()), chybi_pri_rolu=int((nahr & roll).sum()), smis_ned=smis,
                         max_den=float(np.abs(r).max() * 100), dni_nad_10pct=int((np.abs(r) > 0.10).sum()),
                         zaporna_cena=int((v0.c.values <= 0).sum())))
    df = pd.concat(vys); df.index.name = "date"
    df.reset_index().to_parquet(K / "data" / "s9_upravene.parquet")
    st = pd.DataFrame(stat)
    pd.set_option("display.width", 250)
    print(st.to_string(index=False))
    st.to_csv(K / "vysledky" / "s9_kontrola_dat.csv", index=False)


if __name__ == "__main__":
    main()
