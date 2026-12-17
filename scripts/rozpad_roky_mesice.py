"""Rozpad dosavadních výsledků po letech a měsících (žádný nový test, pravidla beze změny).
S6 vítěz MA50-B-2ATR (BTC, ETH; riziko 1 %), S7 portfolio BTC+ETH (riziko 1 %), S8 = S6 na NQ (CFD s přirážkou, riziko 1 %).
Výstup: vysledky/rozpad_roky.csv, vysledky/rozpad_mesice.csv, vysledky/rozpad.json (pro stránku s grafy).
S7 nemá jednotlivé obchody (portfolio s rebalancí): „obchody“ = dny, kdy se pozice zmenšila nebo zavřela; úspěšnost = podíl ziskových dní v pozici.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent
sys.path.insert(0, str(K))
OUT = K.parent / "vysledky"


def tabulky(jm, dny, r, tr_dny=None, tr_pnl=None, akt=None, zav=None, od=None):
    s = pd.Series(r, index=pd.DatetimeIndex(dny))
    if od is not None:
        s = s[s.index >= od]
    eq = (1 + s).cumprod()
    roky = []
    for y, x in s.groupby(s.index.year):
        e = (1 + x).cumprod(); pk = np.maximum.accumulate(np.r_[1.0, e.values])[1:]
        row = dict(strategie=jm, rok=int(y), vynos_pct=float((e.iloc[-1] - 1) * 100),
                   max_dd_pct=float(np.max(1 - e.values / pk) * 100), dni=len(x))
        if tr_dny is not None:
            mask = np.array([pd.Timestamp(dny[i]).year == y and (od is None or pd.Timestamp(dny[i]) >= pd.Timestamp(od)) for i in tr_dny], bool)
            tp = tr_pnl[mask]
            row.update(obchodu=int(len(tp)), uspesnost_pct=float((tp > 0).mean() * 100) if len(tp) else None,
                       profit_factor=float(tp[tp > 0].sum() / -tp[tp < 0].sum()) if (tp < 0).any() else None)
        else:
            sel = (s.index.year == y)
            a = akt[np.asarray(pd.DatetimeIndex(dny) >= (od or dny[0]))][sel]
            z = zav[np.asarray(pd.DatetimeIndex(dny) >= (od or dny[0]))][sel]
            xa = x.values[a]
            row.update(obchodu=int(z.sum()), uspesnost_pct=float((xa > 0).mean() * 100) if len(xa) else None,
                       profit_factor=float(xa[xa > 0].sum() / -xa[xa < 0].sum()) if (xa < 0).any() else None)
        roky.append(row)
    mes = ((1 + s).groupby([s.index.year, s.index.month]).prod() - 1) * 100
    mesice = [dict(strategie=jm, rok=int(y), mesic=int(m), vynos_pct=float(v)) for (y, m), v in mes.items()]
    krivka = [dict(d=str(i.date()), e=float(v)) for i, v in eq.resample("W").last().items()]
    return roky, mesice, krivka


def main():
    vys = {}; R = []; M = []
    import test_s6_denni_trend as s6
    for sym, nm in (("BTCUSDT", "S6 BTC"), ("ETHUSDT", "S6 ETH")):
        dd = s6.priprav(sym)
        eqc, eqm, zav, vpoz, pnl, Rr, tdn = s6.beh(dd, "MA50", 2, False, False)
        dny = dd["den"].index.tz_localize(None)
        prev = np.r_[1.0, eqc[:-1]]; r = eqc / prev - 1
        a, b, c = tabulky(nm, dny.values, r, tdn, pnl, od="2021-01-01")
        R += a; M += b; vys[nm] = c
        print(nm, "hotovo", flush=True)
    import test_s7 as s7
    P = s7.priprav(["BTC", "ETH"])
    r, rmin, zav, akt, W = s7.beh(P, uroven=0.01)
    dny = P["dny"].tz_localize(None) if P["dny"].tz is not None else P["dny"]
    a, b, c = tabulky("S7 BTC+ETH", dny.values, r, akt=akt, zav=zav)
    R += a; M += b; vys["S7 BTC+ETH"] = c
    print("S7 hotovo", flush=True)
    import test_s8_nq_trend as s8
    dd = s8.priprav()
    eqc, eqm, zav, vpoz, pnl, tdn = s8.beh(dd, 0.01, s8.PRIRAZKA)
    dny = dd["den"].index
    prev = np.r_[1.0, eqc[:-1]]; r = eqc / prev - 1
    a, b, c = tabulky("S8 Nasdaq", dny.values, r, tdn, pnl, od="2010-08-20")
    R += a; M += b; vys["S8 Nasdaq"] = c
    pd.DataFrame(R).to_csv(OUT / "rozpad_roky.csv", index=False)
    pd.DataFrame(M).to_csv(OUT / "rozpad_mesice.csv", index=False)
    json.dump(dict(roky=R, mesice=M, krivky=vys), open(OUT / "rozpad.json", "w"), ensure_ascii=False)
    pd.set_option("display.width", 200)
    print(pd.DataFrame(R).round(2).to_string(index=False))


if __name__ == "__main__":
    main()
