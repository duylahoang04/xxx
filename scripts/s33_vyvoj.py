"""S33 rodina A: nákup po slabém zavření světových indexů (docs/vyvoj-s33-plan.md). Výběr JEN na datech do 31. 12. 2018.
python3 scripts/s33_vyvoj.py  (data: Yahoo, denně, soubor z argumentu nebo /tmp/claude-0/s33/denni.pkl)"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore"); K = Path(__file__).resolve().parent.parent
REG = {"USA": ["US500", "US100", "US30", "US2000"], "Evropa": ["GER40", "UK100", "FRA40", "EU50", "SPN35", "N25"], "Asie": ["JP225", "HK50", "AUS200"]}
TRHY = [x for v in REG.values() for x in v]
SWAP = dict(US500=2.46, US100=2.62, US30=2.49, US2000=1.88, GER40=1.98, UK100=2.52, FRA40=1.96, EU50=1.98, SPN35=1.93, N25=.97, JP225=1.57, HK50=2.37, AUS200=2.79)      # bp za noc, long, ftmo.com 22. 12. 2026
SWAPS = dict(US500=-.02, US100=-.10, US30=-.09, US2000=.51, GER40=.20, UK100=-.08, FRA40=.20, EU50=.20, SPN35=.19, N25=-.10, JP225=.64, HK50=-.07, AUS200=-.15)           # short (kladné = platíme)
STRANA = {k: 2.0 if k in ("SPN35", "N25", "HK50", "AUS200", "US2000") else 1.0 for k in TRHY}          # bp na stranu, ODHAD
OD_HL = dict(GER40=1994, JP225=1989, HK50=1990, AUS200=2001)                                            # od kdy má řada denní maximum a minimum
VAR = ("A1", "A2", "A3", "A4", "A5", "A6"); CIL = .01


def rsi2(c):
    d = c.diff(); u = d.clip(lower=0).ewm(alpha=.5, adjust=False).mean(); v = (-d.clip(upper=0)).ewm(alpha=.5, adjust=False).mean(); return 100 * u / (u + v)


def drz(vstup, vystup):
    p = np.zeros(len(vstup)); q = 0
    for i, (a, b) in enumerate(zip(vstup, vystup)):
        if q == 0 and a: q = 1
        elif q == 1 and b: q = 0
        p[i] = q
    return p


def trh(d, k, kod, nx=1.0, ibs_mez=.2, okno=20):
    """Pozice určená na zavření dne t (váha na účet), výnos zavření t -> zavření t+1 zapsaný ke dni t+1."""
    d = d[d.index.year >= OD_HL.get(k, 1985)]; d = d[(d.Close > 0) & (d.High >= d.Low)]; c = d.Close; r = c.pct_change(); s = r.rolling(okno).std(); ibs = ((c - d.Low) / (d.High - d.Low)).where(d.High > d.Low, .5)
    lo = ibs < ibs_mez; hi = ibs > 1 - ibs_mez
    if kod in ("A1", "A3"): z = lo * 1.0
    elif kod == "A2": z = (lo & (r < -s.shift())) * 1.0
    elif kod == "A4": z = pd.Series(drz(rsi2(c) < 10, c > c.rolling(5).mean()), c.index)
    elif kod == "A5": z = pd.Series(drz(lo, hi), c.index)
    elif kod == "A6": z = lo * 1.0 - hi * 1.0
    else: z = pd.Series(1.0, c.index)                                   # držení
    v = CIL / s if kod != "A3" else CIL / s.expanding(250).median()
    p = (z * v.clip(upper=3)).where(s.notna() & v.notna(), 0.0); noci = pd.Series(np.r_[(d.index[1:] - d.index[:-1]).days, 1], c.index).clip(upper=5); y = r.shift(-1)
    swap = (p.clip(lower=0) * SWAP[k] + (-p).clip(lower=0) * SWAPS[k]) * noci * 1e-4
    obr = p.diff().abs().fillna(p.abs()); h = p * y; n = h - nx * (obr * STRANA[k] * 1e-4 + swap)
    o = pd.DataFrame(dict(h=h, n=n, p=p, drz=y * v.clip(upper=3)), index=c.index); o.index = pd.DatetimeIndex(np.r_[d.index[1:], [d.index[-1] + pd.Timedelta(days=1)]]); return o.iloc[okno:-1]


def kos(X, sl="n"):
    """Regiony stejným dílem, uvnitř regionu průměr přes dostupné trhy (jeden index na Evropu by dal stejné riziko jako šest)."""
    t = pd.DataFrame({k: x[sl] for k, x in X.items()}); dn = t.index[t.index.dayofweek < 5]; t = t.loc[dn]; ziv = t.ffill(limit=10).notna()
    return pd.DataFrame({g: (t[[k for k in v if k in t]].fillna(0).sum(1) / ziv[[k for k in v if k in t]].sum(1).clip(lower=1)) for g, v in REG.items() if any(k in t for k in v)}).mean(axis=1)


sh = lambda x: float(x.mean() / x.std() * np.sqrt(252)) if x.std() > 0 else 0.0


def alfa(y, x):
    q = pd.concat([y, x], axis=1).dropna(); a, b = q.iloc[:, 0].values, q.iloc[:, 1].values; B = np.c_[np.ones(len(b)), b]; k, *_ = np.linalg.lstsq(B, a, rcond=None); e = a - B @ k; V = np.linalg.inv(B.T @ B); u = B * e[:, None]; S = u.T @ u
    for l in range(1, 6): g = u[l:].T @ u[:-l]; S += (1 - l / 6) * (g + g.T)
    se = np.sqrt((V @ S @ V)[0, 0]); return k[0] * 252, k[1], k[0] / se


def spolu(x, f):
    q = pd.concat([x, f], axis=1).dropna(); a, b = q.iloc[:, 0] / q.iloc[:, 0].std(), q.iloc[:, 1] / q.iloc[:, 1].std(); z = b < 0
    return dict(kor=round(a.corr(b), 2), v_ztratach_sd=round(float(a[z].mean()), 3), t_ztraty=round(float(a[z].mean() / a[z].std() * np.sqrt(z.sum())), 2), sh_S14f=round(sh(b), 2), sh_spolu=round(sh(a + b), 2))


def main(od="1990", do="2018-12-31"):
    D = {k: v[:do] for k, v in pd.read_pickle(sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s33/denni.pkl").items() if k in TRHY}; f = pd.read_csv(K / "vysledky/s32_dny.csv", index_col=0, parse_dates=True)["s14f"][:do]; o = {}
    dr = kos({k: trh(D[k], k, "drz") for k in D}, "n")[od:]
    for kod in VAR + ("drz",):
        X = {k: trh(D[k], k, kod)[od:] for k in D}; b, h, b2 = kos(X), kos(X, "h"), kos({k: trh(D[k], k, kod, 2.0)[od:] for k in D}); jed = {k: round(sh(x.n), 2) for k, x in X.items()}
        a = alfa(b, dr); o[kod] = dict(hrube=round(sh(h), 2), ciste=round(sh(b), 2), n2x=round(sh(b2), 2), do2004=round(sh(b[:"2004"]), 2), od2005=round(sh(b["2005":]), 2), od2011=round(sh(b["2010-12":]), 2), kladnych=f"{sum(v > 0 for v in jed.values())}/{len(jed)}", alfa=round(a[0] * 100, 2), beta=round(a[1], 2), t=round(a[2], 2),
                                       vol=round(b.std() * np.sqrt(252) * 100, 1), cas=round(float(np.mean([(x.p != 0).mean() for x in X.values()])), 2), **spolu(b, f)); o[kod + "_trhy"] = jed
    print(pd.DataFrame({k: v for k, v in o.items() if not k.endswith("_trhy")}).T.to_string()); print(pd.DataFrame({k: v for k, v in o.items() if k.endswith("_trhy")}).T.to_string()); (K / "vysledky/s33_vyvoj_A.json").write_text(json.dumps(o, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
