"""Deset největších kryptoměn podle toho, co se vědělo tehdy (medián denního obratu za 30 dní, mění se 1. den v měsíci).
Bez pohledu do budoucna: dnešní top 10 jsou vítězové, test jen na nich by výsledky nafoukl.
Vyřazeno: stablecoiny, košové indexy a tokenizované akcie/komodity."""
import numpy as np, pandas as pd
MIMO = {"USDCUSDT", "BUSDUSDT", "BTCDOMUSDT", "DEFIUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT", "FDUSDUSDT", "ALLUSDT", "XAUTUSDT", "PAXGUSDT"}
KOVY = {"XAUUSDT", "XAGUSDT"}
KRYPTO_2026 = set("""SPACE FIGHT BIRB GWEI INX MEGA TRIA ESP AZTEC OPN ROBO KAT MANTRA 龙虾 CFG EDGE BASED PRL CHIP GENIUS OPG AIGENSYN BILL
 PHAROS BTW ZEST ARX CAP GRAM DATAIP GRVT MOONSHOT PONS 牛来 MARSCOIN 哈基米 BSB PREDICT""".split())


def nacti(sl, do=None):
    d = pd.read_parquet(f"{sl}/1d_vse.parquet", columns=["t", "o", "qv", "s"]); f = pd.read_parquet(f"{sl}/funding_vse.parquet")
    if do: d = d[d.t < pd.Timestamp(do, tz="UTC")]
    d = d[(d.qv > 0) & ~d.s.isin(MIMO)]
    O, Q = (d.pivot(index="t", columns="s", values=v) for v in ("o", "qv"))
    f["t"] = pd.to_datetime(f.calc_time, unit="ms", utc=True).dt.floor("D")
    F = f.pivot_table(index="t", columns="s", values="last_funding_rate", aggfunc="sum").reindex(index=O.index, columns=O.columns).fillna(0)
    return O, Q, F


def je_krypto(O):
    """Od 27. 1. 2026 (TSLA) přidává Binance hlavně akcie a ETF: po tom dni jen ručně vypsané kryptoměny. Před ním ven kovy."""
    p = O.apply(lambda x: x.first_valid_index())
    return [s for s in O.columns if (p[s] < pd.Timestamp("2026-01-27", tz="UTC") and s not in KOVY) or s[:-4] in KRYPTO_2026]


def vesmir(O, Q, N=10):
    q = Q.shift(1).rolling(30, min_periods=30).median().where(O.notna() & O.shift(60).notna() )[je_krypto(O)]
    return (q[q.index.day == 1].rank(axis=1, ascending=False) <= N).reindex(q.index, method="ffill").reindex(columns=O.columns).fillna(False).astype(bool)


if __name__ == "__main__":
    import sys
    O, Q, F = nacti(sys.argv[1]); U = vesmir(O, Q); m = U[U.index.day == 2]
    for t, r in m.iloc[::3].iterrows(): print(t.date(), *[s[:-4] for s in r[r].index])
    print("mincí celkem", int(U.any().sum()), "mincoměsíců od 2022", int(m[m.index >= "2022-01-01"].sum().sum()))
