"""S27 na roce 12/2025–11/2026, jeden běh beze změny pravidel. Prereg docs/strategie-s27-rok2026-prereg.md.
Spuštění: S27_GEX=…/dix.csv S27_VIX=…/vix.csv python3 scripts/test_s27_rok2026.py"""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s27 as Z  # noqa: E402
PREREG = "docs/strategie-s27-rok2026-prereg.md"; OD, DO = pd.Timestamp("2025-12-01"), pd.Timestamp("2026-11-30")


def main():
    import test_s14_noise_area as S, test_s14f, strazce_dat as SD, ftmo_soulad_s14f as FS  # noqa: E401
    S.OOS_END = DO; S.den_obchody = test_s14f.den_obchody
    fg, fv = Path(os.environ["S27_GEX"]), Path(os.environ["S27_VIX"])
    puv = json.loads((K / "vysledky/s27_vysledky.json").read_text())
    assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in (fg, fv)] == [puv["sha256"]["gex"], puv["sha256"]["vix"]], "jiné soubory než v původním testu"
    gex = pd.read_csv(fg, parse_dates=["date"]).set_index("date").gex[:DO]
    vx = pd.read_csv(fv); vix = pd.Series(vx.CLOSE.values, index=pd.to_datetime(vx.DATE))[:DO]
    SD.otevri("nq_1m", "HOLDOUT", PREREG, "S27")
    D = S.matice(S.nacti()); dny, O, H, L, C_, V, CR, KON = D
    full = pd.read_parquet(S.DATA, columns=["l", "h"]).loc[:str(DO.date())]
    casy = pd.DatetimeIndex([d + pd.Timedelta(hours=15, minutes=59) for d in dny]).tz_localize("America/New_York").tz_convert("UTC")
    ix = full.index.searchsorted(casy.as_unit(full.index.unit))
    lo = [full.l.values[a:b].min() if b > a else np.nan for a, b in zip(ix[:-1], ix[1:])] + [np.nan]
    hi = [full.h.values[a:b].max() if b > a else np.nan for a, b in zip(ix[:-1], ix[1:])] + [np.nan]
    sv = {pd.Timestamp(x) for y in range(2009, 2028) for x in FS.svatky_nyse(y)}
    T = Z.tabulka(dny, C_[:, 384], C_[:, 389], O[:, 389], CR[:, 389], KON, gex.to_dict(), vix.to_dict(), lo, hi, sv)
    T = T[T.vstup >= Z.OD].reset_index(drop=True); d12 = dny[dny >= Z.OD]; neg = (T.gex < 0).values.astype(float)
    h, c, wo = Z.ucet(T, neg, d12); _, c2, _ = Z.ucet(T, neg, d12, 2.0)
    stare = pd.read_csv(K / "vysledky/s27_dny.csv", index_col=0, parse_dates=True).ciste
    kontrola = float((c.reindex(stare.index) - stare).abs().max())  # stejný motor musí dát stejnou minulost
    assert kontrola < 1e-9, f"minulost nesedí: {kontrola}"
    f, _ = S.beh(D, naklad_x=Z.NAKLAD / 0.375); f1 = (f.lev * f.ciste).reindex(d12).fillna(0)
    a, b = f1[OD:DO], c[OD:DO]; z = a + b
    akt = T[(neg > 0) & (T.w0 != 0) & (T.den >= OD)]; noc = b[akt.den.values]
    s = 0.01 / f1[:"2018-12-31"].std(); m = lambda x: x.groupby(x.index.to_period("M")).sum() * s * 100
    dd = lambda x: round(float(((1 + x * s).cumprod() / (1 + x * s).cumprod().cummax() - 1).min() * 100), 2)
    cel = f1["2019-01-01":DO]; cz = c["2019-01-01":DO]
    res = dict(noci=len(akt), kladnych=int((noc > 0).sum()), sharpe_hrube=Z.sh(h[OD:DO]), sharpe=Z.sh(b), sharpe_2x=Z.sh(c2[OD:DO]), s14f=Z.sh(a), soucet=Z.sh(z),
               kor=round(float(np.corrcoef(a, b)[0, 1]), 3), rok_pct=dict(s14f=round(float(a.sum() * s * 100), 2), s27=round(float(b.sum() * s * 100), 2), spolu=round(float(z.sum() * s * 100), 2)),
               maxdd_pct=[dd(a), dd(b), dd(z)], tri_nejlepsi_noci_pct=round(float(noc.nlargest(3).sum() * s * 100), 2), nejhorsi_noc_pct=round(float(noc.min() * s * 100), 2) if len(noc) else None,
               mesice={str(k): [round(float(x), 2) for x in (m(a)[k], m(b)[k], m(z)[k])] for k in m(a).index}, noci_v_mesici={str(k): int(v) for k, v in akt.groupby(akt.den.dt.to_period("M")).size().items()},
               od_2019=dict(s14f=Z.sh(cel), s27=Z.sh(cz), soucet=Z.sh(cel + cz), ztratove_mesice=[int((x.groupby(x.index.to_period("M")).sum() < 0).sum()) for x in (cel, cel + cz)]),
               seznam=[dict(vstup=str(t.vstup.date()), gex_mld=round(t.gex / 1e9, 2), pozice=round(t.w0, 2), vynos_pct=round(float(b[t.den] * s * 100), 2)) for t in akt.itertuples()])
    res["strazce"] = SD.zapis("S27", "nq_1m", "HOLDOUT", PREREG, b.values)
    cteni = "bez závěru (málo nocí)" if len(akt) < 10 else ("zůstává na seznamu" if b.sum() > 0 and res["soucet"] > res["s14f"] else "končí")
    res["cteni"] = cteni
    (K / "vysledky/s27_rok2026.json").write_text(json.dumps(res, indent=1, ensure_ascii=False)); print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
