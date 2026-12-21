"""Test S20: S14f na Nikkei 225 (NKD) v tokijské seanci 9:00–15:00. Prereg docs/strategie-s20-prereg.md. Přes strážce dat."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import strazce_dat as SD  # noqa: E402
import test_s14c as s14c  # noqa: E402  (boot_p)

DATA = "/mnt/project-files/data/s20/nkd_1m_2010_2026.parquet"
PREREG = "docs/strategie-s20-prereg.md"
START = 540; TICK = 5.0
SEANCE = {"15:00": (900, list(range(570, 871, 30))), "15:30": (930, list(range(570, 901, 30)))}
KONEC, DEC = SEANCE["15:00"]
OD, DO = pd.Timestamp("2013-01-01"), pd.Timestamp("2025-11-30")


def nacti(do, konec=None):
    konec = konec or KONEC
    m = pd.read_parquet(DATA).set_index("ts_event"); m.index = pd.DatetimeIndex(m.index)
    tk = m.index.tz_convert("Asia/Tokyo"); mins = tk.hour * 60 + tk.minute
    keep = (tk.dayofweek < 5) & (mins >= START) & (mins < konec)
    m = m[keep]; tk = tk[keep]
    m = m.assign(den=tk.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[(m.den <= do) & (m.den >= OD - pd.Timedelta(days=60))]


def matice(m, konec=None):
    idx = np.arange(START, konec or KONEC); n = len(idx)
    dny, O, H, L, C, V, KON, TR = [], [], [], [], [], [], [], []
    for d, g in m.groupby("den", sort=True):
        if len(g) < 150 or g.mn.values[0] > START + 5 or g.instrument_id.nunique() > 1:
            continue
        g = g.set_index("mn").reindex(idx); TR.append(g.close.notna().values)
        g["close"] = g.close.ffill().bfill()
        for c in ("open", "high", "low"):
            g[c] = g[c].fillna(g.close)
        g["volume"] = g.volume.fillna(0)
        dny.append(d); O.append(g.open.values); H.append(g.high.values); L.append(g.low.values); C.append(g.close.values)
        V.append(g.volume.values); KON.append(g.instrument_id.dropna().iloc[0])
    return pd.DatetimeIndex(dny), np.array(O), np.array(H), np.array(L), np.array(C), np.array(V, float), KON, np.array(TR)


def den(o, h, l, c, v, tr, sig, pc, ticky, dec):
    """S14f cílová pozice (kopie logiky scripts/test_s14f.py, jiné časy)."""
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    last = len(c) - 1; poz = 0; vst = 0.0; vi = 0; kh = kn = worst = 0.0; ob = []

    def zavri(ie, px):
        nonlocal poz, kh, kn, worst
        seg = l[vi:ie + 1] if poz == 1 else h[vi:ie + 1]
        worst = min(worst, kn + ((seg / vst - 1) * poz).min() - ticky * TICK / vst)
        g = (px / vst - 1) * poz; cost = 2 * ticky * TICK / vst
        kh += g; kn += g - cost; ob.append((poz, g, g - cost)); poz = 0

    for T in dec:
        k = T - START - 1; px = c[k]; ex = min(k + 1, last)
        if not tr[k]:
            continue  # v minutě rozhodnutí nebyl obchod → pozice beze změny (soud S20)
        cil = 1 if px > max(ub[k], vwap[k]) else (-1 if px < min(lb[k], vwap[k]) else 0)
        if cil != poz:
            if poz != 0:
                zavri(ex, o[ex])
            if cil != 0:
                poz = cil; vst = o[ex]; vi = ex
    if poz != 0:
        zavri(last, c[last])
    return kh, kn, min(worst, kn), ob


def beh(D, ticky=1.5, dec=None):
    dny, O, H, L, C, V, KON, TR = D; nd = len(dny); dec = dec or DEC
    rel = np.where(TR, np.abs(C / O[:, :1] - 1), np.nan)  # σ jen z minut s obchodem
    dret = np.full(nd, np.nan)
    dret[1:] = np.where(np.array([KON[i] == KON[i - 1] for i in range(1, nd)]), C[1:, -1] / C[:-1, -1] - 1, np.nan)
    rows = []
    for i in range(15, nd):
        if KON[i] != KON[i - 1] or dny[i] < OD or (dny[i] - dny[i - 14]).days > 40:
            continue
        x = dret[i - 14:i]; x = x[~np.isnan(x)]
        if len(x) < 10:
            continue
        sd = x.std(ddof=1); lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
        sig = np.nanmean(rel[i - 14:i], 0); sig = np.where(np.isnan(sig), np.nanmean(sig), sig)
        kh, kn, w, ob = den(O[i], H[i], L[i], C[i], V[i], TR[i], sig, C[i - 1, -1], ticky, dec)
        rows.append(dict(den=dny[i], objem=V[i].sum(), cena=C[i, -1], r=lev * kn, rh=lev * kh, w=lev * w, n=len(ob), lev=lev,
                         long=sum(lev * t[2] for t in ob if t[0] == 1), short=sum(lev * t[2] for t in ob if t[0] == -1)))
    return pd.DataFrame(rows).set_index("den")


def sh(x):
    x = np.asarray(x, float); return float(x.mean() / x.std(ddof=1) * np.sqrt(252)) if len(x) > 2 else float("nan")


def main():
    od, do = SD.otevri("nkd_1m", "OOS", PREREG, "S20")
    D = matice(nacti(DO))
    d = beh(D); d2 = beh(D, 3.0)
    r = d.r; a = r[r.index.year <= 2018]; b = r[r.index.year >= 2019]
    nq = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den")
    nq = (nq.lev * nq.ciste); nq = nq[(nq.index >= OD) & (nq.index <= DO)]
    spol = pd.concat([r, nq], axis=1, keys=["nk", "nq"]).dropna()
    res = dict(dni=len(r), obchodu_den=round(d.n.mean(), 2), sharpe=round(sh(r), 3), sharpe_hrube=round(sh(d.rh), 3),
               sharpe_2013_2018=round(sh(a), 3), sharpe_2019_2025=round(sh(b), 3), sharpe_2x_naklady=round(sh(d2.r), 3),
               korelace_nq=round(float(spol.nk.corr(spol.nq)), 3),
               korelace_nq_t_minus_1=round(float(r.corr(nq.shift(1).reindex(r.index))), 3),
               korelace_nq_t_plus_1=round(float(r.corr(nq.shift(-1).reindex(r.index))), 3), p_boot=s14c.boot_p(r.values, np.zeros(len(r))),
               long_sharpe=round(sh(d.long), 3), short_sharpe=round(sh(d.short), 3),
               roky={int(y): round(sh(g), 2) for y, g in r.groupby(r.index.year)})
    res["naklad_bp_strana"] = {"2013_2018": round(float((1.5 * TICK / d.cena[d.index.year <= 2018]).mean() * 1e4), 2),
                               "2019_2025": round(float((1.5 * TICK / d.cena[d.index.year >= 2019]).mean() * 1e4), 2)}
    q = pd.qcut(d.objem, 3, labels=["nizky", "stredni", "vysoky"])
    res["sharpe_podle_objemu"] = {str(k): round(sh(g), 2) for k, g in r.groupby(q, observed=True)}
    D2 = matice(nacti(DO, SEANCE["15:30"][0]), SEANCE["15:30"][0])
    res["sharpe_seance_1530"] = round(sh(beh(D2, dec=SEANCE["15:30"][1]).r), 3)
    for tk in (0.5, 1.0, 2.0, 3.0):
        res[f"sharpe_{tk}_ticku"] = round(sh(beh(D, tk).r), 3)
    s = res
    res["krit"] = dict(k1=s["sharpe"] > 0 and s["sharpe_2013_2018"] > 0 and s["sharpe_2019_2025"] > 0,
                       k2=s["sharpe_2x_naklady"] > 0, k3=max(abs(s["korelace_nq"]), abs(s["korelace_nq_t_minus_1"]), abs(s["korelace_nq_t_plus_1"])) < 0.2,
                       k4=s["p_boot"] < 0.10)
    res["krit"]["k1"] = s["sharpe"] >= 0.3 and s["sharpe_2013_2018"] > 0 and s["sharpe_2019_2025"] > 0
    res["krehke"] = s["sharpe"] - s["sharpe_seance_1530"] > 0.3
    if all(res["krit"].values()):
        w = 1 / spol.std(); port = (spol * w).sum(1) / w.sum()
        res["portfolio"] = dict(sharpe_nq=round(sh(spol.nq), 3), sharpe_port=round(sh(port), 3))
        port.to_csv(K / "vysledky/s20_portfolio_dny.csv")
    SD.otevri("nkd_1m", "OOS", PREREG, "S20-seance1530")
    SD.zapis("S20-seance1530", "nkd_1m", "OOS", PREREG, beh(D2, dec=SEANCE["15:30"][1]).r.values)
    res["strazce"] = SD.zapis("S20", "nkd_1m", "OOS", PREREG, r.values)
    st = res["strazce"]["verdikt"]
    res["status"] = ("KANDIDÁT" if all(res["krit"].values()) and not res["krehke"] else "NEPROŠLO") if st != "PROŠLO" else \
        ("PROŠLO" if all(res["krit"].values()) and not res["krehke"] else "NEPROŠLO")
    d.to_csv(K / "vysledky/s20_dny.csv")
    (K / "vysledky/s20_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
