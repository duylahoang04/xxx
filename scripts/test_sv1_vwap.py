"""SV1 část C: scalping „odraz od VWAP“ (R. Rother, IQ Capital / Bookmap) na ES 1m. Prereg docs/strategie-sv1-videa-prereg.md, 6 variant, nic se nevybírá.
Čte jen es_1m_bez_holdoutu.parquet (do 11/2025); zamčený rok ES zůstává zavřený."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
V = Path(__file__).resolve().parent.parent / "vysledky"; TICK = .25
d = pd.read_parquet("/mnt/project-files/data/s14b/es_1m_bez_holdoutu.parquet").reset_index()
t = d.ts_event.dt.tz_convert("America/New_York"); m = (t.dt.hour * 60 + t.dt.minute).values
den = (t + pd.Timedelta(hours=6)).dt.normalize().dt.tz_localize(None); dn = pd.factorize(den)[0]; dny = pd.DatetimeIndex(den.unique())
mm = (m - 18 * 60) % 1440  # minuty od 18:00 ET
o, h, l, c, v = (d[x].values.astype(float) for x in ("open", "high", "low", "close", "volume")); iid = d.instrument_id.values

@njit
def beh(dn, mm, h, l, c, v, iid, kotva, tp, sl, dal, od, do_, nd):
    """Vrací pro každý den: směr, výsledek pesimisticky a optimisticky v bodech (nan = bez obchodu)."""
    P = np.full(nd, np.nan); O = np.full(nd, np.nan); S = np.zeros(nd); i = 0; n = len(dn)
    while i < n:
        j = i; pv = 0.0; vv = 0.0; strana = 0; hot = False; dd = dn[i]
        while j < n and dn[j] == dd:
            if mm[j] >= kotva:
                if not hot and vv > 0 and od <= mm[j] < do_ and strana != 0:
                    E = np.round(pv / vv / .25) * .25
                    if (strana > 0 and l[j] <= E) or (strana < 0 and h[j] >= E):
                        hot = True; s = float(strana); S[dd] = s
                        # vstupní minuta: stop se počítá jen pesimisticky, cíl nikdy
                        pp = -sl if (s > 0 and l[j] <= E - sl) or (s < 0 and h[j] >= E + sl) else np.nan; oo = np.nan
                        k = j + 1; posl = c[j]
                        while k < n and dn[k] == dd and iid[k] == iid[j] and mm[k] < do_ + 14:
                            st = l[k] <= E - sl if s > 0 else h[k] >= E + sl; ci = h[k] >= E + tp if s > 0 else l[k] <= E - tp
                            if np.isnan(pp) and (st or ci): pp = -sl if st else tp
                            if np.isnan(oo) and (st or ci): oo = tp if ci else -sl
                            posl = c[k]
                            if not np.isnan(pp) and not np.isnan(oo): break
                            k += 1
                        P[dd] = pp if not np.isnan(pp) else s * (posl - E); O[dd] = oo if not np.isnan(oo) else s * (posl - E)
                pv += (h[j] + l[j] + c[j]) / 3 * v[j]; vv += v[j]
                if vv > 0:
                    w = pv / vv
                    if c[j] - w >= dal: strana = 1
                    elif w - c[j] >= dal: strana = -1
                    # návrat přes VWAP mimo obchodní hodiny stranu zruší
                    elif not (od <= mm[j] < do_) and ((strana > 0 and c[j] < w) or (strana < 0 and c[j] > w)): strana = 0
            j += 1
        i = j
    return P, O, S

A = {"den (18:00)": 0, "Londýn (3:00)": 540, "USA (9:30)": 930}; out = {}
for n, k in A.items():
    for tp in (10, 15):
        P, O, S = beh(dn, mm, h, l, c, v, iid, k, tp * TICK, 10 * TICK, 20 * TICK, 930, 1305, len(dny))
        for ob, z in {"2010–2018": dny < "2019", "2019–11/2025": dny >= "2019", "2023–11/2025": dny >= "2023"}.items():
            p, q = P[z], O[z]; p, q = p[~np.isnan(p)] / TICK, q[~np.isnan(q)] / TICK; N = len(p)
            nula = lambda nak: (10 + nak) / (10 + tp) * 100
            f = p - 1.3; ft = p - 2.4
            out[f"{n} | cíl {tp} | {ob}"] = dict(obchodu=N, vyher_pes=round((p > 0).mean() * 100, 1), vyher_opt=round((q > 0).mean() * 100, 1), nula_futures=round(nula(1.3), 1), nula_ftmo=round(nula(2.4), 1),
                hrube_ticku_pes=round(p.mean(), 2), hrube_ticku_opt=round(q.mean(), 2), ciste_futures=round(f.mean(), 2), ciste_ftmo=round(ft.mean(), 2), t_futures=round(f.mean() / f.std() * N ** .5, 1), t_opt_futures=round((q - 1.3).mean() / q.std() * N ** .5, 1))
T = pd.DataFrame(out).T; print(T.to_string()); (V / "sv1_vwap.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float))

# Doplněk 22. 12. (prereg docs/strategie-sv2-regrese-prereg.md): jeho filtr VIX < 20 (zavření předchozího dne), cíl 11, stop 10. Spouští se s argumentem "vix" a SV1_DATA.
import os, sys
if sys.argv[1:] == ["vix"]:
    r = json.load(open(Path(os.environ["SV1_DATA"]) / "y_%5EVIX.json"))["chart"]["result"][0]
    x = pd.Series(r["indicators"]["quote"][0]["close"], pd.to_datetime(r["timestamp"], unit="s", utc=True).tz_convert("America/New_York").normalize().tz_localize(None)).dropna(); x = x[~x.index.duplicated()]
    vx = x.shift(1).reindex(dny, method="ffill").values; out = {}
    for n, k in A.items():
        P, O, S = beh(dn, mm, h, l, c, v, iid, k, 11 * TICK, 10 * TICK, 20 * TICK, 930, 1305, len(dny))
        for ob, z in {"2010–2018": dny < "2019", "2019–11/2025": dny >= "2019"}.items():
            p, q = P[z & (vx < 20)] / TICK, O[z & (vx < 20)] / TICK; p, q = p[~np.isnan(p)], q[~np.isnan(q)]; N = len(p); f = p - 1.3
            out[f"{n} | {ob}"] = dict(obchodu=N, vyher_pes=round((p > 0).mean() * 100, 1), vyher_opt=round((q > 0).mean() * 100, 1), nula_futures=round(11.3 / 21 * 100, 1), nula_ftmo=round(12.4 / 21 * 100, 1), ciste_pes=round(f.mean(), 2), ciste_opt=round((q - 1.3).mean(), 2), t_pes=round(f.mean() / f.std() * N ** .5, 1))
    print(pd.DataFrame(out).T.to_string()); (V / "sv1_vwap_vix.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float))
