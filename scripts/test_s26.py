"""Test S26: návrat do value area po neúspěšném průrazu (NQ 1m). Prereg docs/strategie-s26-prereg.md. Holdout se nečte."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as S  # noqa: E402  (načtení dat, matice, S14 motor)
import test_s14f  # noqa: E402,F401  (přepne S.den_obchody na S14f)
import test_s14c as s14c  # noqa: E402
import strazce_dat as SD  # noqa: E402
import challenge_do_roka as C  # noqa: E402
import ftmo_soulad_s14f as FS  # noqa: E402

S.OOS_END = pd.Timestamp("2025-11-30")  # jiný import ho přepisuje na 2026 -> holdout by se četl
PREREG = "docs/strategie-s26-prereg.md"
TICK = 0.25; KOS = 0.0005; VA = 0.70; RISK = 0.005
I_KONEC_SIG = 900 - 570   # 15:00 ET (index minuty začínající 15:00)
I_VYSTUP = 955 - 570      # 15:55 ET


def profil(h, l, c, v):
    tp = (h + l + c) / 3; ref = np.nanmedian(tp); b = np.floor(np.log(tp / ref) / KOS).astype(int)
    lo = b.min(); vol = np.bincount(b - lo, weights=v)
    if vol.sum() <= 0:
        return None
    p = int(vol.argmax()); a = z = p; cel = vol.sum(); s = vol[p]
    while s < VA * cel:
        dn = vol[a - 1] if a > 0 else -1; up = vol[z + 1] if z + 1 < len(vol) else -1
        if up >= dn:
            z += 1; s += vol[z]
        else:
            a -= 1; s += vol[a]
    cena = lambda k: ref * np.exp(k * KOS)  # noqa: E731
    return cena(lo + z + 1), cena(lo + a), cena(lo + p + 0.5)  # VAH, VAL, POC (střed koše)


def den(o, h, l, c, cr, vah, val, poc, nx, zp=0):
    """Vrací seznam obchodů (smer, R hrubé, R čisté). nx = násobek nákladů."""
    obch = []
    for smer in (-1, 1):
        probe = False; ext = -np.inf if smer == -1 else np.inf
        for i in range(0, I_KONEC_SIG):
            if smer == -1:
                ext = max(ext, h[i]); probe |= h[i] > vah
                sig = probe and c[i] < vah
            else:
                ext = min(ext, l[i]); probe |= l[i] < val
                sig = probe and c[i] > val
            if not sig or i == 0:
                continue
            e = i + 1 + zp; vst = o[e]
            if (smer == -1 and vst <= poc) or (smer == 1 and vst >= poc):
                break
            stop = ext + TICK if smer == -1 else ext - TICK
            r1 = abs(stop - vst)
            if r1 <= 0:
                break
            vys = None; stop_hit = False
            for j in range(e, I_VYSTUP + 1):
                hs = h[j] >= stop if smer == -1 else l[j] <= stop
                hc = l[j] <= poc - TICK if smer == -1 else h[j] >= poc + TICK
                if hs:  # open za stopem (mezera) -> plnění na open
                    gap = o[j] >= stop if smer == -1 else o[j] <= stop
                    vys = o[j] if gap else stop; stop_hit = True; break
                if hc:
                    vys = poc; break
            if vys is None:
                vys = c[I_VYSTUP]
            g = (vys - vst) * smer / r1
            cost_b = (2 * 1.5 * nx + (1 * nx if stop_hit else 0)) * TICK  # v bodech (cena adj ≈ raw relativně)
            cost_b *= vst / cr[e]  # body raw -> body adj
            vaha = min(RISK, 4 * r1 / vst) / RISK  # strop páky 4×
            obch.append((smer, g * vaha, (g - cost_b / r1) * vaha, r1 / vst))
            break
    return obch


def bdny():
    sv = set()
    for y in range(2009, 2028):
        sv |= {pd.Timestamp(x) for x in FS.svatky_nyse(y)}
    return sv


def beh(D, nx=1.0, zp=0):
    dny, O, H, L, C_, V, CR, KON = D
    sv = bdny(); rows, tr = [], []
    for i in range(1, len(dny)):
        if KON[i][0] != KON[i - 1][1] or KON[i - 1][0] != KON[i - 1][1]:
            continue
        mezi = pd.bdate_range(dny[i - 1] + pd.Timedelta(days=1), dny[i] - pd.Timedelta(days=1))
        if any(x not in sv for x in mezi):
            continue  # předchozí plná seance chybí
        pr = profil(H[i - 1], L[i - 1], C_[i - 1], V[i - 1])
        if pr is None:
            continue
        ob = den(O[i], H[i], L[i], C_[i], CR[i], *pr, nx, zp)
        rows.append(dict(den=dny[i], r=sum(x[2] for x in ob) * RISK, rh=sum(x[1] for x in ob) * RISK, n=len(ob),
                         long=sum(x[2] for x in ob if x[0] == 1) * RISK, short=sum(x[2] for x in ob if x[0] == -1) * RISK))
        tr += [dict(den=dny[i], smer=x[0], Rh=x[1], R=x[2], stop_pct=x[3]) for x in ob]
    return pd.DataFrame(rows).set_index("den"), pd.DataFrame(tr)


def sh(x):
    x = np.asarray(x, float); s = x.std(ddof=1)
    return round(float(x.mean() / s * np.sqrt(252)), 3) if s > 0 else 0.0


def main():
    SD.otevri("nq_1m", "IS", None, "S26"); SD.otevri("nq_1m", "OOS", PREREG, "S26")
    D = S.matice(S.nacti())
    d1, t1 = beh(D, 1.0); d2, t2 = beh(D, 2.0); dz, _ = beh(D, 1.0, 1)
    f1, _ = S.beh(D); f2, _ = S.beh(D, naklad_x=2.0)
    f1 = f1.lev * f1.ciste; f2 = f2.lev * f2.ciste
    oos = lambda x: x[(x.index >= "2019-01-01") & (x.index <= "2025-11-30")]  # noqa: E731
    is_ = lambda x: x[x.index < "2019-01-01"]  # noqa: E731
    o1, o2 = oos(d1), oos(d2); to = t1[t1.den >= "2019-01-01"]; ti = t1[t1.den < "2019-01-01"]
    r = o1.r
    # portfolio stejné riziko, 2× náklady, OOS
    a = o2.r; b = oos(f2).reindex(a.index).fillna(0)
    port = a / a.std() + b / b.std()
    kor = float(o1.r.corr(oos(f1).reindex(o1.index).fillna(0)))
    res = dict(
        dni_oos=len(r), obchodu_oos=len(to), obchodu_rok=round(len(to) / 6.9, 1),
        sharpe_oos=sh(r), pol1=sh(r[:"2022-06-30"]), pol2=sh(r["2022-07-01":]),
        R_prumer_oos=round(float(to.R.mean()), 4), R_hrube_oos=round(float(to.Rh.mean()), 4),
        win_oos=round(float((to.R > 0).mean()), 3), stop_pct_median=round(float(to.stop_pct.median() * 100), 3),
        sharpe_oos_hrube=sh(o1.rh), sharpe_oos_2x=sh(o2.r), sharpe_is=sh(is_(d1).r), sharpe_is_hrube=sh(is_(d1).rh),
        R_prumer_is=round(float(ti.R.mean()), 4), long_oos=sh(o1.long), short_oos=sh(o1.short),
        p_boot=s14c.boot_p(r.values, np.zeros(len(r))), kor_s14f=round(kor, 3),
        s14f_oos_2x=sh(b), portfolio_oos_2x=sh(port),
        sharpe_oos_zpozdeni1=sh(oos(dz).r), oba_pozice_dni=int(((o1.n > 0) & (oos(f1).reindex(o1.index).fillna(0) != 0)).sum()),
        roky={int(y): sh(g) for y, g in d1.r.groupby(d1.index.year)},
    )
    ps = port / port.std() * a.std()
    akt = ((o2.n > 0) | (b != 0)).values
    sd = ps.std(); res["challenge_port_2x"] = round(C.mc(ps.values / sd, ps.values / sd, akt.astype(np.int64), 0.0125, 0.0075,
                                                            20000, 1, True, False, 0.02, 252)[1] * 100, 1)
    res["krit"] = dict(k1=res["sharpe_oos"] >= 0.5 and res["R_prumer_oos"] > 0 and res["pol1"] > 0 and res["pol2"] > 0,
                       k2=res["sharpe_is"] > 0, k3=res["sharpe_oos_2x"] >= 0.3, k4=res["p_boot"] < 0.10,
                       k5=kor <= 0.3 and res["portfolio_oos_2x"] > res["s14f_oos_2x"])
    res["verdikt"] = ("NEROZHODNUTO" if len(to) < 300 else ("KANDIDÁT" if all(res["krit"].values()) else "NEPROŠLO"))
    res["strazce"] = SD.zapis("S26", "nq_1m", "OOS", PREREG, r.values)
    d1.to_csv(K / "vysledky/s26_dny.csv"); t1.to_csv(K / "vysledky/s26_obchody.csv", index=False)
    (K / "vysledky/s26_vysledky.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
