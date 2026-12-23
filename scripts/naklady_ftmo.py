"""Kolik zbude z pravidel S14f na každém trhu se skutečným nákladem FTMO (živé spready 22. 12. 2026, denní seance). Jen přepočet už viděných testů do 11/2025, žádný nový pokus.
python3 scripts/naklady_ftmo.py"""
import sys, warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import motor_s30 as M, s32_motor as E, s32_vyvoj as V  # noqa: E402
SKLUZ = .1                                                                   # bp na stranu, ODHAD
STRANA = dict(NQ=.28, YM=.23, RTY=1.8, GER40=.22, UK100=.30, FRA40=np.nan, HK50=1.5, AUS200=.56, NKD=.83, GC=.62 + .14)   # půl spreadu + komise, bp; ftmo.com/en/symbols


def trh(t):
    if t in ("NQ", "YM", "RTY"):
        d = pd.read_parquet(V.F + "nq_1m_2010-2026_adj.parquet") if t == "NQ" else V.dbn(f"s24/{t.lower()}_1m.parquet"); D, obj = M.matice(d[d.index < "2025-12-01"], **M.NY, min_podil=380 / 390), True
    else: D, obj = V.matice(t)
    r, _ = E.beh(D, (), obj); r = r[r.index >= "2010-12-01"]; c = STRANA[t] + SKLUZ; h = r.lev * r.hrube; ob = r.lev * r.obrat; n = h - ob * c * 1e-4; n2 = h - 2 * ob * c * 1e-4
    return t, dict(od=str(r.index[0].date()), strana=round(c, 2), hrube=round(M.sh(h), 2), ciste=round(M.sh(n), 2), do2018=round(M.sh(n[:"2018"]), 2), od2019=round(M.sh(n["2019":]), 2), n2x=round(M.sh(n2), 2), unese_bp=round(h.sum() / ob.sum() * 1e4, 2)), n


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as p: R = list(p.map(trh, [t for t, c in STRANA.items() if c == c]))
    print(pd.DataFrame({t: o for t, o, _ in R}).T.sort_values("ciste", ascending=False).to_string()); X = pd.DataFrame({t: n for t, _, n in R}); print(X["2019":].corr().round(2).to_string())
    z = X / X.rolling(60, min_periods=40).std().shift(); f = lambda c, od="2011": round(M.sh(z[c].mean(axis=1).dropna()[od:]), 2)
    for c in (["NQ"], ["NQ", "GER40"], ["NQ", "GER40", "GC"], ["NQ", "GER40", "GC", "NKD"], ["NQ", "GER40", "UK100", "GC", "NKD", "AUS200"]): print("spolu", c, "celé", f(c), "2011-18", round(M.sh(z[c].mean(axis=1).dropna()["2011":"2018"]), 2), "od 2019", f(c, "2019"))
