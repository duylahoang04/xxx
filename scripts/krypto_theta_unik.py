"""Může být 58,7 % (a 71,8 % na nejjistější desetině) hodinových tipů na BTC pravda? Kontrola AI „Theta“ z TikToku.
Tři stejně velké modely (LightGBM), test BTC 4–10/2023 (vývojová zóna, zamčený rok zůstává zavřený):
 A poctivě: trénink všech mincí jen do 3/2023
 B únik přes mince: v tréninku jsou navíc ostatní mince i z testovacího období (BTC ne)
 C hrubý únik: do vstupů se dostane 15 minut budoucnosti
python scripts/krypto_theta_unik.py <složka>"""
import sys
from pathlib import Path
import lightgbm as lgb, numpy as np, pandas as pd

M = "BTC ETH BNB XRP SOL TRX ZEC DOGE XMR".split(); H = 12  # 1 hodina = 12 × 5 min
OD, DO = pd.Timestamp("2023-04-01", tz="UTC"), pd.Timestamp("2023-10-08", tz="UTC")


def rysy(d):
    c = np.log(d.c); r = c.diff(); v = np.log1p(d.qv); sg = r.rolling(288).std() + 1e-6; X = {}
    for k in (1, 2, 3, 4, 6, 9, 12, 18, 24, 36, 48, 72, 96, 144, 288): X[f"r{k}"] = (c - c.shift(k)) / (sg * np.sqrt(k))
    for k in (1, 3, 12, 48): X[f"v{k}"] = v.rolling(k).mean() - v.rolling(288).mean(); X[f"i{k}"] = (d.tbq.rolling(k).sum() / d.qv.rolling(k).sum()) - .5
    for k in (12, 48, 288): X[f"p{k}"] = (d.c - d.l.rolling(k).min()) / (d.h.rolling(k).max() - d.l.rolling(k).min() + 1e-9); X[f"s{k}"] = np.log(r.rolling(k).std() / sg)
    X = pd.DataFrame(X).astype("float32"); X["fut"] = ((c.shift(-3) - c) / sg).astype("float32"); X["y"] = c.shift(-H) - c; X["t"] = d.t
    return X.iloc[300:-H].dropna()


D = {m: rysy(pd.read_parquet(Path(sys.argv[1]) / f"5m_{m}.parquet", filters=[("t", "<", pd.Timestamp("2024-01-01", tz="UTC"))])) for m in M}
te = D["BTC"].query("@OD <= t < @DO"); te = te[te.t.dt.minute == 0]
pred = pd.concat([x[(x.t < OD - pd.Timedelta("1D")) & (x.t >= "2021-01-01")].iloc[::6] for x in D.values()])
unik = pd.concat([x.query("@OD <= t < @DO") for m, x in D.items() if m != "BTC"])
zakl = [k for k in te.columns if k not in ("y", "t", "fut")]
P = dict(objective="binary", num_leaves=1023, min_data_in_leaf=20, learning_rate=.1, feature_fraction=.6, bagging_fraction=.8, bagging_freq=1, num_threads=4, verbose=-1)
for jm, tr, f, p, n in (("A poctivě", pred, zakl, {**P, "num_leaves": 31, "min_data_in_leaf": 2000, "learning_rate": .03}, 200), ("A poctivě, velký", pred, zakl, P, 150),
                        ("B únik přes mince", pd.concat([pred, unik]), zakl, P, 150), ("C 15 min budoucnosti", pred, zakl + ["fut"], {**P, "num_leaves": 31, "min_data_in_leaf": 2000}, 80)):
    q = lgb.train(p, lgb.Dataset(tr[f], (tr.y > 0).astype(int)), n).predict(te[f]); s = np.sign(q - .5); ok = s * te.y.values > 0
    j = np.abs(q - .5); top = j >= np.quantile(j, .9); z = (s * te.y.values)[top]
    print(f"{jm:22s} vše {100*ok.mean():.1f} %  nejjistější desetina {100*ok[top].mean():.1f} %  hrubě {1e4*z.mean():.1f} bp/obchod, součet {100*z.sum():.0f} %  (n {len(te)}, {top.sum()})", flush=True)
