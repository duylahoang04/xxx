"""S50 rodina I: šíře akcií jako signál pro index uvnitř dne (dodatek 3). python3 scripts/s50_i.py PRIPRAVA.pkl ADRESAR"""
import sys, glob, numpy as np, pandas as pd, warnings; from pathlib import Path
warnings.filterwarnings("ignore"); K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); import s50_akcie as S
D = pd.read_pickle(sys.argv[1]); A, rk = D["A"], D["rk"] <= 500; dn = A["c"].index
E = pd.concat([pd.read_parquet(x, columns=["ticker", "den", "c", "p1000", "p1200", "p1530"], filters=[("ticker", "in", ["SPY", "QQQ", "QQQQ"])]) for x in sorted(glob.glob(sys.argv[2] + "/d_*.parquet")) if int(x.split("d_")[-1][:4]) <= dn[-1].year]); E["den"] = pd.to_datetime(E.den); E["ticker"] = E.ticker.replace("QQQQ", "QQQ")
E = {k: E.pivot_table(index="den", columns="ticker", values=k).reindex(dn) for k in ("c", "p1000", "p1200", "p1530")}; c1 = A["c"].ffill(limit=3).shift(); f = pd.read_csv(K / "vysledky/s32_dny.csv", index_col=0, parse_dates=True)["s14f"]
nz = lambda x: x / x.rolling(250, min_periods=120).std().shift()


def B(k): return np.sign(A[k] / c1 - 1).where(rk).mean(axis=1)


def var(v, t):
    ec = E["c"][t]; i = lambda k: E[k][t] / ec.shift() - 1
    if v == "I1": return nz(B("p1000")).clip(-2, 2), "p1000"
    if v == "I2": return nz(B("p1530")).clip(-2, 2), "p1530"
    if v == "I3": return (nz(B("p1000")) - nz(i("p1000"))).clip(-2, 2), "p1000"
    b = B("p1200"); return np.sign(i("p1200")) * (b.abs() > b.abs().rolling(250, min_periods=120).quantile(2 / 3).shift()), "p1200"


for v in ("I1", "I2", "I3", "I4"):
    R = []
    for t in ("SPY", "QQQ"):
        w, e = var(v, t); y = E["c"][t] / E[e][t] - 1; y = y.where(y.abs() < .2); s = y.rolling(60, min_periods=40).std().shift(); w = (w * .01 / s).fillna(0); R.append(pd.DataFrame(dict(h=w * y.fillna(0), n=w * y.fillna(0) - w.abs() * 1e-4))["2005":])
    m = (R[0] + R[1]) / 2; q = pd.concat([m.n, f], axis=1).dropna(); k = q / q.std()
    print(f"{v}: SPY {S.sh(R[0].h):.2f}/{S.sh(R[0].n):.2f} QQQ {S.sh(R[1].h):.2f}/{S.sh(R[1].n):.2f} prumer ciste {S.sh(m.n):.2f} pol {S.sh(m.n[:'2011']):.2f}/{S.sh(m.n['2012':]):.2f} kor {q.corr().iloc[0,1]:.2f} S14f {S.sh(k.iloc[:,1]):.2f} spolu {S.sh(k.iloc[:,1]+k.iloc[:,0]/2):.2f}", flush=True)
