"""Kontrola souladu S14f s pravidly FTMO (zakázané praktiky, ftmo.com/en/forbidden-trading-practices, čteno 21. 12. 2026).
Diagnostika, ne nový pokus o lepší strategii: jen ubírá vstupy, které by mohly porušit pravidlo „gap trading“.
 V1 = S14f beze změny.
 V2 = žádný nový vstup v pátek a před svátkem v 15:00 a 15:30 ET (≤ 2 h před zavřením US100.cash na víkend/svátek).
 V3 = V2 + v den FOMC žádný nový vstup ve 13:30 a 14:00 ET (oznámení 14:00) a pozice se ve 13:30 zavře.
Náklady 1× a 2× (veřejný spread FTMO). Období 2010-06 až 2026-11."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
K = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(K / "scripts"))
import test_s14f as F  # noqa: E402
S = F.S; S.OOS_END = pd.Timestamp("2026-11-30")
kal = pd.read_csv(K / "config/kalendar_historie.csv")
FOMC = set(pd.to_datetime(kal[kal.typ == "FOMC"].datum).dt.date)
# FOMC 2027 (druhý den zasedání, oznámení 14:00 ET): federalreserve.gov/monetarypolicy/fomccalendars.htm, staženo 21. 12. 2026
FOMC |= {pd.Timestamp(x).date() for x in ["2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28",
                                          "2027-09-15", "2027-10-27", "2027-11-17"]}
ZAKAZ = {}  # den -> (set zakázaných vstupů, čas nuceného zavření nebo None)


def svatky_nyse(rok):
    """Zavřeno na NYSE (ODHAD podle pravidel NYSE: federální svátky bez Columbus/Veterans + Velký pátek)."""
    from pandas.tseries.holiday import USFederalHolidayCalendar
    from dateutil.easter import easter
    h = USFederalHolidayCalendar().holidays(f"{rok}-01-01", f"{rok}-12-31", return_name=True)
    h = h[~h.str.contains("Columbus|Veterans")]
    return {x.date() for x in h.index} | {easter(rok) - pd.Timedelta(days=2)}


def zakaz_dne(d):
    """Pravidla FTMO pro den d (date): vrátí (zakázané vstupy v minutách ET, čas nuceného zavření)."""
    zitra = d + pd.Timedelta(days=1)
    pred = d.weekday() == 4 or zitra in svatky_nyse(zitra.year)
    zak, ft = ({900, 930} if pred else set()), None
    if d in FOMC:
        zak |= {810, 840}; ft = 810
    return zak, ft


def den_obchody_den(d, *a):
    """S14f s pravidly FTMO pro konkrétní den (pro paper trading)."""
    ZAKAZ[d] = zakaz_dne(d); STAV["den"] = d
    return den_obchody(*a)


def den_obchody(o, h, l, c, v, cr, sig, pc, zp, cfd):
    zak, flat_t = ZAKAZ.get(STAV["den"], (set(), None))
    O0 = o[0]; ub = max(O0, pc) * (1 + sig); lb = min(O0, pc) * (1 - sig)
    tp = (h + l + c) / 3; cv = np.cumsum(v); vwap = np.where(cv > 0, np.cumsum(tp * v) / np.maximum(cv, 1e-9), c)
    st = dict(poz=0, vst=0.0, vi=0, kh=0.0, kn=0.0, w=0.0); obch = []

    def zavri(ie, px, extra):
        seg = l[st["vi"]:ie + 1] if st["poz"] == 1 else h[st["vi"]:ie + 1]
        adv = (seg / st["vst"] - 1) * st["poz"]
        st["w"] = min(st["w"], st["kn"] + adv.min() - (S.TICKY * S.TICK / cr[st["vi"]]))
        g = (px / st["vst"] - 1) * st["poz"]; cost = (2 * S.TICKY + extra) * S.TICK / cr[st["vi"]]
        st["kh"] += g; st["kn"] += g - cost; obch.append((st["poz"], g, g - cost)); st["poz"] = 0

    for T in S.DEC:
        k = T - 570 - 1; px = c[k]; ex = min(k + 1 + zp, 389)
        cil = 1 if px > max(ub[k], vwap[k]) else (-1 if px < min(lb[k], vwap[k]) else 0)
        if T in zak:
            if flat_t is not None and T >= flat_t:
                cil = 0
            elif cil != st["poz"]:
                cil = 0 if st["poz"] != 0 else st["poz"]
        if cil != st["poz"]:
            if st["poz"] != 0:
                zavri(ex, o[ex], cfd)
            if cil != 0:
                st["poz"] = cil; st["vst"] = o[ex]; st["vi"] = ex
    if st["poz"] != 0:
        zavri(389, c[389], cfd)
    st["w"] = min(st["w"], st["kn"])
    return st["kh"], st["kn"], st["w"], len(obch), obch


STAV = {"den": None}


def main():
    D = S.matice(S.nacti()); dny = D[0]
    # den pro každý řádek: obalíme beh tak, že si den pamatujeme přes iteraci
    dlist = [pd.Timestamp(x).date() for x in dny]
    out = {}
    for nazev in ["V1", "V2", "V3"]:
        ZAKAZ.clear()
        for i, d in enumerate(dlist):
            dalsi = dlist[i + 1] if i + 1 < len(dlist) else None
            pred_zavrenim = pd.Timestamp(d).weekday() == 4 or (dalsi is not None and (dalsi - d).days > 1 and pd.Timestamp(d).weekday() != 4)
            zak, ft = set(), None
            if nazev in ("V2", "V3") and pred_zavrenim:
                zak |= {900, 930}
            if nazev == "V3" and d in FOMC:
                zak |= {810, 840}; ft = 810
            ZAKAZ[d] = (zak, ft)
        idx = {(float(D[1][i][0]), float(D[4][i][-1]), float(np.nanmax(D[2][i]))): dlist[i] for i in range(len(dlist))}

        def wrap(o, h, l, c, *a):
            STAV["den"] = idx.get((float(o[0]), float(c[-1]), float(np.nanmax(h))))
            return den_obchody(o, h, l, c, *a)
        S.den_obchody = wrap
        for nx in (1.0, 2.0):
            d_, t_ = S.beh(D, naklad_x=nx)
            r = d_.lev * d_.ciste
            sh = lambda x: x.mean() / x.std() * np.sqrt(252)
            out[(nazev, nx)] = dict(sharpe=sh(r), sharpe_2020=sh(r[r.index >= "2020-01-01"]), zisk_rok_bp=r.mean() * 252 * 1e4,
                                    obchodu=len(t_))
            print(nazev, nx, {a: round(b, 3) for a, b in out[(nazev, nx)].items()}, flush=True)
    pd.DataFrame(out).T.to_csv(K / "vysledky/ftmo_soulad_s14f.csv")


if __name__ == "__main__":
    main()
