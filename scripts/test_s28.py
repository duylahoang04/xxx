"""Test S28: návrat dolaru kolem denních fixingů (EUR/USD, USD/JPY, GBP/USD). Prereg docs/strategie-s28-prereg.md.
python3 scripts/test_s28.py is   = jen 2012–2019 (ladění)      python3 scripts/test_s28.py   = ostrý test (jednou)"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
PREREG = "docs/strategie-s28-prereg.md"; DATA = "/mnt/project-files/data/s28/"
IS_KONEC = pd.Timestamp("2019-12-31"); OOS = pd.Timestamp("2020-01-01"); PUL = pd.Timestamp("2023-06-30"); KONEC = pd.Timestamp("2026-11-13")
# pár, okno, směr v páru, náklad na otevření+zavření v bp (spread HistData 10/2026 + komise FTMO 5 USD/lot + skluz 0,1; ODHAD)
NOHY = [("usdjpy", "T", -1, .85), ("eurusd", "E", -1, .80), ("usdjpy", "E", +1, .85), ("gbpusd", "E", -1, .85)]
CIL = 0.0025; MAXP = 3.0


def casy(dny, posun=0):
    """Začátek a konec oken v UTC. T: Tokio 9:55 -> 2:00 NY. E: 2:00 NY -> fixing ECB (14:15 SEČ, od 7/2016 14:00)."""
    def u(hod, tz):
        return (pd.DatetimeIndex(dny + pd.to_timedelta(hod, unit="h")).tz_localize(tz).tz_convert("UTC") + pd.Timedelta(minutes=posun))
    t, n = u(np.full(len(dny), 9 + 55 / 60), "Asia/Tokyo"), u(np.full(len(dny), 2.0), "America/New_York")
    e = u(np.where(dny < pd.Timestamp("2016-07-01"), 14.25, 14.0), "Europe/Berlin")
    return dict(T=(t, n), E=(n, e))


def noha(d, a, b, smer):
    """Výnos nohy v páru a nejhorší průběh (minutová low/high) na jednotkovou pozici."""
    o, lo, hi = d.o.values, d.l.values, d.h.values
    i, j = d.index.searchsorted(a.round("min")), d.index.searchsorted(b.round("min")); n = len(d); r = np.full(len(a), np.nan); w = r.copy()
    lim = pd.Timedelta("5min")
    for k in range(len(a)):
        if j[k] >= n or i[k] >= j[k] or d.index[i[k]] - a[k] > lim or d.index[j[k]] - b[k] > lim:
            continue
        p = o[i[k]]; r[k] = smer * (o[j[k]] / p - 1)
        w[k] = (lo[i[k]:j[k]].min() / p - 1) if smer > 0 else (1 - hi[i[k]:j[k]].max() / p)
    return r, w


def ucet(od, do, nx=1.0, filtr=True, posun=0, zpozdeni=0):
    dny = pd.bdate_range(od, do); okna = casy(dny, posun + zpozdeni); D = {}
    h = pd.Series(0.0, index=dny); c = h.copy(); wo = h.copy(); nb = pd.Series(0, index=dny); det = {}
    for par, ok, smer, nk in NOHY:
        if par not in D:
            D[par] = pd.read_parquet(f"{DATA}{par}_1m_2012_2026.parquet").loc[str(od):str(do + pd.Timedelta(days=1))]
        r, w = noha(D[par], *okna[ok], smer); r = pd.Series(r, index=dny); w = pd.Series(w, index=dny)
        s = r.rolling(20, min_periods=15).std().shift(1); med = s.rolling(250, min_periods=100).median()
        akt = (s > med) if filtr else s.notna(); akt &= r.notna() & med.notna()
        q = (CIL / s).clip(upper=MAXP).where(akt, 0.0)
        g = (q * r).fillna(0); n = q * nk * 1e-4 * nx
        h += g; c += g - n; wo += (q * w).fillna(0) - n; nb += (q > 0).astype(int)
        x = r[akt] * 1e4; det[f"{par}_{ok}"] = pd.DataFrame(dict(hrube_bp=x, q=q[akt]))
    return h, c, np.minimum(wo, c), nb, det


def sh(x):
    s = x.std(ddof=1); return round(float(x.mean() / s * np.sqrt(252)), 3) if s > 0 else 0.0


def tt(x):
    return round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2)


def popis(h, c, c2, nb, det, od, do):
    a = slice(od, do); H, C, C2 = h[a], c[a], c2[a]; ob = nb[a]
    return dict(sharpe=sh(C), sharpe_hrube=sh(H), t_hrube=tt(H), sharpe_2x=sh(C2), vol_den_pct=round(float(C.std() * 100), 3), obchodu_rok=round(float(ob.sum() / len(ob) * 252)),
                dni_s_obchodem_pct=round(float((ob > 0).mean() * 100)), roky={int(y): round(float(g.sum() * 100), 2) for y, g in C.groupby(C.index.year)},
                nohy={k: f"n {len(v[a])}, hrubě {v[a].hrube_bp.mean():.2f} bp, t {tt(v[a].hrube_bp)}" for k, v in det.items()})


def mesice(x):
    return x.groupby(x.index.to_period("M")).sum()


def main():
    od = pd.Timestamp("2012-01-02"); jen_is = len(sys.argv) > 1; do = IS_KONEC if jen_is else KONEC
    if not jen_is:
        import strazce_dat as SD
        SD.otevri("fx_1m", "OOS", PREREG, "S28"); SD.otevri("fx_1m", "HOLDOUT", PREREG, "S28")
    h, c, wo, nb, det = ucet(od, do); _, c2, *_ = ucet(od, do, 2.0); bh, bc, *_ = ucet(od, do, filtr=False)
    od1 = pd.Timestamp("2013-01-01")
    res = dict(IS=popis(h, c, c2, nb, det, od1, IS_KONEC), IS_bez_filtru=[sh(bh[od1:IS_KONEC]), sh(bc[od1:IS_KONEC])],
               IS_posun={p: sh(ucet(od, IS_KONEC, posun=p)[0][od1:]) for p in (-120, -60, 60, 120)}, IS_zpozdeni5=sh(ucet(od, IS_KONEC, zpozdeni=5)[1][od1:]))
    if jen_is:
        print(json.dumps(res, indent=1, ensure_ascii=False)); return
    import test_s14_noise_area as S, test_s14f, challenge_do_roka as M  # noqa: E401
    import ftmo_soulad_s14f  # noqa: F401
    S.OOS_END = KONEC; S.den_obchody = test_s14f.den_obchody
    f, _ = S.beh(S.matice(S.nacti()), naklad_x=0.975 / 0.375); f1 = f.lev * f.ciste; fw = np.minimum(f.lev * f.worst, f1)
    o, oh, o2 = c[OOS:], h[OOS:], c2[OOS:]
    res["OOS"] = popis(h, c, c2, nb, det, OOS, KONEC); res["OOS"].update(pol1=sh(o[:PUL]), pol2=sh(o[PUL + pd.Timedelta(days=1):]), bez_filtru=[sh(bh[OOS:]), sh(bc[OOS:])],
        posun={p: sh(ucet(od, KONEC, posun=p)[0][OOS:]) for p in (-120, -60, 60, 120)}, zpozdeni5=sh(ucet(od, KONEC, zpozdeni=5)[1][OOS:]))
    # portfolio: S28 na polovinu volatility S14f, měřítko jen z let 2013–2019
    i = f1[od1:IS_KONEC].index; kk = 0.5 * f1[i].std() / c.reindex(i).fillna(0).std(); dny = f1[OOS:].index
    a, b = f1.reindex(dny), kk * c.reindex(dny).fillna(0); z = a + b; ma, mb, mz = mesice(a), mesice(b), mesice(z)
    p = dict(meritko=round(float(kk), 2), kor=round(float(np.corrcoef(a, b)[0, 1]), 3), s14f=sh(a), s28=sh(b), soucet=sh(z), ztratove_mesice=[int((ma < 0).sum()), int((mz < 0).sum()), len(ma)],
             s28_v_ztratovych_mesicich_pct=round(float(mb[ma < 0].mean() * 100), 3), prum_ztratovy_mesic=[round(float(ma[ma < 0].mean() * 100), 2), round(float(mz[ma < 0].mean() * 100), 2)])
    kz = f1[i].std() / (f1[i] + kk * c.reindex(i).fillna(0)).std(); p["cinitel_na_vol_s14f"] = round(float(kz), 3)
    sd = a.std(); wa = fw.reindex(dny); wb = kk * wo.reindex(dny).fillna(0); e = np.ones(len(dny), np.int64)
    A = M.mc(a.values / sd, wa.values / sd, e, .0125, .0075, 20000, 1, False, False); B = M.mc(kz * z.values / sd, kz * (wa + wb).values / sd, e, .0125, .0075, 20000, 1, False, False)
    p.update(ftmo_rok=[round(A[1] * 100, 1), round(B[1] * 100, 1)], poruseni=[round(A[3], 2), round(B[3], 2)]); res["portfolio"] = p
    s = 0.01 / f1[:pd.Timestamp("2018-12-31")].std()  # rok 2026 při 1 % denní volatility S14f jako v reportu
    res["rok2026_pct"] = {str(m): [round(float(x * s * 100), 2) for x in (ma[m], mb[m], mz[m])] for m in ma.index if m.year == 2026}
    j = slice("2026-01-01", "2026-11-13"); res["rok2026"] = dict(sharpe=[sh(a[j]), sh(b[j]), sh(z[j])], s28_samotna=sh(c[j]), obchodu=int(nb[j].sum()),
        maxdd=[round(float(((1 + x[j] * s).cumprod() / (1 + x[j] * s).cumprod().cummax() - 1).min() * 100), 2) for x in (a, b, z)])
    pos = (ucet(od, KONEC, posun=-120)[0][OOS:] + ucet(od, KONEC, posun=120)[0][OOS:]) / 2; roz = (oh - pos).values; rng = np.random.default_rng(1)
    st = rng.integers(0, len(roz) - 20, (10000, len(roz) // 20)); res["OOS"]["p_mech"] = round(float(np.mean(np.lib.stride_tricks.sliding_window_view(roz, 20).mean(1)[st].mean(1) <= 0)), 4)
    dd = lambda x: round(float(((1 + x).cumprod() / (1 + x).cumprod().cummax() - 1).min() * 100), 2); res["OOS"]["maxdd_pct"] = dd(o)
    O = res["OOS"]; res["strazce"] = SD.zapis("S28", "fx_1m", "OOS", PREREG, o.values)
    res["krit"] = {k: bool(v) for k, v in dict(k1=O["sharpe"] >= .5 and O["pol1"] > 0 and O["pol2"] > 0, k2=O["t_hrube"] >= 2, k3=O["sharpe_2x"] > 0, k4=O["sharpe_hrube"] > max(O["posun"].values()) and O["p_mech"] < .05,
        k5=abs(p["kor"]) <= .2 and p["soucet"] > p["s14f"], k6=p["ztratove_mesice"][1] <= p["ztratove_mesice"][0] - 3 and p["s28_v_ztratovych_mesicich_pct"] > 0,
        k7=p["ftmo_rok"][1] >= p["ftmo_rok"][0] and p["poruseni"][1] <= p["poruseni"][0], k8=res["strazce"]["dsr"] >= .95).items()}
    for zn in ("OOS", "HOLDOUT"):
        SD.oznac_videno("fx_1m", zn, "S28 22. 12. 2026")
    pd.DataFrame(dict(hrube=h, ciste=c, worst=wo, n=nb)).to_csv(K / "vysledky/s28_dny.csv")
    (K / "vysledky/s28_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False)); print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
