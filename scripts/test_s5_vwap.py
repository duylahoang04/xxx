"""Test S5 „Odraz na VWAP ve směru trendu“ (Duy) přesně podle předregistrace docs/strategie-duy-v1.md.

Data: data/rysy.npz (scripts/kombinace_data.py) + funding z data/raw/funding. BTCUSDT perp 1m 2021-01..2026-11.
Implementační upřesnění (zapsaná PŘED výsledky, kde předregistrace neříká detail):
- Signál = svíčka i (časově v okně, Po–Čt), vstup open svíčky i+1 (taker). Den pro řízení rizika = UTC den (HyroTrader reset 00:00 UTC).
- Trend long: z close i-59..i aspoň 45 nad VWAP(i) dané svíčky a VWAP(i) > VWAP(i-60). Short zrcadlově.
- Stop long = min(min low i-14..i, vstup - 0,5×ATR14 15m); short zrcadlově. ATR z uzavřených 15min svíček.
- Na každé svíčce se nejdřív kontroluje stop, pak cíl (konzervativně). Výstup (b): po dosažení 2R se cíl ruší,
  stop = max(dosavadní stop, maximum - 1R), aktualizuje se na konci svíčky.
- Ztráta = obchod s čistým výsledkem < 0. Po 1 ztrátě riziko 0,5 %, po 2 ztrátách konec dne, max 3 obchody, 1 pozice najednou.
- P3 (trendový den): long, když maximum od konce první hodiny seance (Londýn 08:00-09:00, NY 09:30-10:30) do i-1
  překročilo high první hodiny. Signály v první hodině seance P3 nesplní.
- P5 „žádný OI flush“ = negace R7 z testu kombinací (denní změna OI včera > -2σ).
- Zprávy (CPI, NFP 8:30 NY; FOMC 14:00 NY): okna ±30 min (8:00-9:00 a 13:30-14:30 NY) se s okny vstupu
  (Londýn 03:00-06:30 NY, NY 09:30-12:30) nikdy nepřekrývají, takže pravidlo nic nevyřazuje (ověřeno výpočtem níže).
"""
import io, zipfile, itertools, json, math
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

KOREN = Path(__file__).resolve().parent.parent
D = KOREN / "data"; OUT = KOREN / "vysledky"; OUT.mkdir(exist_ok=True)
TAKER, MAKER, SLIP = 0.00055, 0.0002, 0.0001
rng = np.random.default_rng(7)


@njit(cache=False)
def simuluj(sig, smer, stop0, den, konec, o, h, l, c, fund, vyst_b, naklady, brzda, tyden):
    """sig: indexy signálních svíček (seřazené). Vrací pole obchodů."""
    TAK, MAK, SL = naklady[0], naklady[1], naklady[2]
    m = len(sig)
    E = np.empty(m, np.int64); X = np.empty(m, np.int64); NET = np.empty(m); R = np.empty(m)
    RIZ = np.empty(m); NOT = np.empty(m); DIRo = np.empty(m, np.int8)
    k = 0; posl_exit = -1; akt_den = -1; ztraty = 0; pocet = 0
    akt_tyd = -1; tyd_pl = 0.0
    for q in range(m):
        i = sig[q]
        e = i + 1
        if e <= posl_exit:
            continue
        d = den[i]
        if d != akt_den:
            akt_den = d; ztraty = 0; pocet = 0
        if tyden[i] != akt_tyd:
            akt_tyd = tyden[i]; tyd_pl = 0.0
        if ztraty >= 2 or pocet >= 3:
            continue
        dr = smer[q]
        P = o[e]
        st = stop0[q]
        if (P - st) * dr <= 0:
            continue
        rr = abs(P - st)
        sf = rr / P
        riziko = 0.01 if ztraty == 0 else 0.005
        if brzda and tyd_pl <= -0.03:
            riziko *= 0.5
        notional = min(riziko / sf, 2.0)
        tgt = P + dr * 2 * rr
        best = P; trail = False; vyst = 0.0; typ = 0; x = -1
        kon = konec[i]
        for b in range(e, kon + 1):
            if (dr == 1 and l[b] <= st) or (dr == -1 and h[b] >= st):
                vyst = min(st, o[b]) if dr == 1 else max(st, o[b])
                if b == e:
                    vyst = st
                typ = 2; x = b
                break
            if not trail:
                if (dr == 1 and h[b] >= tgt) or (dr == -1 and l[b] <= tgt):
                    if vyst_b:
                        trail = True
                    else:
                        vyst = tgt; typ = 1; x = b
                        break
            if b == kon:
                vyst = c[b]; typ = 3; x = b
                break
            if dr == 1:
                best = max(best, h[b])
            else:
                best = min(best, l[b])
            if trail:
                if dr == 1:
                    st = max(st, best - rr)
                else:
                    st = min(st, best + rr)
        if x < 0:
            continue
        hrube = dr * (vyst / P - 1)
        nak = TAK + SL + (MAK if typ == 1 else TAK + SL)
        f = 0.0
        for b in range(e + 1, x + 1):
            f += fund[b]
        net = hrube - nak - dr * f
        E[k] = e; X[k] = x; NET[k] = net; R[k] = net / sf; RIZ[k] = riziko; NOT[k] = notional; DIRo[k] = dr
        k += 1
        posl_exit = x; pocet += 1
        tyd_pl += notional * net
        if net < 0:
            ztraty += 1
    return E[:k], X[:k], NET[:k], R[:k], RIZ[:k], NOT[:k], DIRo[:k]


def nacti_funding(t_min):
    dily = []
    for p in sorted((D / "raw" / "funding").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            raw = z.read(z.namelist()[0]).decode()
        if raw.startswith("calc_time"):
            raw = raw.split("\n", 1)[1]
        dily.append(pd.read_csv(io.StringIO(raw), header=None, usecols=[0, 2]))
    f = pd.concat(dily)
    tm = (f[0].values // 60000).astype(np.int64)  # minuta fundingu
    fund = np.zeros(len(t_min))
    idx = np.searchsorted(t_min, tm)
    ok = (idx < len(t_min)) & (t_min[np.minimum(idx, len(t_min) - 1)] == tm)
    np.add.at(fund, idx[ok], f[2].values[ok])
    return fund


def metriky(net, notional, R, dny, nd, tydny):
    n = len(net)
    if n == 0:
        return dict(n=0)
    eq = notional * net
    win = (net > 0).mean(); z = 1.96
    wl = (win + z * z / (2 * n) - z * np.sqrt(win * (1 - win) / n + z * z / (4 * n * n))) / (1 + z * z / n)
    aw = R[R > 0].mean() if (R > 0).any() else 0; al = -R[R < 0].mean() if (R < 0).any() else 0
    be = al / (aw + al) if aw + al > 0 else np.nan
    daily = np.bincount(dny, weights=eq, minlength=nd)
    sh = daily.mean() / daily.std() * np.sqrt(365) if daily.std() > 0 else 0
    cum = np.cumsum(eq); mdd = (np.maximum.accumulate(np.r_[0, cum])[1:] - cum).max()
    gp = net[net > 0].sum(); gl = -net[net < 0].sum()
    tyd = pd.Series(eq).groupby(tydny).sum()
    return dict(n=n, obchodu_mesic=n / (nd / 30.44), win=win, wilson_lb=wl, breakeven_win=be,
                bps=net.mean() * 1e4, R=R.mean(), pf=gp / gl if gl > 0 else np.inf, sharpe=sh,
                vynos_rok=daily.mean() * 365, maxdd=mdd, nejhorsi_den=daily.min(), nejhorsi_tyden=tyd.min())


def main():
    z = np.load(D / "rysy.npz")
    o, h, l, c, qv, delta, t = (z[k] for k in ["o", "h", "l", "c", "qv", "delta", "t"])
    R5, R7, R9, R10 = z["R5"], z["R7"], z["R9"], z["R10"]
    n = len(c)
    ix = pd.to_datetime(t, unit="m", utc=True)
    ny = ix.tz_convert("America/New_York"); lon = ix.tz_convert("Europe/London")
    nym = np.asarray(ny.hour * 60 + ny.minute); lnm = np.asarray(lon.hour * 60 + lon.minute)
    utc_den = ((t - t[0]) // 1440).astype(np.int64)
    dow = np.asarray(ix.dayofweek)
    # 2021-01-01 je pátek (4 dny po pondělí) -> týden začíná v pondělí 00:00 UTC
    tyden = ((t - t[0] + 4 * 1440) // (7 * 1440)).astype(np.int64)
    # VWAP od 00:00 UTC
    tp = (h + l + c) / 3
    g = pd.Series(utc_den)
    cv = pd.Series(qv).groupby(g).cumsum().values
    vwap = np.where(cv > 0, pd.Series(qv * tp).groupby(g).cumsum().values / np.maximum(cv, 1e-9), c)
    nad = (c > vwap).astype(np.int32); pod = (c < vwap).astype(np.int32)
    nad60 = pd.Series(nad).rolling(60).sum().values; pod60 = pd.Series(pod).rolling(60).sum().values
    vw60 = np.r_[np.full(60, np.nan), vwap[:-60]]
    trend_up = (nad60 >= 45) & (vwap > vw60)
    trend_dn = (pod60 >= 45) & (vwap < vw60)
    okno_lon = (lnm >= 480) & (lnm < 690)
    okno_ny = (nym >= 570) & (nym < 750)
    po_ct = dow <= 3
    zpravy = ((nym >= 480) & (nym < 540)) | ((nym >= 810) & (nym < 870))
    print("překryv zpráv s okny:", int(((okno_lon | okno_ny) & zpravy).sum()), "minut")
    v_okne = (okno_lon | okno_ny) & po_ct & ~zpravy
    long_sig = v_okne & trend_up & (l <= vwap) & (c > vwap)
    short_sig = v_okne & trend_dn & (h >= vwap) & (c < vwap)
    long_sig[-2:] = False; short_sig[-2:] = False
    # ATR14 na 15 min (uzavřené svíčky)
    s = pd.DataFrame({"h": h, "l": l, "c": c}, index=ix)
    d15 = s.resample("15min").agg({"h": "max", "l": "min", "c": "last"})
    tr = np.maximum(d15.h - d15.l, np.maximum((d15.h - d15.c.shift()).abs(), (d15.l - d15.c.shift()).abs()))
    atr15 = tr.rolling(14).mean().shift(1).reindex(ix, method="ffill").values
    low15 = pd.Series(l).rolling(15).min().values; high15 = pd.Series(h).rolling(15).max().values
    # konec = 16:00 NY téhož NY dne
    ny_den0 = ny.normalize()
    konec_t = (ny_den0 + pd.Timedelta(hours=16)).tz_convert("UTC").tz_localize(None).values.astype("datetime64[m]").astype(np.int64)
    konec = np.clip(np.searchsorted(t, konec_t), 0, n - 1).astype(np.int64)
    # P3: první hodina seance
    def ib_prolomeno(zac, kon, minuty):
        uvnitr = (minuty >= zac) & (minuty < kon)
        ibh = pd.Series(np.where(uvnitr, h, np.nan)).groupby(g).transform("max").values
        ibl = pd.Series(np.where(uvnitr, l, np.nan)).groupby(g).transform("min").values
        po = minuty >= kon
        hh = pd.Series(np.where(po, h, -np.inf)).groupby(g).cummax().values
        ll = pd.Series(np.where(po, l, np.inf)).groupby(g).cummin().values
        hh = np.r_[-np.inf, hh[:-1]]; ll = np.r_[np.inf, ll[:-1]]  # do i-1
        return po & (hh > ibh), po & (ll < ibl)
    lu, ld = ib_prolomeno(480, 540, lnm)
    nu, nd_ = ib_prolomeno(570, 630, nym)
    p3_up = np.where(okno_lon, lu, nu); p3_dn = np.where(okno_lon, ld, nd_)
    fund = nacti_funding(t)
    split = int(np.searchsorted(t, np.datetime64("2024-01-01T00:00").astype("datetime64[m]").astype(np.int64)))
    d0 = int(utc_den[split]); nd_is = d0; nd_oos = int(utc_den[-1]) + 1 - d0

    sig_all = np.flatnonzero(long_sig | short_sig)
    print("signálů long", int(long_sig.sum()), "short", int(short_sig.sum()))
    smer_all = np.where(long_sig[sig_all], 1, -1).astype(np.int8)
    def potvrzeni(pid):
        i = sig_all; dr = smer_all
        if pid == "P1": return delta[i] * dr > 0
        if pid == "P2": return np.where(dr == 1, R9[i], R10[i])
        if pid == "P3": return np.where(dr == 1, p3_up[i], p3_dn[i])
        if pid == "P4": return R5[i]
        if pid == "P5": return ~R7[i]
    P = {p: potvrzeni(p) for p in ["P1", "P2", "P3", "P4", "P5"]}
    stop_all = np.where(smer_all == 1, np.minimum(low15[sig_all], o[sig_all + 1] - 0.5 * atr15[sig_all]),
                        np.maximum(high15[sig_all], o[sig_all + 1] + 0.5 * atr15[sig_all]))
    nak = np.array([TAKER, MAKER, SLIP])
    sfb = np.abs(o[sig_all + 1] - stop_all) / o[sig_all + 1] * 1e4
    print("stop nan", int(np.isnan(stop_all).sum()), "z", len(stop_all), "medián stopu bps", round(float(np.nanmedian(sfb)), 1), "kvartily", np.nanpercentile(sfb, [25, 75]).round(1))
    varianty = [()] + [(p,) for p in P] + list(itertools.combinations(P, 2))
    vysl = []; obchody = {}
    for var in varianty:
        mask = np.ones(len(sig_all), bool) & ~np.isnan(stop_all)
        for p in var: mask &= P[p]
        for vb in (False, True):
            sel = np.flatnonzero(mask)
            E, X, NET, Rr, RIZ, NOT, DIR = simuluj(sig_all[sel], smer_all[sel], stop_all[sel], utc_den, konec, o, h, l, c,
                                                   fund, vb, nak, False, tyden)
            jm = ("+".join(var) or "zaklad") + ("|beh" if vb else "|2R")
            row = dict(varianta=jm)
            for nm, ss, nd, off in (("is", E < split, nd_is, 0), ("oos", E >= split, nd_oos, d0)):
                mm = metriky(NET[ss], NOT[ss], Rr[ss], utc_den[X[ss]] - off, nd, tyden[X[ss]])
                for k2, v in mm.items(): row[f"{nm}_{k2}"] = v
            vysl.append(row); obchody[jm] = (sel, vb, E, X, NET, NOT, Rr, DIR)
    df = pd.DataFrame(vysl)
    df.to_csv(OUT / "s5_varianty.csv", index=False)
    N = len(df)
    # výběr jen na IS: nejvyšší IS Sharpe
    viteza = df.sort_values("is_sharpe", ascending=False).iloc[0]
    sr_var = float((df.is_sharpe / math.sqrt(365)).var())
    sel, vb, E, X, NET, NOT, Rr, DIR = obchody[viteza.varianta]
    oos = E >= split
    eq = NOT[oos] * NET[oos]; dny = utc_den[X[oos]] - d0
    daily = np.bincount(dny, weights=eq, minlength=nd_oos)
    # DSR
    sr = daily.mean() / daily.std(); T = len(daily)
    g3 = stats.skew(daily); g4 = stats.kurtosis(daily, fisher=False); em = 0.5772156649
    sr0 = math.sqrt(sr_var) * ((1 - em) * stats.norm.ppf(1 - 1 / N) + em * stats.norm.ppf(1 - 1 / (N * math.e)))
    dsr = float(stats.norm.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr * sr)))
    # permutace: stejné signály (výběr varianty), náhodný směr; stop zrcadlově podle směru
    var_sig = sel
    perm = []
    is_oos_sig = sig_all[var_sig] + 1 >= split
    ss = var_sig[is_oos_sig]
    for _ in range(1000):
        dr = rng.choice(np.array([-1, 1], np.int8), size=len(ss))
        st = np.where(dr == 1, np.minimum(low15[sig_all[ss]], o[sig_all[ss] + 1] - 0.5 * atr15[sig_all[ss]]),
                      np.maximum(high15[sig_all[ss]], o[sig_all[ss] + 1] + 0.5 * atr15[sig_all[ss]]))
        Ep, Xp, NETp, Rp, _, NOTp, _ = simuluj(sig_all[ss], dr, st, utc_den, konec, o, h, l, c, fund, vb, nak, False, tyden)
        perm.append(Rp.mean() if len(Rp) else 0)
    p_perm = float((np.array(perm) >= Rr[oos].mean()).mean())
    # denní minima pro challenge
    day_min = np.zeros(nd_oos); cum = {}
    for dd_, x in zip(dny, eq):
        cum[dd_] = cum.get(dd_, 0.0) + x; day_min[dd_] = min(day_min[dd_], cum[dd_])
    import kombinace_vyhodnoceni as KV
    p2a, dni2 = KV.challenge(daily, day_min, 0.10, 0.05, 0.10)
    p2b, _ = KV.challenge(daily, day_min, 0.05, 0.05, 0.10)
    p1, dni1 = KV.challenge(daily, day_min, 0.10, 0.04, 0.08)
    # týdenní brzda jen u vítěze
    Eb, Xb, NETb, Rb, _, NOTb, _ = simuluj(sig_all[sel], smer_all[sel], stop_all[sel], utc_den, konec, o, h, l, c, fund, vb, nak, True, tyden)
    ob = Eb >= split
    brz = metriky(NETb[ob], NOTb[ob], Rb[ob], utc_den[Xb[ob]] - d0, nd_oos, tyden[Xb[ob]])
    vb_m = viteza.to_dict()
    vyhra = bool(vb_m["oos_wilson_lb"] > vb_m["oos_breakeven_win"] and vb_m["oos_bps"] > 0 and dsr > 0.95 and p_perm < 0.05)
    souhrn = dict(pokusu=N, vitez_is=viteza.varianta, oos=dict((k[4:], v) for k, v in vb_m.items() if k.startswith("oos_")),
                  is_=dict((k[3:], v) for k, v in vb_m.items() if k.startswith("is_")),
                  dsr=dsr, sharpe_prah_rocni=sr0 * math.sqrt(365), p_permutace=p_perm,
                  p_hyro_2step=p2a * p2b, p_faze1=p2a, dni_faze1=dni2, p_hyro_1step=p1, dni_1step=dni1,
                  tydenni_brzda_oos=brz, vyhra=vyhra)
    json.dump(souhrn, open(OUT / "s5_souhrn.json", "w"), indent=1, ensure_ascii=False, default=float)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
    print(df[["varianta", "is_n", "is_win", "is_R", "is_sharpe", "is_maxdd", "oos_n", "oos_win", "oos_breakeven_win",
              "oos_R", "oos_bps", "oos_sharpe", "oos_vynos_rok", "oos_maxdd"]].round(3).to_string())
    print(json.dumps(souhrn, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
