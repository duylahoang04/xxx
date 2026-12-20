"""Test S8: vítěz S6 (MA50 long+short, stop 2×ATR20, Duyovo riziko) BEZE ZMĚNY na NQ 2010–11/2026.
Předregistrace docs/strategie-s8-prereg.md (commit 07b76a3).

Implementační upřesnění (zapsaná PŘED výsledky):
- Seance = (čas NY + 6 h).date, jen po–pá. Seance začíná první minutou s obchodem po 18:00 NY.
- Náklad strany = 1,5 ticku / c_raw (podíl z notional), stop + 2 ticky. Přirážka financování = 2,5 % / 252 z notional
  za každou seanci, ve které je pozice otevřená na jejím začátku nebo se otevře (strhává se z hotovosti).
- Denní výnos = skutečný procentní výnos equity (oprava proti S6, kde byl rozdíl normované equity; vliv < 5 % Sharpe).
- Sharpe = průměr / sm. odchylka denních výnosů × √252 (seance).
"""
import json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
TICK = 0.25; TICKY_STRANA = 1.5; TICKY_STOP = 2.0; PRIRAZKA = 0.025
rng = np.random.default_rng(808)


@njit(cache=False)
def simuluj(o, h, l, c, craw, dstart, n_dni, le, lx, se, sx, atr, k, riz0, prirazka, ticky_strana, ticky_stop, tick):
    eq = 1.0
    eq_close = np.zeros(n_dni); eq_min = np.zeros(n_dni); zavreno = np.zeros(n_dni, np.bool_); v_poz = np.zeros(n_dni, np.bool_)
    tr_pnl = np.zeros(5000); tr_dny = np.zeros(5000, np.int64); nt = 0
    pos = 0; qty = 0.0; P = 0.0; st = 0.0; eq_vstup = 0.0; cash = 0.0
    riziko = riz0; ztraty = 0; blok_den = -1
    nmin = len(c)
    for d in range(n_dni):
        s = dstart[d]; e = dstart[d + 1] if d + 1 < n_dni else nmin
        eq_den0 = eq
        if d >= 1:
            p = d - 1
            if pos != 0:
                ven = (pos == 1 and (lx[p] or se[p])) or (pos == -1 and (sx[p] or le[p]))
                if ven:
                    vyst = o[s]
                    nak = ticky_strana * tick / craw[s]
                    eq = cash + qty * pos * (vyst - P) - qty * vyst * nak
                    tr_pnl[nt] = eq / eq_vstup - 1; tr_dny[nt] = d; nt += 1
                    zavreno[d] = True
                    if eq < eq_vstup:
                        ztraty += 1; riziko = riz0 / 2
                        if ztraty >= 2:
                            blok_den = d
                    else:
                        ztraty = 0; riziko = riz0
                    pos = 0
            if pos == 0 and d != blok_den and atr[p] > 0:
                smer = 0
                if le[p]:
                    smer = 1
                elif se[p]:
                    smer = -1
                if smer != 0:
                    P = o[s]
                    st = P - smer * k * atr[p]
                    sf = k * atr[p] / P
                    notional = min(eq * riziko / sf, 2.0 * eq)
                    qty = notional / P
                    eq_vstup = eq
                    cash = eq - notional * (ticky_strana * tick / craw[s])
                    eq = cash
                    pos = smer
        if pos != 0:
            cash -= qty * o[s] * prirazka / 252.0
            eq = cash + qty * pos * (o[s] - P)
        mn = eq
        for m in range(s, e):
            if pos == 0:
                break
            v_poz[d] = True
            zasah = (pos == 1 and l[m] <= st) or (pos == -1 and h[m] >= st)
            if zasah:
                vyst = min(st, o[m]) if pos == 1 else max(st, o[m])
                nak = (ticky_strana + ticky_stop) * tick / craw[m]
                eq = cash + qty * pos * (vyst - P) - qty * vyst * nak
                if eq < mn:
                    mn = eq
                tr_pnl[nt] = eq / eq_vstup - 1; tr_dny[nt] = d; nt += 1
                zavreno[d] = True
                if eq < eq_vstup:
                    ztraty += 1; riziko = riz0 / 2
                else:
                    ztraty = 0; riziko = riz0
                pos = 0
                break
            nejhorsi = l[m] if pos == 1 else h[m]
            x = cash + qty * pos * (nejhorsi - P)
            if x < mn:
                mn = x
        if pos != 0:
            eq = cash + qty * pos * (c[e - 1] - P)
        eq_close[d] = eq
        eq_min[d] = min(mn, eq, eq_den0)
    return eq_close, eq_min, zavreno, v_poz, tr_pnl[:nt], tr_dny[:nt]


@njit(cache=False)
def mc_ftmo(r, rmin, akt, paths, blok, okno, seed):
    """FTMO 2-Step: fáze 1 +10 %, fáze 2 +5 % (nový účet), okno = seance na obě fáze dohromady."""
    np.random.seed(seed)
    nd = len(r); ok = 0; f1 = 0; maxz = 0
    for p in range(paths):
        den = 0; prosel = False; konec = False
        for faze in range(2):
            cil = 1.10 if faze == 0 else 1.05
            E = 1.0; obch = 0; hotovo = False
            while den < okno and not hotovo and not konec:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    mn = E * (1 + rmin[i])
                    if mn <= E - 0.05:
                        konec = True; break
                    if mn <= 0.90:
                        konec = True; maxz += 1; break
                    E = E * (1 + r[i])
                    if akt[i]:
                        obch += 1
                    den += 1
                    if E >= cil and obch >= 4:
                        hotovo = True; break
                    if den >= okno:
                        break
            if not hotovo:
                break
            if faze == 0:
                f1 += 1
            else:
                prosel = True
        if prosel:
            ok += 1
    return ok / paths, f1 / paths, maxz / paths


def priprav():
    m = pd.read_parquet(K / "data" / "nq_1m_adj.parquet")
    ny = m.index.tz_convert("America/New_York")
    seance = (ny + pd.Timedelta(hours=6)).normalize().tz_localize(None)
    sd = pd.DatetimeIndex(seance)
    keep = sd.dayofweek < 5
    m = m[keep]; sd = sd[keep]
    kod = sd.values.astype("datetime64[D]").astype(np.int64)
    zmena = np.r_[True, kod[1:] != kod[:-1]]
    dstart = np.flatnonzero(zmena).astype(np.int64)
    dny = pd.DatetimeIndex(sd[dstart])
    o, h, l, c, cr = (m[x].values.astype(np.float64) for x in ("o", "h", "l", "c", "c_raw"))
    ends = np.r_[dstart[1:], len(c)]
    den = pd.DataFrame({"o": o[dstart], "h": np.maximum.reduceat(h, dstart), "l": np.minimum.reduceat(l, dstart),
                        "c": c[ends - 1]}, index=dny)
    cc = den.c
    trr = np.maximum(den.h - den.l, np.maximum((den.h - cc.shift()).abs(), (den.l - cc.shift()).abs()))
    atr = trr.rolling(20).mean().fillna(0).values
    ma = cc.rolling(50).mean()
    nad = (cc > ma).values; pod = (cc < ma).values
    return dict(m=(o, h, l, c, cr), dstart=dstart, den=den, atr=atr, sig=(nad, pod, pod, nad))


def beh(dd, riz=0.01, prirazka=PRIRAZKA, posun=0):
    le, lx, se, sx = dd["sig"]
    if posun:
        le, lx, se, sx = (np.roll(a, posun) for a in (le, lx, se, sx))
    o, h, l, c, cr = dd["m"]
    return simuluj(o, h, l, c, cr, dd["dstart"], len(dd["den"]), le, lx, se, sx, dd["atr"], 2.0, riz, prirazka,
                   TICKY_STRANA, TICKY_STOP, TICK)


def denni(eqc, eqm, mask):
    idx = np.flatnonzero(mask); a, b = idx[0], idx[-1]
    prev = np.r_[eqc[a - 1] if a > 0 else 1.0, eqc[a:b]]
    r = eqc[a:b + 1] / prev - 1
    rmin = eqm[a:b + 1] / prev - 1
    return r, rmin


def metriky(eqc, eqm, pnl, tdn, mask):
    r, rmin = denni(eqc, eqm, mask)
    idx = np.flatnonzero(mask); a, b = idx[0], idx[-1]
    eq = np.cumprod(1 + r); eqmn = np.r_[1.0, eq[:-1]] * (1 + rmin)
    peak = np.maximum.accumulate(np.r_[1.0, eq])[:-1]
    mdd = float(np.max(1 - np.minimum(eqmn, eq) / peak))
    roky = len(r) / 252
    sel = (tdn >= a) & (tdn <= b); tp = pnl[sel]
    gp = tp[tp > 0].sum(); gl = -tp[tp < 0].sum()
    return dict(obchodu=int(sel.sum()), win=float((tp > 0).mean() * 100) if len(tp) else float("nan"),
                prumer_obchod=float(tp.mean() * 100) if len(tp) else float("nan"),
                cagr=float((eq[-1] ** (1 / roky) - 1) * 100), sharpe=float(r.mean() / r.std() * math.sqrt(252)),
                maxdd=mdd * 100, pf=float(gp / gl) if gl > 0 else float("inf"), nejhorsi_den=float(rmin.min() * 100))


def dsr(r, sr_var, N):
    T = len(r); sr = r.mean() / r.std()
    g3 = stats.skew(r); g4 = stats.kurtosis(r, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    return float(stats.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr)))


def main():
    dd = priprav()
    ix = dd["den"].index
    print("seancí", len(ix), ix[0], ix[-1], flush=True)
    obd = {"celé 2010-08..2026-11": ix >= "2010-08-20", "1. polovina 2010-2017": (ix >= "2010-08-20") & (ix < "2018-01-01"),
           "2. polovina 2018-2026": ix >= "2018-01-01"}
    souhrn = {}; radky = []
    for nazev, prir in (("CFD s přirážkou 2,5 %", PRIRAZKA), ("futures bez přirážky", 0.0)):
        out = beh(dd, 0.01, prir)
        for po, mk in obd.items():
            mt = metriky(out[0], out[1], out[4], out[5], mk); mt.update(varianta=nazev, obdobi=po); radky.append(mt)
    # benchmark: buy and hold se stejnou průměrnou pákou (bez nákladů, jen informace)
    hlav = beh(dd, 0.01, PRIRAZKA)
    mk = obd["celé 2010-08..2026-11"]
    r, rmin = denni(hlav[0], hlav[1], mk)
    c = dd["den"].c.values; rb = (c[1:] / c[:-1] - 1)[np.flatnonzero(mk)[0] - 1:]
    o, h, l, cm, cr = dd["m"]
    # průměrná páka ≈ |denní výnos strategie| / |denní výnos trhu| je nespolehlivá; místo toho Sharpe B&H (nezávisí na páce)
    souhrn["buy_hold_sharpe"] = float(rb.mean() / rb.std() * math.sqrt(252))
    df = pd.DataFrame(radky); df.to_csv(OUT / "s8_vysledky.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    print(df.round(2).to_string(index=False), flush=True)
    print("B&H Sharpe", round(souhrn["buy_hold_sharpe"], 3), flush=True)
    # permutace
    sh0 = r.mean() / r.std() * math.sqrt(252)
    nd = len(ix); perm = []
    for _ in range(1000):
        o2 = beh(dd, 0.01, PRIRAZKA, int(rng.integers(60, nd - 60)))
        r2, _ = denni(o2[0], o2[1], mk); perm.append(r2.mean() / r2.std() * math.sqrt(252))
    souhrn["p_permutace"] = float((np.array(perm) >= sh0).mean())
    souhrn["perm_median_sharpe"] = float(np.median(perm))
    s6 = pd.read_csv(OUT / "s6_varianty.csv")
    is9 = s6[(s6.trh == "BTCUSDT") & (s6.obdobi == "IS 2021-23")].sharpe.values
    sr_var = float(np.var(is9 / math.sqrt(365), ddof=1))
    souhrn["dsr_N102"] = dsr(r, sr_var, 102)
    print("perm p", souhrn["p_permutace"], "medián perm", round(souhrn["perm_median_sharpe"], 3), "DSR", round(souhrn["dsr_N102"], 3), flush=True)
    # MC FTMO
    mc = []
    for riz in (0.005, 0.01, 0.015, 0.02, 0.03):
        o3 = beh(dd, riz, PRIRAZKA)
        r3, rmin3 = denni(o3[0], o3[1], mk)
        akt = (o3[2] | o3[3])[mk]
        r0 = r3 - r3.mean(); rmin0 = np.minimum(rmin3 - r3.mean(), 0.0)
        mt = metriky(o3[0], o3[1], o3[4], o3[5], mk)
        for okno in (126, 1260):
            p, f1, mz = mc_ftmo(r3, rmin3, akt, 100_000, 20, okno, 1)
            p0, _, _ = mc_ftmo(r0, rmin0, akt, 100_000, 20, okno, 2)
            mc.append(dict(riziko=riz, okno=okno, projiti=p * 100, faze1=f1 * 100, poruseni_max=mz * 100,
                           bez_vyhody=p0 * 100, rozdil=(p - p0) * 100, cagr=mt["cagr"], maxdd=mt["maxdd"]))
            print(mc[-1], flush=True)
    pd.DataFrame(mc).to_csv(OUT / "s8_mc_ftmo.csv", index=False)
    souhrn["mc"] = mc
    json.dump(souhrn, open(OUT / "s8_souhrn.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
