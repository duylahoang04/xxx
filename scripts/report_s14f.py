"""Report S14f: metriky tradera + měsíční zisky. Velikost 1 % denní vol (cíl ~16 %/rok), náklady 2× (spread FTMO), denní stop −2 %."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402
S = F.S; S.OOS_END = pd.Timestamp("2026-11-30")
VOL, STOP = 0.01, 0.02
NX = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0


def main():
    D = S.matice(S.nacti())
    d, t = S.beh(D, naklad_x=NX)
    x = d.lev * d.ciste; w = np.minimum(d.lev * d.worst, x)
    k = VOL / x[x.index <= S.IS_END].std()
    r = k * x; m = k * w; hit = m <= -STOP; r = r.where(~hit, -STOP - 0.0002)
    E = (1 + r).cumprod(); dd = E / E.cummax() - 1
    yrs = len(r) / 252; cagr = E.iloc[-1] ** (1 / yrs) - 1
    neg = r[r < 0]
    # délka propadu
    pod = dd < 0; dl = mx = 0
    for v in pod.values:
        dl = dl + 1 if v else 0; mx = max(mx, dl)
    mes = r.groupby([r.index.year, r.index.month]).apply(lambda s: (1 + s).prod() - 1)
    roky = r.groupby(r.index.year).apply(lambda s: (1 + s).prod() - 1)
    tr = t.set_index("den"); tc = tr.ciste * 1e4
    win = tc[tc > 0]; los = tc[tc <= 0]
    # série ztrátových dnů s obchodem
    akt = r[d.n > 0]; st = mxs = 0
    for v in akt.values:
        st = st + 1 if v < 0 else 0; mxs = max(mxs, st)
    q = r.quantile(0.05)
    res = dict(obdobi=f"{r.index[0].date()}–{r.index[-1].date()}", dni=len(r), cagr=cagr * 100, vol=r.std() * np.sqrt(252) * 100,
               sharpe=r.mean() / r.std() * np.sqrt(252), sortino=r.mean() / neg.std() * np.sqrt(252),
               max_dd=dd.min() * 100, calmar=cagr / -dd.min(), dd_delka_dni=mx, dd_datum=str(dd.idxmin().date()),
               nejlepsi_den=r.max() * 100, nejhorsi_den=r.min() * 100, nejlepsi_mesic=mes.max() * 100, nejhorsi_mesic=mes.min() * 100,
               kladne_mesice=(mes > 0).mean() * 100, kladne_roky=(roky > 0).mean() * 100, dni_s_obchodem=(d.n > 0).mean() * 100,
               obchodu=len(tc), obchodu_rok=len(tc) / yrs, uspesnost=len(win) / len(tc) * 100, prum_zisk_bp=win.mean(), prum_ztrata_bp=los.mean(),
               rr=win.mean() / -los.mean(), pf=win.sum() / -los.sum(), ocekavani_bp=tc.mean(), var95=q * 100, cvar95=r[r <= q].mean() * 100,
               sikmost=float(r.skew()), spicatost=float(r.kurt()), korelace_nq=float(r.corr(pd.Series(D[4][:, -1], index=D[0]).pct_change().reindex(r.index))),
               stop_zasahy=int(hit.sum()), serie_ztrat_dni=mxs, prum_paka=float((k * d.lev).mean()), max_paka=float((k * d.lev).max()),
               long_podil=float((tr.smer == 1).mean() * 100))
    for a0, b0 in [('2010_2019', ('2010', '2019')), ('2020_2026', ('2020', '2026'))]:
        q2 = r[b0[0]:b0[1]]; e2 = (1 + q2).cumprod(); res['sharpe_' + a0] = q2.mean() / q2.std() * np.sqrt(252); res['cagr_' + a0] = (e2.iloc[-1] ** (252 / len(q2)) - 1) * 100; res['maxdd_' + a0] = (e2 / e2.cummax() - 1).min() * 100
    res = {a: (round(b, 2) if isinstance(b, float) else b) for a, b in res.items()}
    tab = mes.unstack().mul(100).round(1); tab["Rok"] = (roky * 100).round(1)
    tab.to_csv(K / f"vysledky/report_s14f_mesice_{NX:g}x.csv")
    (K / f"vysledky/report_s14f_{NX:g}x.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False)); print(tab.to_string())


if __name__ == "__main__":
    main()
