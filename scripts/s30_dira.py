"""Kontrola S30: co vyjde, když díru v datech DAX (6/2020–12/2023) doplní Francie, Británie nebo Euro Stoxx s náklady DAX (ODHAD).
Nález nezávislého auditu 22. 12. 2026 (docs/audity/audit-s29-s30-2026-12-22.md). Žádná nová varianta, jen jiné dny srovnání."""
import sys
from pathlib import Path
import pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s30 as T  # noqa: E402

sh = lambda z: z.mean() / z.std() * 252 ** .5  # noqa: E731
BP = dict(FRA40=.768, UK100=.563, EU50=1.335)


def m(x, od):
    y = x[od:]; g = y.groupby(y.index.to_period("M")).sum(); n = y / y.std() * .01; E = n.cumsum()
    return f"Sharpe {sh(y):.2f}, ztrátové měsíce {(g < 0).mean() * 100:.1f} %, propad při 1 % vol {(E.cummax() - E).max() * 100:.1f} %"


S = pd.read_csv(K / "vysledky/s30_dny.csv", index_col=0, parse_dates=True); z = pd.read_csv(K / "vysledky/s29_dny.csv", index_col=0, parse_dates=True)
A, B = T.noha_dax(), T.noha_nq(); L = B[1].index[(B[1].index >= "2020-06-13") & (B[1].index <= "2023-12-31")]; L = L[~L.isin(S.index)]; f = T.slozeni(A, B, (0., 1.), "dnes", L)
print(f"S14f v díře: {len(f)} dní, Sharpe {sh(f.r):.2f}; od 2019 mimo díru {sh(S.s14f['2019':]):.2f}")
for p in BP:
    h = z[p + "_hrube"]; y = (h - (h - z[p + "_ciste"]) * 0.343 / BP[p])["2020-06-13":"2023-12-31"].dropna(); y = y[~y.index.isin(S.index)]; i = y.index.union(L)
    n = pd.concat([S.s14f, f.r.reindex(i).fillna(0)]).sort_index(); s = 2 / 3 * n + pd.concat([S.dax, y.reindex(i).fillna(0)]).sort_index() / 3
    for od in ("2010", "2019"):
        print(p, "od", od, "| S30:", m(s, od), "| S14f:", m(n, od))
