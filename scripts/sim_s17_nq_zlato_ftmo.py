"""Simulace (NE nový verdikt): pravidla S14 „pásmo šumu“ beze změny na NQ + zlato GC, 1/2020–11/2025, velikost pro FTMO.
Duy 20. 12. 2026: „kolik bychom měli na 1 mil. USD ve FTMO účtech, měsíčně, denní propad průměr a max“.
Holdout 12/2025+ se nečte. Zlato: denní seance COMEX 8:20–13:30 ET (ODHAD volby oken: rozhodování 9:00..13:00 po 30 min,
stejná logika jako NQ 10:00..15:30), tick 0.10, náklad 1,5 ticku na stranu jako u NQ.
Spuštění: python scripts/sim_s17_nq_zlato_ftmo.py  (GC: /mnt/project-files/data/s17/gc_1m.parquet)
"""
import json, os, sys
from pathlib import Path
import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14

OUT = K / "vysledky"
GC = os.environ.get("GC_PARQUET", "/mnt/project-files/data/s17/gc_1m.parquet")
OD = pd.Timestamp("2020-01-01"); DO = pd.Timestamp("2025-11-30")
TRHY = {"NQ": dict(start=570, konec=960, dec=list(range(600, 931, 30)), tick=0.25),
        "GC": dict(start=500, konec=810, dec=list(range(540, 781, 30)), tick=0.10)}
TICKY = 1.5


def nacti_gc():
    m = pd.read_parquet(GC)
    if "ts_event" in m.columns:
        m = m.set_index("ts_event")
    m = pd.DataFrame({"o": m.open, "h": m.high, "l": m.low, "c": m.close, "v": m.volume, "c_raw": m.close,
                      "kontrakt": m.instrument_id}, index=pd.DatetimeIndex(m.index))
    if m.index.tz is None:
        m.index = m.index.tz_localize("UTC")
    return m


def priprav(m, p):
    ny = m.index.tz_convert("America/New_York")
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= p["start"]) & (mins < p["konec"])
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    m = m[(m.den <= DO) & (m.den >= OD - pd.Timedelta(days=60))]
    n = p["konec"] - p["start"]; idx = np.arange(p["start"], p["konec"])
    dny, O, H, L, C, V, KON = [], [], [], [], [], [], []
    for d, g in m.groupby("den", sort=True):
        if len(g) < 0.9 * n or g.mn.values[0] > p["start"] + 2:
            continue
        g = g.set_index("mn").reindex(idx)
        g["c"] = g.c.ffill().bfill()
        for col in ("o", "h", "l"):
            g[col] = g[col].fillna(g.c)
        g["v"] = g.v.fillna(0)
        dny.append(d); O.append(g.o.values); H.append(g.h.values); L.append(g.l.values); C.append(g.c.values)
        V.append(g.v.values); k = g.kontrakt.dropna(); KON.append((k.iloc[0], k.iloc[-1]))
    return pd.DatetimeIndex(dny), np.array(O), np.array(H), np.array(L), np.array(C), np.array(V, float), KON


def den(o, h, l, c, v, sig, pc, p):
    """Pravidla S14: vstup nad horní / pod dolní hranicí, výstup při návratu pod max(hranice, VWAP), konec seance."""
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v)
    vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    n = len(c); poz = 0; vst = 0.0; vi = 0; kn = 0.0; worst = 0.0; obch = []
    for T in p["dec"]:
        k = T - p["start"] - 1; px = c[k]; ex = min(k + 1, n - 1)
        if poz != 0 and ((poz == 1 and px < max(ub[k], vwap[k])) or (poz == -1 and px > min(lb[k], vwap[k]))):
            seg = l[vi:ex + 1] if poz == 1 else h[vi:ex + 1]
            worst = min(worst, kn + ((seg / vst - 1) * poz).min())
            g = (o[ex] / vst - 1) * poz - 2 * TICKY * p["tick"] / vst; kn += g; obch.append(g); poz = 0
        if poz == 0 and T <= p["dec"][-1]:
            if px > ub[k]: poz, vst, vi = 1, o[ex], ex
            elif px < lb[k]: poz, vst, vi = -1, o[ex], ex
    if poz != 0:
        seg = l[vi:] if poz == 1 else h[vi:]
        worst = min(worst, kn + ((seg / vst - 1) * poz).min())
        g = (c[-1] / vst - 1) * poz - 2 * TICKY * p["tick"] / vst; kn += g; obch.append(g)
    return kn, min(worst, kn), obch


def beh(D, p):
    dny, O, H, L, C, V, KON = D
    rel = np.abs(C / O[:, :1] - 1); nd = len(dny)
    dret = np.full(nd, np.nan)
    same = np.array([KON[i][0] == KON[i - 1][1] for i in range(1, nd)])
    dret[1:] = np.where(same, C[1:, -1] / C[:-1, -1] - 1, np.nan)
    rows = []
    for i in range(15, nd):
        if KON[i][0] != KON[i - 1][1] or KON[i][0] != KON[i][1] or dny[i] < OD:
            continue
        x = dret[i - 14:i]; x = x[~np.isnan(x)]
        if len(x) < 10 or (dny[i] - dny[i - 14]).days > 40:
            continue
        sd = x.std(ddof=1); lev = min(4.0, 0.02 / sd)
        r, w, ob = den(O[i], H[i], L[i], C[i], V[i], rel[i - 14:i].mean(0), C[i - 1, -1], p)
        rows.append(dict(den=dny[i], r=lev * r, w=lev * w, n=len(ob), win=sum(g > 0 for g in ob)))
    return pd.DataFrame(rows).set_index("den")


def ucty(r, w, mesic):
    """10 stejných účtů obchoduje totéž -> stačí jeden. Účet padne při denní ztrátě 3 % počátečního kapitálu (i průběžné)
    nebo 10 % od startu. Zisk se na konci měsíce vybírá (bez složeného úročení). Po pádu nový účet (počítáme pády)."""
    E = 1.0; pady = 0; nejniz = 1.0
    for i, (ri, wi) in enumerate(zip(r, w)):
        if E * wi <= -0.03 or E * (1 + wi) <= 0.90:
            pady += 1; E = 1.0; continue
        E *= 1 + ri; nejniz = min(nejniz, E)
        if i + 1 < len(mesic) and mesic[i + 1] != mesic[i] and E > 1:
            E = 1.0
    return pady, round((1 - nejniz) * 100, 2)


def ftmo(r, w):
    akt = (r != 0).values; out = {}
    for nm, okno in (("6_mesicu", 126), ("1_rok", 252), ("bez_limitu_5let", 1260)):
        a = s14.mc_ftmo(r.values, w.values, akt, 20000, 20, okno, 7)
        b = s14.mc_ftmo((r - r.mean()).values, (w - r.mean()).values, akt, 20000, 20, okno, 7)
        out[nm] = f"{a*100:.1f} % (bez výhody {b*100:.1f} %)"
    return out


def statistiky(r, w, ucet):
    eq = (1 + r).cumprod(); dd = 1 - eq / eq.cummax()
    mes = (1 + r).groupby(r.index.to_period("M")).prod() - 1
    rok = (1 + r).groupby(r.index.year).prod() - 1
    ztr = r[r < 0]
    # délka nejdelšího propadu v obchodních dnech
    pod = (dd > 0).astype(int); delka = (pod.groupby((pod == 0).cumsum()).cumsum()).max()
    return dict(
        rocne_pct=round(float(eq.iloc[-1] ** (252 / len(r)) - 1) * 100, 2),
        mesicne_prumer_usd=round(float(mes.mean() * ucet)), mesicne_median_usd=round(float(mes.median() * ucet)),
        nejlepsi_mesic_usd=round(float(mes.max() * ucet)), nejhorsi_mesic_usd=round(float(mes.min() * ucet)),
        zelene_mesice=f"{int((mes > 0).sum())}/{len(mes)}",
        denni_ztrata_prumer_usd=round(float(ztr.mean() * ucet)), denni_ztrata_max_usd=round(float(r.min() * ucet)),
        denni_prubezna_max_usd=round(float(w.min() * ucet)),
        dny_horsi_nez_1pct=int((w < -0.01).sum()), dny_horsi_nez_3pct=int((w <= -0.03).sum()),
        max_propad_pct=round(float(dd.max()) * 100, 2), max_propad_usd=round(float(dd.max() * ucet)),
        nejdelsi_propad_dni=int(delka), zelene_dny_pct=round(float((r > 0).mean()) * 100, 1),
        sharpe=round(s14.sharpe(r), 2), t=round(s14.tstat(r), 2),
        roky_usd={str(k): round(float(v * ucet)) for k, v in rok.items()},
        mesice_usd={str(k): round(float(v * ucet)) for k, v in mes.items()},
        pady_uctu_100k=ucty(r.values, w.values, r.index.month.values)[0],
        nejhlubsi_pod_start_pct=ucty(r.values, w.values, r.index.month.values)[1],
        ftmo=ftmo(r, w))


def main():
    res = {}
    m = pd.read_parquet(s14.DATA); m = m[["o", "h", "l", "c", "v", "kontrakt"]]
    m2 = m; g2 = nacti_gc()
    bn = beh(priprav(m, TRHY["NQ"]), TRHY["NQ"])
    bg = beh(priprav(g2, TRHY["GC"]), TRHY["GC"])
    d = pd.concat([bn.add_prefix("nq_"), bg.add_prefix("gc_")], axis=1, sort=True).fillna(0.0)
    res["korelace_dnu_NQ_GC"] = round(float(d[["nq_r", "gc_r"]].corr().iloc[0, 1]), 3)
    res["obchody"] = {t: dict(n=int(d[f"{t}_n"].sum()), win_pct=round(float(d[f"{t}_win"].sum() / d[f"{t}_n"].sum() * 100), 1))
                      for t in ("nq", "gc")}
    plna = 0.5 * (d.nq_r + d.gc_r); plnaw = 0.5 * (d.nq_w + d.gc_w)
    res["samostatne_plna_velikost"] = {t: dict(sharpe=round(s14.sharpe(d[f"{t}_r"]), 2),
                                               rocne_pct=round(float((1 + d[f"{t}_r"]).prod() ** (252 / len(d)) - 1) * 100, 2))
                                       for t in ("nq", "gc")}
    # velikost: k násobí plnou velikost studie; varianty podle cílového max. propadu
    for nm, k in (("opatrna_k0.25", 0.25), ("stredni_k0.45_jako_S14b", 0.45), ("agresivni_k0.7", 0.7), ("plna_k1", 1.0)):
        res[nm] = statistiky(k * plna, k * plnaw, 1_000_000)
    global TICKY
    TICKY = 3.0
    bn2 = beh(priprav(m2, TRHY["NQ"]), TRHY["NQ"]); bg2 = beh(priprav(g2, TRHY["GC"]), TRHY["GC"])
    d2 = pd.concat([bn2.r, bg2.r], axis=1).fillna(0.0)
    res["naklady_2x_sharpe"] = round(s14.sharpe(0.5 * d2.sum(1)), 2)
    TICKY = 1.5
    res["obdobi"] = f"{d.index[0].date()} až {d.index[-1].date()}, {len(d)} dní"
    (OUT / "s17_sim_ftmo.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: (v if not isinstance(v, dict) or "mesice_usd" not in v else
                          {a: b for a, b in v.items() if a not in ("mesice_usd",)}) for k, v in res.items()},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
