"""Test S24: S14f na YM a RTY (US seance 9:30–16:00 ET). Prereg docs/strategie-s24-prereg.md (zámek c37bb9c). Motor z test_s20."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s20 as E  # noqa: E402
import test_s14c as s14c  # noqa: E402
import strazce_dat as SD  # noqa: E402
import challenge_do_roka as C  # noqa: E402

PREREG = "docs/strategie-s24-prereg.md"
E.START = 570; KONEC = 960; DEC = list(range(600, 931, 30)); E.KONEC, E.DEC = KONEC, DEC
TRHY = {"YM": ("ym_1m", "/mnt/project-files/data/s24/ym_1m.parquet", 1.0, "2010-06-01"),
        "RTY": ("rty_1m", "/mnt/project-files/data/s24/rty_1m.parquet", 0.1, "2017-07-01")}
sh = E.sh


def nacti(soubor, do):
    m = pd.read_parquet(soubor).set_index("ts_event"); m.index = pd.DatetimeIndex(m.index); m = m[~m.index.duplicated()]
    ny = m.index.tz_convert("America/New_York"); mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= E.START) & (mins < KONEC)
    m = m[keep]; ny = ny[keep]
    m = m.assign(den=ny.tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    return m[m.den <= do]


def challenge(r, w, akt):
    sd = r.std(); a = C.mc(r / sd, w / sd, akt.astype(np.int64), 0.0125, 0.0075, 20000, 1, True, False, 0.02, 252)
    return round(a[1] * 100, 1)


def main():
    nq = pd.read_csv(K / "vysledky/s14f_dny_2010_2026.csv", parse_dates=["den"]).set_index("den"); nq = nq.lev * nq.ciste
    out = {}
    for trh, (ds, soubor, tick, od) in TRHY.items():
        E.TICK = tick; E.OD = pd.Timestamp(od)
        SD.otevri(ds, "IS", None, "S24-" + trh); SD.otevri(ds, "OOS", PREREG, "S24-" + trh)
        D = E.matice(nacti(soubor, pd.Timestamp("2025-11-30")), KONEC)
        d = E.beh(D); d2 = E.beh(D, 3.0)
        o = d[d.index >= "2019-01-01"]; o2 = d2[d2.index >= "2019-01-01"]; i_ = d[d.index < "2019-01-01"]
        r = o.r
        res = dict(dni_oos=len(r), sharpe_oos=round(sh(r), 3), pol1=round(sh(r[:"2022"]), 3), pol2=round(sh(r["2023":]), 3),
                   sharpe_oos_2x=round(sh(o2.r), 3), sharpe_hrube=round(sh(o.rh), 3), sharpe_is=round(sh(i_.r), 3),
                   p_boot=s14c.boot_p(r.values, np.zeros(len(r))), obchodu_den=round(o.n.mean(), 2),
                   long=round(sh(o.long), 3), short=round(sh(o.short), 3),
                   kor_s14f_nq=round(float(r.corr(nq.reindex(r.index))), 3),
                   challenge_2x=challenge(o2.r.values, np.minimum(o2.w.values, o2.r.values), (o2.n > 0).values),
                   roky={int(y): round(sh(g), 2) for y, g in d.r.groupby(d.index.year)})
        nqo = nq.reindex(r.index).fillna(0)
        p = (r / r.std() + nqo / nqo.std()) / 2
        res["portfolio_s_nq"] = dict(sharpe_nq=round(sh(nqo), 3), sharpe_port=round(sh(p), 3))
        res["strazce"] = SD.zapis("S24-" + trh, ds, "OOS", PREREG, r.values)
        out[trh] = res; d.to_csv(K / f"vysledky/s24_{trh.lower()}_dny.csv")
    # BH přes 2 trhy
    ps = sorted((v["p_boot"], k) for k, v in out.items()); m = len(ps)
    for j, (p, k) in enumerate(ps, 1):
        out[k]["bh_ok"] = bool(p <= 0.10 * j / m)
    for k, v in out.items():
        v["krit"] = dict(k1=v["sharpe_oos"] >= 0.5 and v["pol1"] > 0 and v["pol2"] > 0, k2=v["sharpe_oos_2x"] >= 0.3,
                         k3=v["bh_ok"], k4=v["challenge_2x"] >= 50)
        if all(v["krit"].values()):
            ds, soubor, tick, od = TRHY[k]; E.TICK = tick; E.OD = pd.Timestamp(od)
            SD.otevri(ds, "HOLDOUT", PREREG, f"S24-{k}-holdout")
            dh = E.beh(E.matice(nacti(soubor, pd.Timestamp("2026-11-30")), KONEC)); rh = dh.r["2025-12-01":]
            v["holdout"] = dict(sharpe=round(sh(rh), 3), dni=len(rh), strazce=SD.zapis(f"S24-{k}-holdout", ds, "HOLDOUT", PREREG, rh.values))
            SD.oznac_videno(ds, "HOLDOUT", "S24 21. 12. 2026")
        SD.oznac_videno(TRHY[k][0], "OOS", "S24 21. 12. 2026")
    (K / "vysledky/s24_vysledky.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(out, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
