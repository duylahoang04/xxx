"""Test S16: kanálový průraz zlato (175 h) a denní rozsah USD/JPY (6J), hodinová data Databento.
Předregistrace docs/strategie-s16-prereg.md (commit 9578e14). Minutová data stála 27,66 USD (nad limit) → hodinová,
fill na open další hodiny, stop/cíl uvnitř hodiny podle high/low (při dotyku obou se počítá horší). Holdout 2025-12+ se NEČTE.
"""
import json, os, sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_s14_noise_area import sharpe, tstat, dsr, mc_ftmo  # noqa: E402

K = Path(__file__).resolve().parent.parent
OUT = K / "vysledky"
DATA = os.environ.get("S16_PARQUET", "/mnt/project-files/data/s16/gc_6j_1h.parquet")
IS_END = pd.Timestamp("2020-12-31"); OOS_END = pd.Timestamp("2025-11-30"); HALF = pd.Timestamp("2023-06-30")
N_EFF = 111
rng = np.random.default_rng(1616)


def serie(sym):
    d = pd.read_parquet(DATA)
    d = d[d.symbol == sym].sort_index()
    d = d[d.index.tz_convert("Europe/Athens").tz_localize(None) <= OOS_END + pd.Timedelta(days=1)]
    # zpětná úprava poměrem při změně kontraktu
    roll = d.instrument_id.ne(d.instrument_id.shift()) & d.instrument_id.shift().notna()
    f = np.ones(len(d))
    pos = np.flatnonzero(roll.values)
    for p in pos:
        f[:p] *= d.open.values[p] / d.close.values[p - 1]
    out = d[["open", "high", "low", "close"]].mul(f, axis=0)
    out["raw"] = d.close.values
    out["roll"] = roll.values
    out["srv"] = d.index.tz_convert("Europe/Athens").tz_localize(None)
    return out.reset_index(drop=True)


def zlato(d, tick=0.10, nakl=1.5, zp=0, swap=0.0, kx=1.0):
    o, h, l, c, raw, srv = d.open.values, d.high.values, d.low.values, d.close.values, d.raw.values, d.srv.values
    hh = pd.Series(h).rolling(175).max().shift(1).values
    ll = pd.Series(l).rolling(175).min().shift(1).values
    tr = []; i = 175; volno = {1: True, -1: True}
    n = len(c)
    while i < n - 2 - zp:
        if c[i] <= hh[i]:
            volno[1] = True
        if c[i] >= ll[i]:
            volno[-1] = True
        s = 1 if (c[i] > hh[i] and volno[1]) else (-1 if (c[i] < ll[i] and volno[-1]) else 0)
        if s == 0:
            i += 1; continue
        volno[s] = False
        j = i + 1 + zp
        e = o[j]; stop = e * (1 - 0.005 * s); cil = e * (1 + 0.01 * s); best = e; trail = False
        mae = 0.0; k = j; px = None; stopped = False
        while k < n:
            lo_, hi_ = (l[k], h[k]) if s == 1 else (h[k], l[k])
            mae = min(mae, (lo_ / e - 1) * s)
            if (s == 1 and l[k] <= stop) or (s == -1 and h[k] >= stop):
                px = min(o[k], stop) if s == 1 else max(o[k], stop); stopped = True; break
            if (s == 1 and h[k] >= cil) or (s == -1 and l[k] <= cil):
                px = cil; break
            best = max(best, h[k]) if s == 1 else min(best, l[k])
            if (best / e - 1) * s >= 0.005:
                stop = (best * (1 - 0.005 * s)) if s == 1 else (best * (1 + 0.005)); trail = True
                stop = max(stop, e * (1 - 0.005)) if s == 1 else min(stop, e * 1.005)
            k += 1
        if px is None:
            break
        g = (px / e - 1) * s
        cost = (2 * nakl * kx + (1 if stopped else 0)) * tick / raw[j]
        dny = (pd.Timestamp(srv[k]).normalize() - pd.Timestamp(srv[j]).normalize()).days
        net = g - cost - swap * dny
        tr.append(dict(vstup=pd.Timestamp(srv[j]), vystup=pd.Timestamp(srv[k]), smer=s, hrube=g, ciste=net,
                       mae=min(mae, net)))
        i = k + 1
    return pd.DataFrame(tr)


def jpy(d, tick=0.0000005, nakl=1.5, zp=0, kx=1.0):
    d = d.copy(); d["den"] = d.srv.dt.normalize(); d["hod"] = d.srv.dt.hour
    tr = []
    for den, g in d.groupby("den"):
        if den.dayofweek > 4:
            continue
        rng_ = g[(g.hod >= 0) & (g.hod < 6)]
        if len(rng_) < 5 or g.roll.any():
            continue
        H, L = rng_.high.max(), rng_.low.min()
        act = g[(g.hod >= 6 + zp) & (g.hod < 21)]
        ex = g[g.hod == 21]
        if len(act) == 0 or len(ex) == 0:
            continue
        pos = 0; e = None; px = None; stopped = False; mae = 0.0
        for _, b in act.iterrows():
            if pos == 0:
                up = b.high >= H; dn = b.low <= L
                if up and dn:  # obě strany v jedné hodině → horší případ: vstup a stop
                    pos = 1; e = max(b.open, H); px = L; stopped = True; mae = L / e - 1; break
                if up:
                    pos = 1; e = max(b.open, H)
                elif dn:
                    pos = -1; e = min(b.open, L)
                if pos == 0:
                    continue
                # stop ve stejné hodině
            st = L if pos == 1 else H
            mae = min(mae, ((b.low if pos == 1 else b.high) / e - 1) * pos)
            if (pos == 1 and b.low <= st) or (pos == -1 and b.high >= st):
                px = st; stopped = True; break
        if pos == 0:
            continue
        if px is None:
            px = ex.open.values[0]
        g_ = (px / e - 1) * pos
        cost = (2 * nakl * kx + (1 if stopped else 0)) * tick / rng_.raw.values[-1]
        tr.append(dict(vstup=den, vystup=den, smer=pos, hrube=g_, ciste=g_ - cost, mae=min(mae, g_ - cost)))
    return pd.DataFrame(tr)


def denni(tr, dny):
    r = pd.Series(0.0, index=dny); m = pd.Series(0.0, index=dny); a = pd.Series(False, index=dny)
    for _, t in tr.iterrows():
        dd = t.vystup.normalize()
        if dd in r.index:
            r[dd] += t.ciste; m[dd] = min(m[dd], t.mae); a[dd] = True
    return r, m, a


def hodnot(fn, d, **kw):
    tr = fn(d, **kw)
    dny = pd.DatetimeIndex(sorted(d.srv.dt.normalize().unique()))
    dny = dny[dny.dayofweek < 5]
    r, m, a = denni(tr, dny)
    res = {}
    for per, msk in (("IS", dny <= IS_END), ("OOS", dny > IS_END),
                     ("OOS_1", (dny > IS_END) & (dny <= HALF)), ("OOS_2", dny > HALF)):
        t = tr[(tr.vystup.dt.normalize() >= dny[msk][0]) & (tr.vystup.dt.normalize() <= dny[msk][-1])]
        gp = t.ciste[t.ciste > 0].sum(); gl = -t.ciste[t.ciste < 0].sum()
        res[per] = dict(obchodu=len(t), win=round(float((t.ciste > 0).mean()), 4), pf=round(float(gp / gl), 2) if gl > 0 else None,
                        bp_hrube=round(float(t.hrube.mean() * 1e4), 1), bp_ciste=round(float(t.ciste.mean() * 1e4), 1),
                        sharpe=round(sharpe(r[msk]), 3), t=round(tstat(r[msk]), 2),
                        rocne=round(float(r[msk].sum() / (msk.sum() / 252)), 4))
    yr = r.groupby(r.index.year).sum()
    res["roky"] = {int(k): round(float(v), 4) for k, v in yr.items()}
    res["roky_ziskove"] = f"{int((yr > 0).sum())}/{len(yr)}"
    o = dny > IS_END
    return res, tr, r, m, a, o


def zbytek(res, fn, d, tr, r, m, a, o, kw2, kwd):
    dny = r.index
    r2 = denni(fn(d, **kw2), dny)[0]
    rd = denni(fn(d, **kwd), dny)[0]
    res["2x_naklady_sharpe"] = round(sharpe(r2[o]), 3)
    res["zpozdeni_sharpe"] = round(sharpe(rd[o]), 3)
    to = tr[tr.vystup >= dny[o][0]]
    g = to.hrube.values; c = (to.hrube - to.ciste).values; real = (g - c).mean()
    perm = (rng.choice([-1.0, 1.0], (10000, len(g))) * g - c).mean(1)
    res["perm_p"] = float(((perm >= real).sum() + 1) / (len(perm) + 1))
    p_, sr0 = dsr(r[o].values, N_EFF)
    res["dsr"] = dict(dsr=round(p_, 4), lat=round(sr0, 3))
    ro, mo, ao = r[o].values, m[o].values, a[o].values
    sd = ro[ao].std()
    lev = min(10.0, 0.01 / sd) if sd > 0 else 0
    rf = lev * ro; rm = np.minimum(lev * mo, rf)
    sh = rf[ao].mean(); r0 = rf.copy(); r0[ao] -= sh; m0 = rm.copy(); m0[ao] -= sh
    res["ftmo_6m"] = dict(paka=round(lev, 2), pass_=mc_ftmo(rf, rm, ao, 50000, 20, 126, 1),
                          pass_bez_vyhody=mc_ftmo(r0, m0, ao, 50000, 20, 126, 2))
    s = res
    kr = {"1 OOS Sharpe>=0,5 t>=2": s["OOS"]["sharpe"] >= 0.5 and s["OOS"]["t"] >= 2,
          "2 2x naklady >0": s["2x_naklady_sharpe"] > 0,
          "3 obe poloviny >0": s["OOS_1"]["sharpe"] > 0 and s["OOS_2"]["sharpe"] > 0,
          "4 permutace p<0,05": s["perm_p"] < 0.05,
          "5 zpozdeni >0": s["zpozdeni_sharpe"] > 0,
          "6 DSR>=0,95": s["dsr"]["dsr"] >= 0.95,
          "7 FTMO +10 p.b.": s["ftmo_6m"]["pass_"] >= s["ftmo_6m"]["pass_bez_vyhody"] + 0.10}
    res["kriteria"] = kr; res["proslo"] = f"{sum(kr.values())}/{len(kr)}"
    return res


def main():
    out = {}
    g = serie("GC.v.0")
    res, tr, r, m, a, o = hodnot(zlato, g)
    out["zlato"] = zbytek(res, zlato, g, tr, r, m, a, o, dict(kx=2.0, swap=0.05 / 365), dict(zp=1))
    j = serie("6J.v.0")
    res, tr, r, m, a, o = hodnot(jpy, j)
    out["usdjpy"] = zbytek(res, jpy, j, tr, r, m, a, o, dict(kx=2.0), dict(zp=1))
    (OUT / "s16_vysledky.json").write_text(json.dumps(out, indent=1, default=str, ensure_ascii=False))
    print(json.dumps(out, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
