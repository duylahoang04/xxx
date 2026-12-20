"""Test S14: intradenní momentum „pásmo šumu“ (Zarattini, Aziz, Barbon 2024) na NQ 1m.
Předregistrace docs/strategie-s14-prereg.md (commit 860a14b). Holdout 2025-12..2026-11 se NEČTE.
Data: cesta v proměnné NQ_PARQUET (soubor nq_1m_2010-2026_adj.parquet ze sdílené složky projektu).
"""
import json, os
from pathlib import Path
import numpy as np
import pandas as pd
from numba import njit
from scipy import stats

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"; OUT.mkdir(exist_ok=True)
DATA = os.environ.get("NQ_PARQUET", "/mnt/project-files/data/nq_1m_2010-2026_adj.parquet")
TICK = 0.25; TICKY = 1.5; CFD_EXTRA = 3.0
IS_END = pd.Timestamp("2018-12-31"); OOS_END = pd.Timestamp("2025-11-30")
HALF = pd.Timestamp("2022-06-30")
N_EFF = 107
rng = np.random.default_rng(1414)
DEC = list(range(600, 931, 30))  # 10:00..15:30 v minutách od půlnoci


def nacti():
    m = pd.read_parquet(DATA)
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[m.den <= OOS_END]  # holdout zamčený


def matice(m):
    """Platné dny -> pole 390 minut (ffill)."""
    dny, O, H, L, C, V, CR, KON = [], [], [], [], [], [], [], []
    idx = np.arange(570, 960)
    for d, g in m.groupby("den", sort=True):
        if len(g) < 380 or g.mn.values[0] != 570:
            continue
        g = g.set_index("mn").reindex(idx)
        g[["c", "c_raw"]] = g[["c", "c_raw"]].ffill()
        for col in ("o", "h", "l"):
            g[col] = g[col].fillna(g.c)
        g["v"] = g.v.fillna(0)
        if g.c.isna().any():
            continue
        dny.append(d); O.append(g.o.values); H.append(g.h.values); L.append(g.l.values)
        C.append(g.c.values); V.append(g.v.values); CR.append(g.c_raw.values)
        KON.append((g.kontrakt.dropna().iloc[0], g.kontrakt.dropna().iloc[-1]))
    return (pd.DatetimeIndex(dny), np.array(O), np.array(H), np.array(L), np.array(C),
            np.array(V, float), np.array(CR), KON)


def den_obchody(o, h, l, c, v, cr, sig, pc, zp, cfd):
    """Vrátí (hrubý výnos, čistý výnos, nejhorší průběžný výnos, počet obchodů, seznam obchodů)."""
    O0 = o[0]
    ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3
    cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    poz = 0; vst = 0.0; vst_i = 0; kum_h = 0.0; kum_n = 0.0; worst = 0.0; obch = []

    def zavri(i_exit, px, extra):
        nonlocal poz, kum_h, kum_n, worst
        # průběh od vstupu do výstupu (nejhorší místo)
        seg_l = l[vst_i:i_exit + 1] if poz == 1 else h[vst_i:i_exit + 1]
        adv = (seg_l / vst - 1) * poz
        worst = min(worst, kum_n + adv.min() - (TICKY * TICK / cr[vst_i]))
        g = (px / vst - 1) * poz
        cost = (2 * TICKY + extra) * TICK / cr[vst_i]
        kum_h += g; kum_n += g - cost
        obch.append((poz, g, g - cost))
        poz = 0

    for T in DEC:
        k = T - 570 - 1  # minuta končící v čase T
        px = c[k]
        ex = min(k + 1 + zp, 389)
        if poz == 1 and px < max(ub[k], vwap[k]):
            zavri(ex, o[ex], cfd)
        elif poz == -1 and px > min(lb[k], vwap[k]):
            zavri(ex, o[ex], cfd)
        if poz == 0 and T <= 930:
            if px > ub[k]:
                poz = 1; vst = o[ex]; vst_i = ex
            elif px < lb[k]:
                poz = -1; vst = o[ex]; vst_i = ex
    if poz != 0:
        zavri(389, c[389], cfd)
    worst = min(worst, kum_n)
    return kum_h, kum_n, worst, len(obch), obch


def beh(D, zp=0, cfd=0.0, naklad_x=1.0):
    dny, O, H, L, C, V, CR, KON = D
    nd = len(dny)
    rel = np.abs(C / O[:, :1] - 1)
    dret = np.full(nd, np.nan)
    dret[1:] = C[1:, -1] / C[:-1, -1] - 1
    rows = []; trades = []
    global TICKY
    t0 = TICKY; TICKY = t0 * naklad_x
    for i in range(15, nd):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1]:
            continue  # rolování
        if (dny[i] - dny[i - 14]).days > 40:
            continue
        sig = rel[i - 14:i].mean(0)
        sd = np.nanstd(dret[i - 14:i], ddof=1)
        lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        gh, gn, w, n, ob = den_obchody(O[i], H[i], L[i], C[i], V[i], CR[i], sig, C[i - 1, -1], zp, cfd * TICK / TICK)
        rows.append(dict(den=dny[i], hrube=gh, ciste=gn, worst=w, n=n, sd=sd, lev=lev))
        for p, g, nn in ob:
            trades.append(dict(den=dny[i], smer=p, hrube=g, ciste=nn))
    TICKY = t0
    return pd.DataFrame(rows).set_index("den"), pd.DataFrame(trades)


def sharpe(x):
    x = np.asarray(x, float); s = x.std(ddof=1)
    return float(x.mean() / s * np.sqrt(252)) if s > 0 else 0.0


def tstat(x):
    x = np.asarray(x, float)
    return float(x.mean() / x.std(ddof=1) * np.sqrt(len(x)))


def dsr(x, n):
    x = np.asarray(x, float); sr = x.mean() / x.std(ddof=1)
    g3 = stats.skew(x); g4 = stats.kurtosis(x, fisher=False); T = len(x)
    em = 0.5772156649
    v = 1.0 / T  # rozptyl SR mezi pokusy ~ 1/T (ODHAD, jako v projektu)
    sr0 = np.sqrt(v) * ((1 - em) * stats.norm.ppf(1 - 1 / n) + em * stats.norm.ppf(1 - 1 / (n * np.e)))
    z = (sr - sr0) * np.sqrt(T - 1) / np.sqrt(1 - g3 * sr + (g4 - 1) / 4 * sr ** 2)
    return float(stats.norm.cdf(z)), float(sr0 * np.sqrt(252))


@njit(cache=False)
def mc_ftmo(r, rmin, akt, paths, blok, okno, seed):
    np.random.seed(seed)
    nd = len(r); ok = 0
    for p in range(paths):
        den = 0; prosel = False; konec = False
        for faze in range(2):
            cil = 1.10 if faze == 0 else 1.06
            E = 1.0; obch = 0; hotovo = False
            while den < okno and not hotovo and not konec:
                st = np.random.randint(0, nd - blok)
                for j in range(blok):
                    i = st + j
                    mn = E * (1 + rmin[i])
                    if mn <= E - 0.03 or mn <= 0.90:
                        konec = True; break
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
            if faze == 1:
                prosel = True
        if prosel:
            ok += 1
    return ok / paths


def main():
    m = nacti()
    D = matice(m)
    del m
    res = {}
    base, tr = beh(D)
    base.to_csv(OUT / "s14_dny.csv"); tr.to_csv(OUT / "s14_obchody.csv", index=False)
    per = {"IS": base.index <= IS_END, "OOS": base.index > IS_END,
           "OOS_1": (base.index > IS_END) & (base.index <= HALF), "OOS_2": base.index > HALF}
    for nm, msk in per.items():
        b = base[msk]
        rh = b.lev * b.hrube; rn = b.lev * b.ciste
        trs = tr[tr.den.isin(b.index)]
        res[nm] = dict(dnu=len(b), aktivnich=int((b.n > 0).sum()), obchodu=len(trs),
                       win=round(float((trs.ciste > 0).mean()), 4),
                       bp_obchod_hrube=round(float(trs.hrube.mean() * 1e4), 2),
                       bp_obchod_ciste=round(float(trs.ciste.mean() * 1e4), 2),
                       sharpe_hrube=round(sharpe(rh), 3), sharpe_ciste=round(sharpe(rn), 3),
                       t_ciste=round(tstat(rn), 2),
                       cagr=round(float((1 + rn).prod() ** (252 / len(rn)) - 1), 4),
                       max_dd=round(float((1 - (1 + rn).cumprod() / (1 + rn).cumprod().cummax()).max()), 4),
                       prumerna_paka=round(float(b.lev.mean()), 2),
                       sharpe_bez_paky=round(sharpe(b.ciste), 3))
    oos = base[per["OOS"]]
    # buy & hold intradenní srovnání (open->close) jen pro informaci
    # zátěže
    for nm, kw in (("naklady_2x", dict(naklad_x=2.0)), ("cfd", dict(cfd=CFD_EXTRA)),
                   ("zpozdeni_1", dict(zp=1)), ("zpozdeni_5", dict(zp=5))):
        b, _ = beh(D, **kw)
        b = b[b.index > IS_END]
        res[nm] = dict(sharpe_ciste=round(sharpe(b.lev * b.ciste), 3), t=round(tstat(b.lev * b.ciste), 2))
    # permutace: náhodné otočení směru obchodu
    to = tr[tr.den > IS_END]
    g = to.hrube.values; c = (to.hrube - to.ciste).values
    real = (g - c).mean()
    sg = rng.choice([-1.0, 1.0], (10000, len(g)))
    perm = (sg * g - c).mean(1)
    res["perm_p"] = float(((perm >= real).sum() + 1) / (len(perm) + 1))
    # DSR
    rn = (oos.lev * oos.ciste).values
    p, sr0 = dsr(rn, N_EFF)
    res["dsr"] = dict(dsr=round(p, 4), lat_nahody_sharpe=round(sr0, 3))
    # FTMO MC: cíl 0,5 % denní volatility, páka max 4
    levf = np.minimum(4.0, 0.005 / oos.sd.values)
    r = levf * oos.ciste.values; rmin = np.minimum(levf * oos.worst.values, r)
    akt = (oos.n.values > 0)
    sh = r[akt].mean()
    r0 = r.copy(); r0[akt] -= sh; rmin0 = rmin.copy(); rmin0[akt] -= sh
    res["ftmo_6m"] = dict(pass_=mc_ftmo(r, rmin, akt, 100000, 20, 126, 1),
                          pass_bez_vyhody=mc_ftmo(r0, rmin0, akt, 100000, 20, 126, 2),
                          denni_vol=round(float(r.std()), 5), nejhorsi_den=round(float(rmin.min()), 4))
    res["ftmo_bez_limitu_5let"] = dict(pass_=mc_ftmo(r, rmin, akt, 50000, 20, 1260, 3),
                                       pass_bez_vyhody=mc_ftmo(r0, rmin0, akt, 50000, 20, 1260, 4))
    # po zveřejnění studie (2024-06+)
    pz = base[base.index >= pd.Timestamp("2024-06-01")]
    res["po_zverejneni"] = dict(dnu=len(pz), sharpe_ciste=round(sharpe(pz.lev * pz.ciste), 3))
    # po letech
    y = (base.lev * base.ciste).groupby(base.index.year)
    res["roky"] = {int(k): dict(sharpe=round(sharpe(v), 2), vynos=round(float((1 + v).prod() - 1), 4)) for k, v in y}
    s = res
    kr = {
        "1 OOS Sharpe>=1 a t>=2": s["OOS"]["sharpe_ciste"] >= 1 and s["OOS"]["t_ciste"] >= 2,
        "2 2x naklady a CFD >0": s["naklady_2x"]["sharpe_ciste"] > 0 and s["cfd"]["sharpe_ciste"] > 0,
        "3 obe poloviny >0": s["OOS_1"]["sharpe_ciste"] > 0 and s["OOS_2"]["sharpe_ciste"] > 0,
        "4 slabnuti >=50 %": s["IS"]["sharpe_hrube"] > 0 and s["OOS"]["sharpe_hrube"] >= 0.5 * s["IS"]["sharpe_hrube"],
        "5 zpozdeni 1 a 5 >0": s["zpozdeni_1"]["sharpe_ciste"] > 0 and s["zpozdeni_5"]["sharpe_ciste"] > 0,
        "6 permutace p<0,05": s["perm_p"] < 0.05,
        "7 DSR>=0,95": s["dsr"]["dsr"] >= 0.95,
        "8 FTMO +10 p.b.": s["ftmo_6m"]["pass_"] >= s["ftmo_6m"]["pass_bez_vyhody"] + 0.10,
    }
    res["kriteria"] = kr
    res["proslo"] = f"{sum(kr.values())}/{len(kr)}"
    (OUT / "s14_vysledky.json").write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False))
    print(json.dumps(res, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
