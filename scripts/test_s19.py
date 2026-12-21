"""Test S19: S14 na zlatě GC na nových datech 2010-06..2019-10 + portfolio s NQ. Předregistrace docs/strategie-s19-prereg.md.
Motor beze změny ze scripts/sim_s17_nq_zlato_ftmo.py. Holdout 12/2025+ se nečte (DO filtr)."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import sim_s17_nq_zlato_ftmo as sim  # noqa: E402
import test_s14_noise_area as s14  # noqa: E402
import test_s14c as s14c  # noqa: E402

OUT = K / "vysledky"
GC_NOVA = "/mnt/project-files/data/s17/gc_1m_2010_2019.parquet"
NOVY = (pd.Timestamp("2010-06-06"), pd.Timestamp("2019-10-31"))
VIDENY = (pd.Timestamp("2020-01-01"), pd.Timestamp("2025-11-30"))
PUL = pd.Timestamp("2015-02-28")


ZAZNAM = []
_den_orig = sim.den


def den_zaznam(o, h, l, c, v, sig, pc, p):
    """Totéž co sim.den (stejná čísla); navíc zapíše směr a čas vstupu každého obchodu (jen informace, úprava soudu 1)."""
    r, w, ob = _den_orig(o, h, l, c, v, sig, pc, p)
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v)
    vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    poz = 0; j = 0
    for T in p["dec"]:
        k = T - p["start"] - 1; px = c[k]
        if poz != 0 and ((poz == 1 and px < max(ub[k], vwap[k])) or (poz == -1 and px > min(lb[k], vwap[k]))):
            poz = 0
        if poz == 0 and T <= p["dec"][-1]:
            if px > ub[k]: poz = 1; ZAZNAM.append((p["tick"], 1, T, ob[j] if j < len(ob) else np.nan)); j += 1
            elif px < lb[k]: poz = -1; ZAZNAM.append((p["tick"], -1, T, ob[j] if j < len(ob) else np.nan)); j += 1
    return r, w, ob


sim.den = den_zaznam


def obdobi(m_nq, m_gc, od_do, ticky=1.5):
    sim.OD, sim.DO = od_do
    sim.TICKY = ticky
    bn = sim.beh(sim.priprav(m_nq, sim.TRHY["NQ"]), sim.TRHY["NQ"])
    bg = sim.beh(sim.priprav(m_gc, sim.TRHY["GC"]), sim.TRHY["GC"])
    sim.TICKY = 1.5
    d = pd.concat([bn.add_prefix("nq_"), bg.add_prefix("gc_")], axis=1, sort=True).fillna(0.0)
    return d[(d.index >= od_do[0]) & (d.index <= od_do[1])]


def gc_nacti(cesta):
    sim.GC = cesta
    return sim.nacti_gc()


def main():
    m = pd.read_parquet(s14.DATA, columns=["o", "h", "l", "c", "v", "kontrakt", "ts_event"],
                        filters=[("ts_event", "<", pd.Timestamp("2025-12-01", tz="UTC"))])
    if "ts_event" in m.columns:
        m = m.set_index("ts_event")
    assert m.index.max() < pd.Timestamp("2025-12-01", tz="UTC")
    g_new = gc_nacti(GC_NOVA)
    g_old = gc_nacti("/mnt/project-files/data/s17/gc_1m.parquet")
    g_old = g_old[g_old.index < pd.Timestamp("2025-12-01", tz="UTC")]
    res = {}
    # velikost z videného období 2020-11/2025 (cíl 0,40 % denní vol)
    dv = obdobi(m, g_old, VIDENY)
    port_v = 0.5 * (dv.nq_r + dv.gc_r)
    k_port = 0.004 / port_v.std(); k_nq = 0.004 / dv.nq_r.std(); k_gc = 0.004 / dv.gc_r.std()
    res["videne_2020_2025"] = dict(sharpe_nq=round(s14.sharpe(dv.nq_r), 3), sharpe_gc=round(s14.sharpe(dv.gc_r), 3),
                                   sharpe_port=round(s14.sharpe(port_v), 3), korelace=round(float(dv[["nq_r", "gc_r"]].corr().iloc[0, 1]), 3),
                                   k_port=k_port, k_nq=k_nq, k_gc=k_gc)
    d = obdobi(m, g_new, NOVY)
    d2 = obdobi(m, g_new, NOVY, ticky=3.0)
    gc = d.gc_r; nq = d.nq_r
    o = {}
    o["obdobi"] = f"{d.index[0].date()} až {d.index[-1].date()}, {len(d)} dní"
    o["gc_obchody"] = int(d.gc_n.sum()); o["gc_uspesnost_pct"] = round(float(d.gc_win.sum() / max(d.gc_n.sum(), 1) * 100), 1)
    o["sharpe_gc"] = round(s14.sharpe(gc), 3); o["t_gc"] = round(s14.tstat(gc), 2)
    o["sharpe_gc_pul1"] = round(s14.sharpe(gc[gc.index <= PUL]), 3); o["sharpe_gc_pul2"] = round(s14.sharpe(gc[gc.index > PUL]), 3)
    o["sharpe_gc_naklady_2x"] = round(s14.sharpe(d2.gc_r), 3)
    o["korelace_gc_nq"] = round(float(d[["nq_r", "gc_r"]].corr().iloc[0, 1]), 3)
    o["sharpe_nq"] = round(s14.sharpe(nq), 3)
    port = 0.5 * (nq + gc); portw = 0.5 * (d.nq_w + d.gc_w)
    o["sharpe_port"] = round(s14.sharpe(port), 3)
    akt_p = ((d.nq_n + d.gc_n) > 0).values; akt_n = (d.nq_n > 0).values
    o["ftmo_12m_port"] = float(s14.mc_ftmo((k_port * port).values, (k_port * portw).values, akt_p, 100000, 20, 252, 1))
    o["ftmo_12m_nq"] = float(s14.mc_ftmo((k_nq * nq).values, (k_nq * d.nq_w).values, akt_n, 100000, 20, 252, 1))
    o["denni_vol_port_pct"] = round(float((k_port * port).std() * 100), 3); o["denni_vol_nq_pct"] = round(float((k_nq * nq).std() * 100), 3)
    o["nejhorsi_den_port_pct"] = round(float((k_port * portw).min() * 100), 2); o["nejhorsi_den_nq_pct"] = round(float((k_nq * d.nq_w).min() * 100), 2)
    o["boot_p_gc"] = s14c.boot_p(gc.values, np.zeros(len(gc)))
    for n in (120, 150):
        o[f"dsr_gc_N{n}"] = s14.dsr(gc.values, n)[0]; o[f"dsr_port_N{n}"] = s14.dsr(port.values, n)[0]
    o["latka_N150_sharpe"] = s14.dsr(port.values, 150)[1]
    o["k_port"] = k_port; o["k_nq"] = k_nq; o["k_gc"] = k_gc
    o["info_ftmo_12m_gc_samotne"] = float(s14.mc_ftmo((k_gc * gc).values, (k_gc * d.gc_w).values, (d.gc_n > 0).values, 100000, 20, 252, 1))
    o["denni_vol_gc_pct"] = round(float((k_gc * gc).std() * 100), 3)
    o["info_sharpe_gc_naklady_ticky"] = {str(t): round(s14.sharpe(obdobi(m, g_new, NOVY, ticky=t).gc_r), 3) for t in (1.5, 3.0, 4.5, 6.0)}
    zal = sim.TRHY["GC"]["dec"]
    for nm, dec in (("minus30", list(range(510, 751, 30))), ("plus30", list(range(570, 781, 30)))):
        sim.TRHY["GC"]["dec"] = dec
        o[f"info_sharpe_gc_mrizka_{nm}"] = round(s14.sharpe(obdobi(m, g_new, NOVY).gc_r), 3)
    sim.TRHY["GC"]["dec"] = zal
    ZAZNAM.clear(); obdobi(m, g_new, NOVY)
    z = pd.DataFrame([x for x in ZAZNAM if x[0] == 0.10], columns=["tick", "smer", "T", "g"])
    o["info_gc_long_bp"] = round(float(z[z.smer == 1].g.mean() * 1e4), 2); o["info_gc_short_bp"] = round(float(z[z.smer == -1].g.mean() * 1e4), 2)
    o["info_gc_rano_bp"] = round(float(z[z["T"] <= 630].g.mean() * 1e4), 2); o["info_gc_pozdeji_bp"] = round(float(z[z["T"] > 630].g.mean() * 1e4), 2)
    o["info_gc_n_long_short"] = [int((z.smer == 1).sum()), int((z.smer == -1).sum())]
    res["novy_2010_2019"] = o
    kr = {"k1": o["sharpe_gc"] > 0 and o["sharpe_gc_pul1"] > 0 and o["sharpe_gc_pul2"] > 0,
          "k2": o["sharpe_gc_naklady_2x"] > 0,
          "k3": o["korelace_gc_nq"] < 0.2,
          "k4": o["sharpe_port"] > o["sharpe_nq"] and o["ftmo_12m_port"] >= o["ftmo_12m_nq"] + 0.05,
          "k5": o["boot_p_gc"] < 0.10}
    res["krit"] = {a: bool(b) for a, b in kr.items()}
    zlato = all(kr[x] for x in ("k1", "k2", "k3", "k5"))
    res["verdikt_zlato"] = "PROŠLO" if zlato else "NEPROŠLO"
    res["verdikt_portfolio"] = ("PROŠLO" if kr["k4"] else "NEPROŠLO") if zlato else "NEPOSUZUJE SE (zlato neprošlo)"
    res["holdout_otevrit"] = bool(all(kr.values()))
    (OUT / "s19_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
