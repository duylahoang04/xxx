"""S9 diagnostika (jen informace, verdikt se nemění): Sharpe portfolia A a B bez přirážky CFD a bez nákladů."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_s9_trhy as T

tr = T.nacti()
for prir, ts, nm in ((0.025, 1.5, "verdikt: CFD 2,5 % + 1,5 ticku"), (0.0, 1.5, "futures: bez přirážky, 1,5 ticku"), (0.0, 0.0, "hrubě: bez nákladů")):
    T.PRIRAZKA = prir
    for v, fn in (("A", T.beh_a), ("B", T.beh_b)):
        per = {t: fn(g, t, 0, ts) for t, g in tr.items()}
        P = T.portfolio(per).loc[T.ZAC:T.KON]
        tt = {t: round(T.sh(x.loc[T.ZAC:T.KON].r.dropna()), 2) for t, x in per.items()}
        print(nm, v, "portfolio Sharpe", round(T.sh(P.r), 3), "| H1", round(T.sh(P.loc[:"2018-06-30"].r), 2),
              "H2", round(T.sh(P.loc["2018-07-01":].r), 2), "| ZT", tt["ZT"], "ES", tt["ES"], "CL", tt["CL"], "GC", tt["GC"])
