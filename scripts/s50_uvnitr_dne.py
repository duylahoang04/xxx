"""S50 rodina G: obchody uvnitř dne na akciích bez stopu (docs/vyvoj-s50-plan.md, dodatek 1). python3 scripts/s50_uvnitr_dne.py ADRESAR OD DO"""
import sys, glob, numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import s50_akcie as S


def nacti(adr, od, do):
    d = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"{adr}/d_*.parquet")) if od <= int(f.split("d_")[-1][:4]) <= do]); d["den"] = pd.to_datetime(d.den)
    etf = S.etf_seznam(adr); m = d.groupby("ticker").usd.max(); ok = (set(m[m > 1e7].index) - etf) | {"SPY"}; d = d[d.ticker.isin(ok)]
    return {k: d.pivot_table(index="den", columns="ticker", values=k, aggfunc="last").astype("float32") for k in ("o", "c", "usd", "v5", "v30", "v", "p0935", "p1000", "p1200", "p1530", "p1550", "hi", "lo")}


def pripravy(T):
    spy = {k: T[k]["SPY"] for k in ("o", "c", "p0935", "p1000", "p1200", "p1530", "p1550")}; A = {k: T[k].drop(columns="SPY") for k in T}; u = A["usd"].rolling(60, min_periods=50).median().shift(); c1 = A["c"].ffill(limit=3).shift()
    rk = u.where((c1 > 5) & A["o"].notna() & A["p1000"].notna() & A["p0935"].notna()).rank(axis=1, ascending=False); gap = A["o"] / c1 - 1; ok = gap.abs() < .5   # větší skok = split nebo výjimka, nechat být
    A["rv30"] = A["v30"] / A["v30"].rolling(14, min_periods=10).mean().shift(); A["rv5"] = A["v5"] / A["v5"].rolling(14, min_periods=10).mean().shift(); vol = (A["c"] / A["o"] - 1).rolling(20, min_periods=15).std().shift()
    return dict(A=A, spy=spy, rk=rk.where(ok), gap=gap, vol=vol)


def vahy(D, v, nahod=None):
    A, rk = D["A"], D["rk"]; r30 = A["p1000"] / A["o"] - 1; r5 = A["p0935"] / A["o"] - 1; M = rk <= 1000
    if v in ("G5", "G6"):
        n = 21 if v == "G5" else 60; z = np.log(A["c"] / A["p1000"]).rolling(n, min_periods=int(n * .85)).mean().shift().where(rk <= 500).rank(axis=1, pct=True); w = (z > .9) * 1. - (z <= .1) * 1.; vstup = "p1000"
        return w.div((w != 0).sum(axis=1).clip(lower=20), axis=0), vstup
    if v == "G3": q, sm, vstup = A["rv5"].where(M & (r5 != 0)), np.sign(r5), "p0935"
    elif v == "G4": q, sm, vstup = (r30 / D["vol"]).abs().where(M & (A["rv30"] < 1)), -np.sign(r30), "p1000"
    else: q, sm, vstup = A["rv30"].where(M & (r30 != 0)), np.sign(r30), "p1000"
    if v == "G2": q = q.where(np.sign(D["gap"]) == sm)
    if v in ("G1", "G2", "G3"): q = q.where(q > 1)
    w = sm.where(q.rank(axis=1, ascending=False) <= 20).fillna(0); return w / 20, vstup


def bez(D, v, naklad=3.):
    w, e = vahy(D, v); A, s = D["A"], D["spy"]; y = (A["c"] / A[e] - 1); ys = s["c"] / s[e] - 1; w = w.where(y.notna(), 0); z = -w.sum(axis=1)
    h = (w * y).sum(axis=1) + z * ys; gr = w.abs().sum(axis=1); n = h - 2 * naklad * 1e-4 * gr - 2 * 5e-5 * z.abs(); return pd.DataFrame(dict(h=h, n=n, gr=gr, bp=h / gr.replace(0, np.nan) / 2 * 1e4))


if __name__ == "__main__":
    adr, od, do = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); assert do <= 2018 or "--zamceno" in sys.argv
    D = pripravy(nacti(adr, od, do)); f = pd.read_csv(Path(__file__).resolve().parent.parent / "vysledky/s32_dny.csv", index_col=0, parse_dates=True)["s14f"]; R = {}
    for v in ("G1", "G2", "G3", "G4", "G5", "G6"):
        o = bez(D, v)[str(od + 1):]; o = o[o.gr > 0]; R[v] = o; q = pd.concat([o.n, f], axis=1).dropna(); a, b = "2011", "2012"
        print(f"{v}: hrube {S.sh(o.h):.2f} ciste {S.sh(o.n):.2f} pol {S.sh(o.n[:a]):.2f}/{S.sh(o.n[b:]):.2f} bp/stranu {o.h.sum()/o.gr.sum()/2*1e4:.2f} (od 2012 {o.h[b:].sum()/o.gr[b:].sum()/2*1e4:.2f}) kor {q.corr().iloc[0,1]:.2f}", flush=True)
    pd.to_pickle(R, "/tmp/w/G.pkl")
