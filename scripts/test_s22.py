"""Test S22: S14f (cílová pozice) na zlatě GC, seance COMEX 8:20–13:30 ET. Prereg docs/strategie-s22-prereg.md. Motor z test_s20."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s20 as E  # noqa: E402
import test_s14c as s14c  # noqa: E402
import strazce_dat as SD  # noqa: E402

PREREG = "docs/strategie-s22-prereg.md"
E.START, E.TICK = 500, 0.10
KONEC, DEC = 810, list(range(540, 781, 30))
E.KONEC, E.DEC = KONEC, DEC
E.OD = pd.Timestamp("2010-06-01")
SOUBORY = ["/mnt/project-files/data/s17/gc_1m_2010_2019.parquet", "/mnt/project-files/data/s17/gc_1m.parquet"]
sh = E.sh


def nacti(do):
    m = pd.concat([pd.read_parquet(f).set_index("ts_event") for f in SOUBORY]); m.index = pd.DatetimeIndex(m.index)
    m = m[~m.index.duplicated()]
    ny = m.index.tz_convert("America/New_York"); mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= E.START) & (mins < KONEC)
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[m.den <= do]


def vyhodnot(r, d2r, nq):
    a = r[:"2017-12-31"]; b = r["2018":]
    res = dict(dni=len(r), sharpe=round(sh(r), 3), sharpe_1_pul=round(sh(a), 3), sharpe_2_pul=round(sh(b), 3),
               sharpe_2x=round(sh(d2r), 3), p_boot=s14c.boot_p(r.values, np.zeros(len(r))),
               kor=[round(float(r.corr(nq.shift(s).reindex(r.index))), 3) for s in (0, 1, -1)],
               roky={int(y): round(sh(g), 2) for y, g in r.groupby(r.index.year)})
    return res


def main():
    SD.otevri("gc_1m", "OOS", PREREG, "S22")
    D = E.matice(nacti(pd.Timestamp("2025-11-30")), KONEC)
    d = E.beh(D); d2 = E.beh(D, 3.0)
    nq = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den"); nq = nq.lev * nq.ciste
    res = vyhodnot(d.r, d2.r, nq); res["sharpe_hrube"] = round(sh(d.rh), 3); res["obchodu_den"] = round(d.n.mean(), 2)
    res["long"], res["short"] = round(sh(d.long), 3), round(sh(d.short), 3)
    res["krit"] = dict(k1=res["sharpe"] >= 0.3 and res["sharpe_1_pul"] > 0 and res["sharpe_2_pul"] > 0, k2=res["sharpe_2x"] > 0,
                       k3=max(abs(k) for k in res["kor"]) < 0.2, k4=res["p_boot"] < 0.05)
    res["strazce"] = SD.zapis("S22", "gc_1m", "OOS", PREREG, d.r.values)
    if all(res["krit"].values()):
        SD.otevri("gc_1m", "HOLDOUT", PREREG, "S22-holdout")
        Dh = E.matice(nacti(pd.Timestamp("2026-11-30")), KONEC); dh = E.beh(Dh); rh = dh.r["2025-12-01":]
        res["holdout"] = dict(sharpe=round(sh(rh), 3), dni=len(rh))
        res["holdout_strazce"] = SD.zapis("S22-holdout", "gc_1m", "HOLDOUT", PREREG, rh.values)
        SD.oznac_videno("gc_1m", "HOLDOUT", "S22 21. 12. 2026")
        dh.to_csv(K / "vysledky/s22_dny_vse.csv")
    d.to_csv(K / "vysledky/s22_dny.csv")
    (K / "vysledky/s22_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
