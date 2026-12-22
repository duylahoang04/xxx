"""Report S30 (2/3 Nasdaq + 1/3 DAX) ve stejné podobě jako report_s14f.py. Nic se netestuje ani neladí, jen přehled už spočítaných pravidel.
Velikost 1 % denní vol (podle let do 2018), denní stop −2 %, dnešní náklady v bp (1×) a dvojnásobek (2×). S14f na stejných dnech pro srovnání.
python3 scripts/report_s30.py"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); warnings.filterwarnings("ignore")
import test_s29 as T9, test_s30 as T, data_dax_fxopen as FX  # noqa: E402

VOL, STOP, IS_END = 0.01, 0.02, pd.Timestamp("2018-12-31")
BP0, NQ0 = T9.BP["GER40"], T.NQ_BODY


def obchody(X, naklad, dny):
    """Obchod = souvislý úsek stejné pozice v jednom dni; výnos v bp bez páky po nákladech obou stran."""
    D, r, P = X; g = D["dny"].get_indexer(r.index); out = []
    for i, den in enumerate(r.index):
        if den not in dny or not P[i].any():
            continue
        p = P[i]; O, C = D["O"][g[i]], D["C"][g[i]]; zm = np.r_[0, np.flatnonzero(np.diff(p)) + 1, len(p)]
        for a, b in zip(zm[:-1], zm[1:]):
            if p[a]:
                out.append((den, np.sign(p[a]), (p[a] * ((O[b] if b < len(p) else C[-1]) - O[a]) / O[0] - 2 * naklad) * 1e4))
    return pd.DataFrame(out, columns=["den", "smer", "bp"])


def serie(m):
    d = x = 0
    for v in m:
        d = d + 1 if v else 0; x = max(x, d)
    return x


def ucet(s):
    k = VOL / s.r[s.index <= IS_END].std(); r = k * s.r; hit = k * s.w <= -STOP; return r.where(~hit, -STOP - 0.0002), hit, k


def metriky(s, tr, dax, nq):
    r, hit, k = ucet(s); E = (1 + r).cumprod(); dd = E / np.maximum(E.cummax(), 1) - 1; roky = len(r) / 252; cagr = E.iloc[-1] ** (1 / roky) - 1
    slo = lambda x: (1 + x).prod() - 1; mes = r.groupby([r.index.year, r.index.month]).apply(slo); rok = r.groupby(r.index.year).apply(slo); q = r.quantile(0.05); sh = lambda x: x.mean() / x.std() * np.sqrt(252)
    o = dict(obdobi=f"{r.index[0].date()}–{r.index[-1].date()}", dni=len(r), k=k, cagr=cagr * 100, vol=r.std() * np.sqrt(252) * 100, sharpe=sh(r), sortino=r.mean() / r[r < 0].std() * np.sqrt(252), max_dd=dd.min() * 100, calmar=cagr / -dd.min(),
             dd_delka_dni=serie(dd < 0), dd_dno=str(dd.idxmin().date()), nejlepsi_den=r.max() * 100, nejhorsi_den=r.min() * 100, nejlepsi_mesic=mes.max() * 100, nejhorsi_mesic=mes.min() * 100, kladne_mesice=(mes > 0).mean() * 100,
             kladnych_let=int((rok.drop(2010) > 0).sum()), let=len(rok) - 1, dni_s_obchodem=s.akt.mean() * 100, var95=q * 100, cvar95=r[r <= q].mean() * 100, sikmost=float(r.skew()), spicatost=float(r.kurt()), stop_zasahy=int(hit.sum()),
             serie_ztrat_dni=serie(r[s.akt] < 0), korelace_nq=float(r.corr(nq.reindex(r.index))), korelace_dax=float(r.corr(dax.reindex(r.index))))
    for nm, t in tr.items():
        w, l = t.bp[t.bp > 0], t.bp[t.bp <= 0]; o[f"obchody_{nm}"] = dict(pocet=len(t), rocne=len(t) / roky, uspesnost=len(w) / len(t) * 100, zisk_bp=w.mean(), ztrata_bp=l.mean(), rr=w.mean() / -l.mean(), pf=w.sum() / -l.sum(), ocekavani_bp=t.bp.mean(), long=(t.smer > 0).mean() * 100)
    for nm, a, b in (("do2019", "2010", "2019"), ("od2020", "2020", "2026")):
        x = r[a:b]; e = (1 + x).cumprod(); o[nm] = dict(sharpe=sh(x), cagr=(e.iloc[-1] ** (252 / len(x)) - 1) * 100, max_dd=(e / np.maximum(e.cummax(), 1) - 1).min() * 100)
    for n in (5, 10, 20):
        o[f"bez_{n}_nejlepsich"] = sh(r.drop(r.nlargest(n).index))
    tab = mes.unstack().mul(100); tab["Rok"] = rok * 100; return o, tab


def zaokr(o):
    return {k: zaokr(v) if isinstance(v, dict) else round(float(v), 2) if isinstance(v, (float, np.floating)) else v for k, v in o.items()}


def main():
    A = T.noha_dax(pd.read_parquet(FX.S31 / "ger40_plny_1m_utc.parquet"), zprava_dle_ny=True); B = T.noha_nq()
    dny = A[1].index.union(B[1].index); dny = dny[(dny >= T9.OD) & (dny <= T9.HO)]; zav = lambda X: pd.Series(X[0]["C"][:, -1], X[0]["dny"]).pct_change(); dax, nq = zav(A), zav(B); vys = {}; roky = {}; jm = {"S30": T.VAHY, "S14f": (0.0, 1.0), "DAX": (1.0, 0.0)}
    for nx in (1, 2):
        T9.BP["GER40"], T.NQ_BODY = BP0 * nx, NQ0 * nx; ta, tb = obchody(A, BP0 * nx * 1e-4, set(dny)), obchody(B, NQ0 * nx / T.NQ_CENA, set(dny))
        for n, v in jm.items():
            s = T.slozeni(A, B, v, "dnes", dny); tr = {k: t for k, t in (("DAX", ta), ("NQ", tb)) if v[k == "NQ"]}; o, tab = metriky(s, tr, dax, nq); vys[f"{n}_{nx}x"] = zaokr(o); roky[f"{n}_{nx}x"] = tab.Rok
            if n == "S30": tab.round(1).to_csv(K / f"vysledky/report_s30_mesice_{nx}x.csv")
            if n == "S30" and nx == 1:
                p = pd.concat([pd.read_csv(K / f"vysledky/{f}.csv", index_col=0, parse_dates=True).r for f in ("s31_dny", "s30_dny_holdout")]); j = pd.concat([s.r, p], axis=1).dropna(); vys["kontrola"] = dict(korelace_se_zamcenym_testem=round(float(j.corr().iloc[0, 1]), 5), dni_jinak=int((abs(j.iloc[:, 0] - j.iloc[:, 1]) > 1e-9).sum()), dni_dax_konec=str(A[1].index[-1].date()), dni_nq_konec=str(B[1].index[-1].date()))
    T9.BP["GER40"], T.NQ_BODY = BP0, NQ0; rt = pd.DataFrame(roky).round(1); rt.to_csv(K / "vysledky/report_s30_roky.csv")
    (K / "vysledky/report_s30.json").write_text(json.dumps(vys, indent=1, ensure_ascii=False)); print(json.dumps({k: vys[k] for k in ("S30_1x", "S30_2x", "S14f_1x", "kontrola")}, ensure_ascii=False)); print(rt.to_string())


if __name__ == "__main__":
    main()
