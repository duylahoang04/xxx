"""S50 rodina H: návrat pohybu bez objemu, očištěno o trh (docs/vyvoj-s50-plan.md, dodatek 2). python3 scripts/s50_h.py PRIPRAVA.pkl"""
import sys, numpy as np, pandas as pd, warnings; from pathlib import Path
warnings.filterwarnings("ignore"); K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts")); import s50_akcie as S
D = pd.read_pickle(sys.argv[1]); A, s, rk = D["A"], D["spy"], D["rk"]; P12 = D.get("p12"); r30 = A["p1000"] / A["o"] - 1; m30 = s["p1000"] / s["o"] - 1
rd = A["c"] / A["o"] - 1; rd = rd.where(rd.abs() < .5); md = s["c"] / s["o"] - 1; beta = rd.rolling(60, min_periods=40).cov(md).div(md.rolling(60, min_periods=40).var(), axis=0).shift().clip(0, 3)
z = (r30 - beta.mul(m30, axis=0)) / D["vol"]; y = A["c"] / A["p1000"] - 1; y = y.where(y.abs() < .5); ys = s["c"] / s["p1000"] - 1
f = pd.read_csv(K / "vysledky/s32_dny.csv", index_col=0, parse_dates=True)["s14f"]


def bez(U, k, prah=0, nak=3., rvmax=1., y=y, ys=ys, z=z):
    q = z.abs().where((rk <= U) & (A["rv30"] < rvmax) & (z.abs() > prah) & y.notna()); w = (-np.sign(z)).where(q.rank(axis=1, ascending=False) <= k).fillna(0) / k; h0 = -(w * beta).sum(axis=1)
    h = (w * y).sum(axis=1) + h0 * ys; gr = w.abs().sum(axis=1); o = pd.DataFrame(dict(h=h, n=h - 2e-4 * nak * gr - 1e-4 * h0.abs(), gr=gr))[60:]; return o


def tisk(v, o):
    q = pd.concat([o.n, f], axis=1).dropna(); a, b = "2011", "2012"
    print(f"{v}: hrube {S.sh(o.h):.2f} (od 2012 {S.sh(o.h[b:]):.2f}) ciste {S.sh(o.n):.2f} pol {S.sh(o.n[:a]):.2f}/{S.sh(o.n[b:]):.2f} bp/stranu {o.h.sum()/o.gr.sum()/2*1e4:.2f} (od 2012 {o.h[b:].sum()/o.gr[b:].sum()/2*1e4:.2f}) gross {o.gr.mean():.2f} kor {q.corr().iloc[0,1]:.2f}", flush=True)


if __name__ == "__main__":
    tisk("H1", bez(200, 10, nak=2)); tisk("H2", bez(60, 6, nak=2)); tisk("H3", bez(1000, 20)); y12 = (A["p1200"] / A["p1000"] - 1); y12 = y12.where(y12.abs() < .5); tisk("H4", bez(1000, 20, y=y12, ys=s["p1200"] / s["p1000"] - 1)); tisk("H5", bez(1000, 20, prah=2))
