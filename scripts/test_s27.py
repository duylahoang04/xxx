"""Test S27: obrat po dni se zápornou gammou dealerů (NQ). Prereg docs/strategie-s27-prereg.md. Holdout se nečte.
Spuštění: S27_GEX=…/DIX.csv S27_VIX=…/VIX_History.csv python3 scripts/test_s27.py   (soubory nejsou v repu kvůli podmínkám poskytovatele)
"""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))

PREREG = "docs/strategie-s27-prereg.md"
KONEC = pd.Timestamp("2025-11-30"); OD = pd.Timestamp("2012-01-01"); OOS = pd.Timestamp("2019-01-01"); PUL = pd.Timestamp("2022-06-30")
CIL = 0.005; OREZ = 2.0; MAXP = 4.0; NAKLAD = 0.975; SWAP_L = 2.6e-4; SWAP_S = 0.2e-4


def tabulka(dny, c1555, c_zav, o1559, raw1559, kon, gex, vix, lo, hi, svatky):
    """Řádek = den t; výnos noci t -> t+1. Povolená noc: t−1, t, t+1 plné seance, t a t+1 bez víkendu/svátku mezi nimi, stejný kontrakt.
    lo/hi = nejnižší/nejvyšší cena mezi vstupem a výstupem."""
    n = len(dny); rows = []
    for i in range(1, n - 1):
        mezi_pred = pd.bdate_range(dny[i - 1] + pd.Timedelta(days=1), dny[i] - pd.Timedelta(days=1))
        predchozi = all(x in svatky for x in mezi_pred)
        ok = predchozi and (dny[i + 1] - dny[i]).days == 1 and kon[i - 1][1] == kon[i][0] == kon[i][1] == kon[i + 1][0] == kon[i + 1][1]
        g, v = gex.get(dny[i - 1], np.nan), vix.get(dny[i - 1], np.nan)
        if not ok or np.isnan(g) or np.isnan(v):
            continue
        r = c1555[i] / c_zav[i - 1] - 1; s = v / np.sqrt(252) / 100
        w = float(np.clip(-np.clip(r / s, -OREZ, OREZ) * CIL / s, -MAXP, MAXP))
        rows.append(dict(vstup=dny[i], den=dny[i + 1], gex=g, r=r, w0=w, y=o1559[i + 1] / o1559[i] - 1, raw_v=raw1559[i], raw_x=raw1559[i + 1],
                         dn=lo[i] / o1559[i] - 1, up=hi[i] / o1559[i] - 1, stred=dny[i].dayofweek == 2))
    return pd.DataFrame(rows)


def ucet(T, aktivni, dny, nx=1.0, swap=True):
    """Denní řady (hrubě, čistě, nejhorší průběh) po dnech výstupu; dny bez pozice 0. Navazující pozice platí jen změnu."""
    w = T.w0.values * aktivni
    hr = pd.Series(0.0, index=dny); ci = hr.copy(); wo = hr.copy()
    navaz_p = np.r_[False, (T.vstup.values[1:] == T.den.values[:-1])]; navaz_n = np.r_[navaz_p[1:], False]
    for j in range(len(T)):
        if w[j] == 0:
            continue
        t = T.iloc[j]; pred = w[j - 1] if navaz_p[j] else 0.0
        vst = abs(w[j] - pred) * NAKLAD / t.raw_v * nx
        vys = 0.0 if (navaz_n[j] and w[j + 1] != 0) else abs(w[j]) * NAKLAD / t.raw_x * nx
        sw = (abs(w[j]) * (SWAP_L if w[j] > 0 else SWAP_S) * (3 if t.stred else 1) * nx) if swap else 0.0
        g = w[j] * t.y
        hr[t.den] = g; ci[t.den] = g - vst - vys - sw
        wo[t.den] = min(ci[t.den], w[j] * (t.dn if w[j] > 0 else t.up) - vst - sw)
    return hr, ci, wo


def sh(x):
    x = np.asarray(x, float); s = x.std(ddof=1)
    return round(float(x.mean() / s * np.sqrt(252)), 3) if s > 0 else 0.0


def nw(y, X, L=5):
    X = np.column_stack([np.ones(len(y))] + list(X)); y = np.asarray(y, float)
    b = np.linalg.lstsq(X, y, rcond=None)[0]; u = X * (y - X @ b)[:, None]
    S = u.T @ u
    for l in range(1, L + 1):
        G = u[l:].T @ u[:-l]; S += (1 - l / (L + 1)) * (G + G.T)
    A = np.linalg.inv(X.T @ X)
    return b, b / np.sqrt(np.diag(A @ S @ A))


def sklon(r, y):
    return float(np.cov(r, y)[0, 1] / np.var(r, ddof=1)) if len(r) > 2 else np.nan


def mechanismus(T, perm=10_000, blok=20):
    z = (T.gex < 0).values; r, y = T.r.values, T.y.values
    a, b = sklon(r[z], y[z]), sklon(r[~z], y[~z]); rng = np.random.default_rng(1); bl = np.array_split(np.arange(len(z)), max(1, len(z) // blok)); d = []
    for _ in range(perm):
        zz = z[np.concatenate([bl[k] for k in rng.permutation(len(bl))])]
        d.append(sklon(r[zz], y[zz]) - sklon(r[~zz], y[~zz]))
    return a, b, float((np.sum(np.array(d) <= a - b) + 1) / (perm + 1))


def hodnot(T, dny, f1=None, fw=None, mc=None):
    """Všechna kritéria kromě DSR. f1/fw = denní čistá řada a nejhorší průběh S14f."""
    neg = (T.gex < 0).values.astype(float)
    h, c, wo = ucet(T, neg, dny); _, c2, _ = ucet(T, neg, dny, 2.0); _, cs, _ = ucet(T, neg, dny, 1.0, False)
    bh, _, _ = ucet(T, np.ones(len(T)), dny); nq = pd.Series(0.0, index=dny); nq[T.den.values] = T.y.values
    o = c[c.index >= OOS]; i = c[c.index < OOS]
    akt = T[(neg > 0) & (T.w0 != 0)]; ao = akt[akt.den >= OOS]
    _, t = nw(c.values, [bh.values, nq.values]); m = c.index >= OOS
    bo, to = nw(c.values[m], [bh.values[m], nq.values[m]]); b, _ = nw(c.values, [bh.values, nq.values])
    a, d, p = mechanismus(T); To = T[T.den >= OOS]; z = To.gex < 0
    ao_s, do_s = sklon(To.r[z].values, To.y[z].values), sklon(To.r[~z].values, To.y[~z].values)
    lo = c.where(pd.Series(T.w0.values * neg, index=T.den.values).reindex(dny).fillna(0) > 0, 0.0)
    res = dict(noci_celkem=len(akt), noci_oos=len(ao), noci_oos_pol=[int((ao.den <= PUL).sum()), int((ao.den > PUL).sum())],
               sharpe_oos=sh(o), pol1=sh(o[:PUL]), pol2=sh(o[PUL + pd.Timedelta(days=1):]), sharpe_is=sh(i), sharpe_oos_2x=sh(c2[m]),
               sharpe_oos_hrube=sh(h[m]), sharpe_is_hrube=sh(h[~m]), sharpe_oos_bez_swapu=sh(cs[m]), bez_gex_oos_hrube=sh(bh[m]), bez_gex_is_hrube=sh(bh[~m]),
               bp_noc_oos_hrube=round(float((ao.w0 * ao.y).sum() / ao.w0.abs().sum() * 1e4), 2) if len(ao) else None,
               alfa_bp_den=round(b[0] * 1e4, 3), alfa_t=round(t[0], 2), alfa_oos_bp_den=round(bo[0] * 1e4, 3), alfa_oos_t=round(to[0], 2),
               sklon_neg=round(a, 4), sklon_poz=round(d, 4), p_mech=round(p, 4), sklon_neg_oos=round(ao_s, 4), sklon_poz_oos=round(do_s, 4),
               long_oos=sh(lo[m]), short_oos=sh((c - lo)[m]), nejhorsi_noc_pct=round(float(wo.min() * 100), 2),
               roky={int(y): round(float(g.sum() * 100), 2) for y, g in c.groupby(c.index.year)})
    k = dict(k1=res["sharpe_oos"] >= .5 and res["pol1"] > 0 and res["pol2"] > 0, k2=res["sharpe_is"] > 0, k3=res["sharpe_oos_2x"] >= .3,
             k4=t[0] >= 1.65 and bo[0] > 0, k5=a < 0 and a < d and p < .05 and ao_s < 0 and ao_s < do_s)
    if f1 is not None:
        fo = f1.reindex(o.index).fillna(0); s = fo + o; res["kor_s14f"] = round(float(np.corrcoef(fo, o)[0, 1]), 3)
        res["s14f_oos"] = sh(fo); res["soucet_oos"] = sh(s); k["k6"] = res["kor_s14f"] <= .3 and res["soucet_oos"] > res["s14f_oos"]
        sd = fo.std(); w1 = fw.reindex(o.index).fillna(0); wo_o = wo[m]; one = np.ones(len(o), np.int64)
        af = (w1 != 0).values.astype(np.int64); asu = ((w1 != 0) | (o != 0)).values.astype(np.int64)
        A = mc(fo.values / sd, w1.values / sd, af, .0125, .0075, 20000, 1, False, False)
        B = mc(s.values / sd, (w1 + wo_o).values / sd, asu, .0125, .0075, 20000, 1, False, False)
        res["ftmo_rok_s14f"], res["ftmo_rok_soucet"] = round(A[1] * 100, 1), round(B[1] * 100, 1)
        res["poruseni_s14f"], res["poruseni_soucet"] = round(A[3], 2), round(B[3], 2)
        k["k7"] = bool(B[1] >= A[1] and B[3] <= A[3] and wo.min() > -.03)
    res["krit"] = {x: bool(v) for x, v in k.items()}
    res["malo"] = len(ao) < 100 or min(res["noci_oos_pol"]) < 30
    return res, o


def main():
    import test_s14_noise_area as S, test_s14f, strazce_dat as SD, challenge_do_roka as C, ftmo_soulad_s14f as FS  # noqa: E401,F401
    S.OOS_END = KONEC; S.den_obchody = test_s14f.den_obchody
    fg, fv = Path(os.environ["S27_GEX"]), Path(os.environ["S27_VIX"])
    gex = pd.read_csv(fg, parse_dates=["date"]).set_index("date").gex[:KONEC]
    vx = pd.read_csv(fv); vix = pd.Series(vx.CLOSE.values, index=pd.to_datetime(vx.DATE))[:KONEC]
    SD.otevri("nq_1m", "IS", None, "S27"); SD.otevri("nq_1m", "OOS", PREREG, "S27")
    D = S.matice(S.nacti()); dny, O, H, L, C_, V, CR, KON = D
    full = pd.read_parquet(S.DATA, columns=["l", "h", "kontrakt"]).loc[:"2025-11-30"]
    casy = pd.DatetimeIndex([d + pd.Timedelta(hours=15, minutes=59) for d in dny]).tz_localize("America/New_York").tz_convert("UTC")
    ix = full.index.searchsorted(casy.as_unit(full.index.unit) if full.index.tz is not None else casy.tz_localize(None))
    lo = [full.l.values[a:b].min() if b > a else np.nan for a, b in zip(ix[:-1], ix[1:])] + [np.nan]
    hi = [full.h.values[a:b].max() if b > a else np.nan for a, b in zip(ix[:-1], ix[1:])] + [np.nan]
    sv = {pd.Timestamp(x) for y in range(2009, 2028) for x in FS.svatky_nyse(y)}
    T = tabulka(dny, C_[:, 384], C_[:, 389], O[:, 389], CR[:, 389], KON, gex.to_dict(), vix.to_dict(), lo, hi, sv)
    T = T[T.vstup >= OD].reset_index(drop=True); d12 = dny[dny >= OD]
    f, _ = S.beh(D, naklad_x=NAKLAD / 0.375)
    res, o = hodnot(T, d12, f.lev * f.ciste, f.lev * f.worst, C.mc)
    gz = {d: g for d, g in zip(gex.index[1:], gex.values[:-1])}  # info: GEX zpožděný o další den
    T2 = T.assign(gex=[gz.get(x, np.nan) for x in [dny[dny.get_loc(v) - 1] for v in T.vstup]]).dropna(subset=["gex"]).reset_index(drop=True)
    res["info_gex_zpozdeny_oos"] = sh(ucet(T2, (T2.gex < 0).values.astype(float), d12)[1][lambda x: x.index >= OOS])
    res["povolenych_noci"] = len(T); res["posledni_den"] = str(dny[-1].date())
    res["sha256"] = {"gex": hashlib.sha256(fg.read_bytes()).hexdigest(), "vix": hashlib.sha256(fv.read_bytes()).hexdigest()}
    res["strazce"] = SD.zapis("S27", "nq_1m", "OOS", PREREG, o.values); res["krit"]["k8"] = bool(res["strazce"]["dsr"] >= .95)
    res["verdikt"] = "NEROZHODNUTO" if res["malo"] else ("KANDIDÁT" if all(res["krit"].values()) else "NEPROŠLO")
    o.to_csv(K / "vysledky/s27_dny.csv", header=["ciste"])
    (K / "vysledky/s27_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
