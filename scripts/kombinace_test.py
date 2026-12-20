"""Hromadný test kombinací R × L × T × C × X na BTCUSDT perp 1m (2021-01 .. 2026-11).

Plán testu: knihovna/v6-kombinace.md §5 (předregistrováno). Rysy: scripts/kombinace_data.py -> data/rysy.npz.
Testují se všechny kombinace z knihovna/kombinace.csv se sloupcem data == binance_1m (Deribit a aggTrades zde nejsou).

Spouštěcí pravidla (definice, které zdroj nedává přesně, jsou ODHAD a jsou tu pevně zapsané PŘED výsledky):
- Dotyk úrovně: low <= úroveň <= high. Strana: předchozí close nad úrovní = podpora (fade = long), pod = odpor (fade = short).
- Průraz: close přejde na druhou stranu úrovně.
- T1 divergence: dotyk + nové 30min minimum (maximum) ceny, CVD nad (pod) svým 30min minimem (maximem) do i-1.
- T2 absorpce: do 3 svíček od dotyku svíčka s objemem > 2× průměr 30, rozpětím < 0,5× průměr 30, delta proti fade,
  close na straně fade.
- T3 failed break: průraz a do 3 svíček close zpět na původní straně -> fade.
- T4 průraz potvrzený CVD: průraz a CVD nové 30min extrémum ve směru průrazu -> pokračování.
- T5 taker extrém: do 3 svíček od dotyku z-skóre poměru delta/objem (1440 min) < -2 proti fade, další svíčka obrat.
- T6 likvidace: do 3 svíček od dotyku OI za 5 min klesl o >= 1 % a svíčka obrací ve směru fade.
- T8 (kontrola): samotný dotyk, fade.
- Po signálu na dané úrovni 5 minut nic (aby jeden dotyk nebyl 5 obchodů).

Vstup: limit na close signální svíčky, platí 5 minut, vyplní se jen když cena limit PŘEJDE (long: low < limit).
Výstupy (stop se kontroluje před cílem; na svíčce vyplnění jen stop = konzervativně):
- X1 cíl = VWAP dne, stop = úroveň ∓ 0,25 ATR, max 240 min.  X2 stop 1 ATR, cíl 1,5 ATR, max 240 min.
- X3 časový výstup 60 min, ochranný stop 2 ATR.  X4 stop 1 ATR, po zisku 1 ATR posuvný stop 1 ATR za maximem, max 240 min.
Náklady: vstup maker 0,02 % + 1 bp nepříznivý výběr (Albers 2025); výstup cílem maker 0,02 %;
         výstup stopem/časem taker 0,055 % + 1 bp slippage. Funding se nepočítá (držení max 4 h, ODHAD ±0,3 bp).
Velikost: riziko 0,5 % účtu na obchod (vzdálenost stopu), páka max 2× (HyroTrader: pozice <= 2× zůstatek).
IS = 2021-01-01..2023-12-31 (ladění/výběr), OOS = 2024-01-01..2026-11-30 (jen ověření).
"""
import sys, time, json
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"
OUT = KOREN / "vysledky"; OUT.mkdir(exist_ok=True)
import os
# BEZ_NAKLADU=1 -> hrubý výsledek (jen pro diagnostiku: má nástroj vůbec nějakou hranu před poplatky?)
_K = 0.0 if os.environ.get("BEZ_NAKLADU") == "1" else 1.0
MAKER, TAKER, ADV, SLIP = 0.0002 * _K, 0.00055 * _K, 0.0001 * _K, 0.0001 * _K
NAKLADY = np.array([MAKER, TAKER, ADV, SLIP])
RISK, PAKA = 0.005, 2.0
TSPLIT = np.datetime64("2024-01-01T00:00").astype("datetime64[m]").astype(np.int64)
TRIG = {"T1": 1, "T2": 2, "T3": 3, "T4": 4, "T5": 5, "T6": 6, "T8": 8}
XK = {"X1": 1, "X2": 2, "X3": 3, "X4": 4}


@njit(cache=False)
def udalosti(lvl, trig, o, h, l, c, qv, delta, cvd, avgv30, avgr30, zratio, low30, high30, cmin, cmax, oich):
    n = len(c)
    S = np.empty(n // 2, np.int64); DIR = np.empty(n // 2, np.int8); LV = np.empty(n // 2)
    k = 0; pauza = 0
    for i in range(31, n - 8):
        if i < pauza:
            continue
        lv = lvl[i]
        if np.isnan(lv):
            continue
        pc = c[i - 1]
        if pc == lv:
            continue
        side = 1 if pc > lv else -1
        touch = l[i] <= lv and lv <= h[i]
        brk = (c[i] - lv) * side < 0
        s = -1; d = 0
        if trig == 8:
            if touch:
                s = i; d = side
        elif trig == 1:
            if touch:
                if side == 1 and l[i] <= low30[i] and cvd[i] > cmin[i]:
                    s = i; d = 1
                elif side == -1 and h[i] >= high30[i] and cvd[i] < cmax[i]:
                    s = i; d = -1
        elif trig == 2:
            if touch:
                for j in range(i, i + 3):
                    rg = h[j] - l[j]
                    if qv[j] > 2 * avgv30[j] and rg < 0.5 * avgr30[j] and delta[j] * side < 0 and (c[j] - lv) * side >= 0:
                        s = j; d = side
                        break
        elif trig == 3:
            if brk:
                for j in range(i + 1, i + 4):
                    if (c[j] - lv) * side > 0:
                        s = j; d = side
                        break
        elif trig == 4:
            if brk:
                if side == 1 and cvd[i] < cmin[i]:
                    s = i; d = -1
                elif side == -1 and cvd[i] > cmax[i]:
                    s = i; d = 1
        elif trig == 5:
            if touch:
                for j in range(i, i + 3):
                    if zratio[j] * side < -2 and (c[j + 1] - o[j + 1]) * side > 0:
                        s = j + 1; d = side
                        break
        elif trig == 6:
            if touch:
                for j in range(i, i + 3):
                    m = 0.0
                    for q in range(j - 4, j + 1):
                        if oich[q] < m:
                            m = oich[q]
                    if m <= -0.01 and (c[j] - o[j]) * side > 0:
                        s = j; d = side
                        break
        if s >= 0:
            S[k] = s; DIR[k] = d; LV[k] = lv; k += 1
            pauza = s + 5
    return S[:k], DIR[:k], LV[:k]


@njit(cache=False)
def simuluj(S, DIR, LV, xk, o, h, l, c, vwap, atr, naklady=None):
    """naklady = (maker, taker, nepříznivý výběr, slippage); předává se jako argument, ne globální konstanta
    (numba by jinak globální hodnoty zapekla do cache).
    Vrátí: f (bar vyplnění, -1 = nevyplněno/neplatné), e (bar výstupu), net, stopfrac, typ (1 cíl, 2 stop, 3 čas)."""
    m = len(S); n = len(c)
    F = np.full(m, -1, np.int64); E = np.zeros(m, np.int64); NET = np.zeros(m); SF = np.zeros(m); TY = np.zeros(m, np.int8)
    for k in range(m):
        s = S[k]; d = DIR[k]; A = atr[s]
        if np.isnan(A) or A <= 0:
            continue
        lim = c[s]; f = -1
        for b in range(s + 1, min(s + 6, n)):
            if (d == 1 and l[b] < lim) or (d == -1 and h[b] > lim):
                f = b
                break
        if f < 0:
            continue
        P = lim
        tgt = np.nan
        if xk == 1:
            tgt = vwap[s]; stop = LV[k] - d * 0.25 * A; mx = 240
            if (tgt - P) * d <= 0 or (P - stop) * d <= 0:
                continue
        elif xk == 2:
            stop = P - d * A; tgt = P + d * 1.5 * A; mx = 240
        elif xk == 3:
            stop = P - d * 2 * A; mx = 60
        else:
            stop = P - d * A; mx = 240
        sf = abs(P - stop) / P
        best = P; vyst = 0.0; ty = 0; e = -1
        konec = min(f + mx, n - 1)
        for b in range(f, konec + 1):
            if (d == 1 and l[b] <= stop) or (d == -1 and h[b] >= stop):
                vyst = min(stop, o[b]) if d == 1 else max(stop, o[b])
                if b == f:
                    vyst = stop
                ty = 2; e = b
                break
            if b > f and not np.isnan(tgt):
                if (d == 1 and h[b] > tgt) or (d == -1 and l[b] < tgt):
                    vyst = tgt; ty = 1; e = b
                    break
            if b == konec:
                vyst = c[b]; ty = 3; e = b
                break
            if xk == 4:
                if d == 1:
                    best = max(best, h[b])
                    if best - P >= A:
                        stop = max(stop, best - A)
                else:
                    best = min(best, l[b])
                    if P - best >= A:
                        stop = min(stop, best + A)
        hrube = d * (vyst / P - 1)
        naklad = naklady[0] + naklady[2] + (naklady[0] if ty == 1 else naklady[1] + naklady[3])
        F[k] = f; E[k] = e; NET[k] = hrube - naklad; SF[k] = sf; TY[k] = ty
    return F, E, NET, SF, TY


@njit(cache=False)
def hladove(S, F, E, maska):
    """Jedna pozice najednou: vezme signál, jen když je vyplněný a předchozí obchod skončil."""
    vyb = np.empty(len(S), np.int64); k = 0; posl = -1
    for i in range(len(S)):
        if F[i] < 0 or not maska[S[i]]:
            continue
        if F[i] <= posl:
            continue
        vyb[k] = i; k += 1; posl = E[i]
    return vyb[:k]


def metriky(net, sf, den_exit, dny_vsech):
    n = len(net)
    if n == 0:
        return dict(n=0)
    req = np.minimum(RISK / np.maximum(sf, 1e-6), PAKA) * net
    win = (net > 0).mean()
    z = 1.96
    wl = (win + z * z / (2 * n) - z * np.sqrt(win * (1 - win) / n + z * z / (4 * n * n))) / (1 + z * z / n)
    dd = np.bincount(np.clip(den_exit, 0, dny_vsech - 1), weights=req, minlength=dny_vsech)
    sh = dd.mean() / dd.std() * np.sqrt(365) if dd.std() > 0 else 0.0
    eq = np.cumsum(req)
    mdd = (np.maximum.accumulate(np.r_[0, eq])[1:] - eq).max()
    gp = net[net > 0].sum(); gl = -net[net < 0].sum()
    return dict(n=n, win=win, wilson_lb=wl, bps=net.mean() * 1e4, pf=gp / gl if gl > 0 else np.inf,
                sharpe=sh, ret_rok=dd.mean() * 365, maxdd=mdd, ret_dd=dd.mean() * 365 / mdd if mdd > 0 else np.nan)


def main():
    t0 = time.time()
    z = dict(np.load(D / "rysy.npz"))
    o, h, l, c = z["o"], z["h"], z["l"], z["c"]
    t = z["t"]
    den_utc = ((t - t[0]) // 1440).astype(np.int64)
    split_bar = int(np.searchsorted(t, TSPLIT))
    n_is_dny = int(den_utc[split_bar]); n_oos_dny = int(den_utc[-1]) + 1 - n_is_dny
    komb = pd.read_csv(KOREN / "knihovna" / "kombinace.csv")
    komb = komb[komb["data"] == "binance_1m"].reset_index(drop=True)
    vysl = []
    obchody = {}
    for (L, T), sk in komb.groupby(["uroven", "spoust"]):
        lvls = [z[k] for k in sorted(z) if k.startswith(L + "_")]
        ev = []
        for lv in lvls:
            ev.append(udalosti(lv, TRIG[T], o, h, l, c, z["qv"], z["delta"], z["cvd"], z["avgv30"], z["avgr30"],
                               z["zratio"], z["low30"], z["high30"], z["cvdmin30p"], z["cvdmax30p"], z["oichg5"]))
        S = np.concatenate([e[0] for e in ev]); DIR = np.concatenate([e[1] for e in ev]); LV = np.concatenate([e[2] for e in ev])
        poradi = np.argsort(S, kind="stable"); S, DIR, LV = S[poradi], DIR[poradi], LV[poradi]
        sims = {}
        for X in sk["vystup"].unique():
            sims[X] = simuluj(S, DIR, LV, XK[X], o, h, l, c, z["vwap"], z["atr5"], NAKLADY)
        for _, r in sk.iterrows():
            maska = z[r["rezim"]] & z[r["cas"]]
            F, E, NET, SF, TY = sims[r["vystup"]]
            vyb = hladove(S, F, E, maska)
            row = dict(id=r["id"], rezim=r["rezim"], uroven=L, spoust=T, smer=r["smer"], cas=r["cas"], vystup=r["vystup"],
                       signalu=int(maska[S].sum()))
            je_is = F[vyb] < split_bar
            for nm, sel, nd, off in (("is", vyb[je_is], n_is_dny, 0), ("oos", vyb[~je_is], n_oos_dny, n_is_dny)):
                m = metriky(NET[sel], SF[sel], den_utc[E[sel]] - off, nd)
                for k2, v in m.items():
                    row[f"{nm}_{k2}"] = v
            vysl.append(row)
            obchody[r["id"]] = vyb
        print(L, T, "událostí", len(S), "kombinací", len(sk), f"{time.time() - t0:.0f} s", flush=True)
    df = pd.DataFrame(vysl)
    df.to_csv(OUT / ("kombinace_hrube.csv" if _K == 0 else "kombinace_vysledky.csv"), index=False)
    print("hotovo", len(df), "kombinací", f"{time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
