"""Zopakování TikToku @williamgiskegjerde0 (22. 12. 2026): 10 slavných signálů, 15min BTC od 2020, „měl pravdu?“ po 2 hodinách.
Vstup na zavření signální svíčky, výstup o h svíček později. Vrací počet, úspěšnost a hrubý průměr v bp.
python scripts/krypto_10_signalu.py <složka s 5m_*.parquet>"""
import sys
from pathlib import Path
import numba as nb, numpy as np, pandas as pd

JM = ["HaS", "ZlatyKriz", "Dvojvrchol", "MACD", "Fibonacci", "FVG", "Sweep", "SR", "RSI", "Bollinger"]
AUTOR = dict(HaS=(41.9, 1223), ZlatyKriz=(44.8, 1542), Dvojvrchol=(47.0, 3950), MACD=(49.2, 18924), Fibonacci=(50.9, 10302),
             FVG=(51.9, 42642), Sweep=(53.2, 4972), SR=(54.7, 2258), RSI=(55.3, 5980), Bollinger=(56.2, 14697))


def svicky(df, m):
    """Převzorkuje 5min (nebo 1min) svíčky na m minut."""
    g = df.set_index("t").resample(f"{m}min", label="left", closed="left")
    return g.agg({"o": "first", "h": "max", "l": "min", "c": "last"}).dropna().reset_index()


@nb.njit
def _tvary(o, h, l, c, k):
    """Pivoty = lokální extrém ±k svíček, znám až k svíček poté (bez pohledu do budoucna). HaS, dvojvrchol/dno, Fibonacci 61,8 %."""
    n = len(c); hs = np.zeros(n); dv = np.zeros(n); fi = np.zeros(n)
    pt = np.zeros(6); pp = np.zeros(6); pi = np.zeros(6, np.int64); m = 0  # poslední střídavé pivoty
    a_hs = 0; n_hs = 0.0; a_dv = 0; n_dv = 0.0; a_f = 0; lf = 0.0; xf = 0.0; d0 = 0
    for i in range(2 * k, n):
        j = i - k; typ = 0
        if h[j] == h[j - k:i + 1].max(): typ = 1; p = h[j]
        elif l[j] == l[j - k:i + 1].min(): typ = -1; p = l[j]
        if typ:
            if m and pt[5] == typ:
                if (p - pp[5]) * typ > 0: pp[5] = p; pi[5] = j
                else: typ = 0
            else:
                pt[:-1] = pt[1:].copy(); pp[:-1] = pp[1:].copy(); pi[:-1] = pi[1:].copy(); pt[5] = typ; pp[5] = p; pi[5] = j; m += 1
            if typ and m >= 6:
                s = pt[5]; vys = abs(pp[4] - pp[5])  # s=1: poslední pivot vrchol
                if vys > 0 and abs(pp[5] - pp[3]) < 0.15 * vys: a_dv = int(-s); n_dv = pp[4]; d0 = i
                hl = (pp[3] - (pp[2] + pp[4]) / 2) * s
                if hl > 0 and (pp[3] - pp[1]) * s > 0.15 * hl and (pp[3] - pp[5]) * s > 0.15 * hl and abs(pp[5] - pp[1]) < 0.3 * hl and abs(pp[2] - pp[4]) < 0.3 * hl:
                    a_hs = int(-s); n_hs = pp[4]; d0 = i
                a_f = int(s); lf = pp[5] - 0.618 * (pp[5] - pp[4]); xf = pp[4]
        if a_hs and (c[i] - n_hs) * a_hs > 0: hs[i] = a_hs; a_hs = 0
        if a_dv and (c[i] - n_dv) * a_dv > 0: dv[i] = a_dv; a_dv = 0
        if i - d0 > 60: a_hs = 0; a_dv = 0
        if a_f and ((l[i] <= lf) if a_f == 1 else (h[i] >= lf)): fi[i] = a_f; a_f = 0
    return hs, dv, fi


@nb.njit
def _fvg(h, l, c, zivot):
    n = len(c); s = np.zeros(n); zo = np.zeros((400, 3)); kz = 0  # zóny: hrana, směr, čas
    for i in range(2, n):
        w = 0
        for q in range(kz):
            hr, d, t0 = zo[q]
            if (l[i] <= hr) if d == 1 else (h[i] >= hr): s[i] = d; continue
            if i - t0 > zivot: continue
            zo[w] = zo[q]; w += 1
        kz = w
        if kz < 399:
            if l[i] > h[i - 2]: zo[kz] = np.array([l[i], 1.0, float(i)]); kz += 1
            elif h[i] < l[i - 2]: zo[kz] = np.array([h[i], -1.0, float(i)]); kz += 1
    return s


def signaly(d, k=4):
    c, h, l = d.c, d.h, d.l; S = {}
    S["HaS"], S["Dvojvrchol"], S["Fibonacci"] = _tvary(d.o.values, h.values, l.values, c.values, k)
    kr = lambda x: np.where((x > 0) & (x.shift() <= 0), 1, np.where((x < 0) & (x.shift() >= 0), -1, 0))
    S["ZlatyKriz"] = kr(c.rolling(50).mean() - c.rolling(200).mean())
    mac = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    S["MACD"] = kr(mac - mac.ewm(span=9, adjust=False).mean())
    S["FVG"] = _fvg(h.values, l.values, c.values, 96)
    den = d.t.dt.floor("D"); g = d.groupby(den)
    ph = den.map(g.h.max().shift()); pl = den.map(g.l.min().shift())
    S["Sweep"] = np.where((l < pl) & (c > pl), 1, np.where((h > ph) & (c < ph), -1, 0))
    dl = (l <= pl); dh = (h >= ph)
    S["SR"] = np.where(dl & (dl.groupby(den).cumsum() == 1), 1, np.where(dh & (dh.groupby(den).cumsum() == 1), -1, 0))
    dc = c.diff(); up = dc.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); dn = (-dc.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    r = 100 - 100 / (1 + up / dn)
    S["RSI"] = np.where((r < 30) & (r.shift() >= 30), 1, np.where((r > 70) & (r.shift() <= 70), -1, 0))
    m = c.rolling(20).mean(); sd = c.rolling(20).std(ddof=0); z = (c - m) / sd
    S["Bollinger"] = np.where((z < -2) & (z.shift() >= -2), 1, np.where((z > 2) & (z.shift() <= 2), -1, 0))
    return {j: np.asarray(S[j], float) for j in JM}


def vysledek(d, s, h, m):
    """h svíček po m minutách; výnosy přes díru v datech (konec seance) se vyhodí."""
    f = np.log(d.c.shift(-h) / d.c).values; ok = ((d.t.shift(-h) - d.t).dt.total_seconds().values == h * m * 60) & (s != 0)
    x = (f * s)[ok]
    return len(x), 100 * (x > 0).mean(), 1e4 * x.mean(), x.mean() / x.std() * np.sqrt(len(x))


if __name__ == "__main__":
    K = Path(sys.argv[1]); d5 = pd.read_parquet(K / "5m_BTC.parquet"); d = svicky(d5, 15); S = signaly(d)
    print("svíček", len(d)); print(f"{'signál':11s} {'autor %':>8s} {'my %':>6s} {'autor n':>8s} {'my n':>7s} {'hrubě bp':>8s} {'t':>6s}")
    for j in JM:
        n, w, b, t = vysledek(d, S[j], 8, 15); print(f"{j:11s} {AUTOR[j][0]:8.1f} {w:6.1f} {AUTOR[j][1]:8d} {n:7d} {b:8.2f} {t:6.1f}")
    r = []
    for m in (5, 15, 60, 240):
        d = svicky(d5, m); S = signaly(d)
        for h in (1, 2, 4, 8, 16, 32):
            for j in JM: r.append((m, h, j, *vysledek(d, S[j], h, m)))
    r = pd.DataFrame(r, columns="m h sig n win bp t".split()); print("240 verzí: nejlepší úspěšnost", r.sort_values("win").tail(5).to_string()); print("nejlepší hrubě bp\n", r[r.n > 200].sort_values("bp").tail(8).to_string())
    print("verzí s hrubým průměrem nad 10 bp (poplatek autora):", (r.bp > 10).sum(), " z toho t>3:", ((r.bp > 10) & (r.t > 3)).sum())
