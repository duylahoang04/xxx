"""Stínový paper trading S14 (pásmo šumu, NQ) – bod 4 plánu, 21. 12. 2026.

Každý obchodní den po 16:10 NY:
  1. stáhne 1min data NQ=F z Yahoo (zdarma, max. 30 dní zpět) a přidá je do archivu,
  2. přehraje S14 na dnešní seanci STEJNOU funkcí jako backtest (od 21. 12. 2026 `scripts/test_s14f.den_obchody`, opravený vstup),
  3. zapíše obchody a den do deníku a porovná živé výsledky s očekáváním z backtestu.

Neobchoduje, nepřipojuje se k žádnému účtu. Spread FTMO tím neměříme (Yahoo dává jen ceny, ne bid/ask);
náklad = 0,975 bodu na stranu (změřený spread FTMO 1,45/2 + skluz 0,25 ODHAD, konfigurace.json).

Spuštění: python3 paper/s14_papir.py [--den YYYY-MM-DD] [--dopln]
  --dopln  přehraje všechny dny v archivu, které v deníku chybí (první spuštění).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

K = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(K / "scripts"))
import test_s14_noise_area as s14  # noqa: E402  (stejná logika jako backtest)
import test_s14f as s14f  # noqa: E402  (S14f: opravený vstup podle studie, od 21. 12. 2026)
import test_s14c as s14c  # noqa: E402  (varianta A: velikost podle síly dne)
import ftmo_soulad_s14f as fs  # noqa: E402  (pravidla FTMO: pátek/svátek, FOMC – docs/ftmo-soulad-s14f.md)

SLOZKA = Path("/mnt/project-files/paper")
ARCHIV = SLOZKA / "nq_yahoo_1m.parquet"
DENIK_OBCHODY = SLOZKA / "s14_obchody.csv"
DENIK_DNY = SLOZKA / "s14_dny.csv"
DENIK_MD = SLOZKA / "denik.md"
ROLOVANI = SLOZKA / "rolovani.csv"  # nalezené přechody NQ=F na další kontrakt (čas UTC, poměr nové/staré ceny)
ROL_PRAH = 0.004  # skok prémie futures nad indexem za minutu; 14. 12. 2026 byl 103 bp, běžné minuty nejvýš 19 bp
KONFIG = K / "paper" / "konfigurace.json"
_KONF = json.loads(KONFIG.read_text())
NAKLAD_TICKY = _KONF["naklad_bodu_na_stranu"] / s14.TICK  # tick = 0,25 bodu; od 22. 12. 2026 spread FTMO + skluz (audit)
CH_K = _KONF["k_challenge"]  # „Střed“ (Duy 23. 12. 2026): denní vol 0,75 % v obou fázích
CH_K_DRIV = 1.4273  # velikost dnů zapsaných před sloupcem CH_k (denní vol 1,25 %)
s14.TICKY = NAKLAD_TICKY  # stejný modul používají i s14f a fs
NY = "America/New_York"


def stahni_yahoo(od: int, do: int, symbol: str = "NQ=F") -> pd.DataFrame:
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1m&period1={od}&period2={do}"
           "&includePrePost=false")
    for i in range(4):
        r = subprocess.run(["curl", "-s", "-m", "60", "-f", "-A", "Mozilla/5.0", url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            break
        time.sleep(3 * (i + 1))
    else:
        raise RuntimeError("Yahoo nedostupné")
    res = json.loads(r.stdout)["chart"]["result"][0]
    if not res.get("timestamp"):
        return pd.DataFrame()
    q = res["indicators"]["quote"][0]
    df = pd.DataFrame({k[0]: q[k] for k in ("open", "high", "low", "close", "volume")},
                      index=pd.to_datetime(res["timestamp"], unit="s", utc=True))
    return df.dropna(subset=["c"])


def aktualizuj_archiv() -> pd.DataFrame:
    SLOZKA.mkdir(parents=True, exist_ok=True)
    stary = pd.read_parquet(ARCHIV) if ARCHIV.exists() else pd.DataFrame()
    ted = int(time.time())
    # po výpadku Yahoo se zpětně hledá 7 dní, jinak by den doplněný později zůstal navždy pryč; hotové minuty se nepřepisují
    hotove = stary if stary.empty else stary[stary.index < stary.index.max() - pd.Timedelta("1h")]
    od = ted - (29 if stary.empty else 7) * 86400
    if not stary.empty:
        od = min(od, int(stary.index.max().timestamp()) - 3600)
    kusy = []
    while od < ted:  # Yahoo dává 1min data nejvýš po 7 dnech
        do = min(od + 7 * 86400, ted)
        kusy.append(stahni_yahoo(od, do))
        od = do
    novy = pd.concat([stary] + kusy + [hotove])
    novy = novy[~novy.index.duplicated(keep="last")].sort_index()
    novy.to_parquet(ARCHIV)
    return novy


def najdi_rolovani(m: pd.DataFrame, ndx: pd.DataFrame) -> pd.Series:
    """Yahoo při přechodu na další kontrakt nic neočistí a cena NQ skočí asi o 1 %. Pozná se to jen proti indexu ^NDX,
    protože samotná cena se o 1 % za minutu občas pohne i doopravdy. Vrací čas → poměr nové/staré prémie."""
    x = pd.concat([m.c.rename("nq"), ndx.c.rename("ndx")], axis=1, sort=True).dropna()
    b = x.nq / x.ndx
    skok = b.pct_change().abs() > ROL_PRAH
    return pd.Series({t: b[t:].iloc[:5].median() / b[:t].iloc[-6:-1].median() for t in b.index[skok]}, dtype=float)


def bez_rolovani(m: pd.DataFrame, rol: pd.Series | None = None) -> pd.DataFrame:
    """Ceny před přechodem přepočte na úroveň nového kontraktu. Archiv na disku zůstává surový."""
    if rol is None:
        rol = pd.read_csv(ROLOVANI, index_col=0, parse_dates=True).pomer if ROLOVANI.exists() else pd.Series(dtype=float)
    m = m.copy(); sl = ["o", "h", "l", "c"]
    for t, k in rol.items():
        m.loc[m.index < t, sl] = m.loc[m.index < t, sl] * k
        if t in m.index:
            m.loc[t, ["o", "h", "l"]] = m.loc[t, "c"]  # minuta přechodu míchá oba kontrakty
    return m


def aktualizuj_rolovani(m: pd.DataFrame) -> None:
    ted = int(time.time())
    kusy = [stahni_yahoo(od, min(od + 7 * 86400, ted), "%5ENDX") for od in range(ted - 29 * 86400, ted, 7 * 86400)]  # celé okno Yahoo, ať přechod najde i po výpadku
    n = pd.concat(kusy); n = n[~n.index.duplicated(keep="last")].sort_index()
    nove = najdi_rolovani(m, n)
    stare = pd.read_csv(ROLOVANI, index_col=0, parse_dates=True).pomer if ROLOVANI.exists() else pd.Series(dtype=float)
    for t, k in nove.items():
        if not any(abs(t - s) < pd.Timedelta("1D") for s in stare.index):
            stare[t] = k; print(f"Přechod na další kontrakt {t}: starší ceny × {k:.5f}")
    stare.rename("pomer").rename_axis("cas_utc").to_csv(ROLOVANI)


def matice_dnu(m: pd.DataFrame):
    """Stejná příprava jako backtest: RTH 9:30–16:00 NY, 390 minut, doplnění mezer."""
    ny = m.index.tz_convert(NY)
    mins = ny.hour * 60 + ny.minute
    keep = (ny.dayofweek < 5) & (mins >= 570) & (mins < 960)
    m = m[keep].assign(den=ny[keep].tz_localize(None).normalize(), mn=np.asarray(mins[keep]))
    idx = np.arange(570, 960)
    dny, O, H, L, C, V = [], [], [], [], [], []
    for d, g in m.groupby("den", sort=True):
        if len(g) < 370 or g.mn.values[0] != 570 or g.mn.values[-1] < 955:  # poslední podmínka: seance ještě neskončila
            continue  # neúplná seance (svátek, výpadek dat)
        g = g.set_index("mn").reindex(idx)
        g["c"] = g.c.ffill()
        for col in ("o", "h", "l"):
            g[col] = g[col].fillna(g.c)
        g["v"] = g.v.fillna(0)
        if g.c.isna().any():
            continue
        dny.append(d); O.append(g.o.values); H.append(g.h.values); L.append(g.l.values)
        C.append(g.c.values); V.append(g.v.values)
    return pd.DatetimeIndex(dny), np.array(O), np.array(H), np.array(L), np.array(C), np.array(V, float)


def prehraj_den(D, i: int, k_ftmo: float, nasobek_r2: float = 1.0):
    dny, O, H, L, C, V = D
    if i < 15:
        return None, "málo historie (potřeba 15 dní)"
    if abs(O[i][0] / C[i - 1, -1] - 1) > 0.03:
        return None, "skok ceny > 3 % (pravděpodobně rolování kontraktu na Yahoo) – den vynechán"
    rel = np.abs(C / O[:, :1] - 1)
    dret = C[1:, -1] / C[:-1, -1] - 1
    sig = rel[i - 14:i].mean(0)
    sd = np.std(dret[i - 15:i - 1], ddof=1)
    lev = min(4.0, 0.02 / sd) if sd > 0 else 0.0
    expo = min(4.0, lev * k_ftmo)
    # od 21. 12. 2026 s pravidly FTMO (žádný vstup v pátek/před svátkem 15:00+ ET, v den FOMC flat od 13:30)
    gh, gn, w, n, ob = fs.den_obchody_den(pd.Timestamp(dny[i]).date(), O[i], H[i], L[i], C[i], V[i], C[i], sig, C[i - 1, -1], 0, 0.0)
    # varianta A (S14c, prahy a k z IS, vysledky/s14c_vysledky.json): násobek 1,5 / 1,0 / 0,5 podle |vstup / včerejší close − 1|
    a = konf_A()
    obA = s14c.den(O[i], H[i], L[i], C[i], V[i], C[i], sig, C[i - 1, -1], NAKLAD_TICKY, 0.0, False)
    uA = 0.0; wA = 0.0
    for t in obA:
        mult = a["c"] * (1.5 if t["x"] > a["q2"] else (0.5 if t["x"] <= a["q1"] else 1.0))
        e = min(4.0, lev * a["k"] * mult)
        wA = min(wA, uA + e * t["adv"]); uA += e * t["n"]
    # risk pravidla S14e (docs/test-s14e.md): R1 denní stop −1,5 % účtu, R2 poloviční velikost v propadu ≥ 3 % od maxima
    e12 = expo * nasobek_r2
    r1 = e12 * w <= -R1_LIMIT
    u12 = (-R1_LIMIT - e12 * (NAKLAD_TICKY + 1) * 0.25 / C[i][-1]) if r1 else e12 * gn
    w12 = -R1_LIMIT - e12 * (NAKLAD_TICKY + 1) * 0.25 / C[i][-1] if r1 else e12 * w
    # režim challenge = plán „Střed“ (docs/risk-plan-challenge.md, Duy 23. 12. 2026): denní vol 0,75 %, denní stop −1,5 %, bez R2; do 22. 12. 1,25 % a −2 %
    ech = lev * CH_K
    rch = ech * w <= -CH_R1
    uch = (-CH_R1 - ech * (NAKLAD_TICKY + 1) * 0.25 / C[i][-1]) if rch else ech * gn
    # S23 stín (docs/strategie-s23-prereg.md, KANDIDÁT): v den reakce na výsledky 7 megafirem páka S14f ×1,5 (strop 4 před násobením CH_K, jako v testu)
    s23 = den_reakce(pd.Timestamp(dny[i]).date(), pd.Timestamp(dny[i - 1]).date())
    e23 = min(4.0, lev * (1.5 if s23 else 1.0)) * CH_K
    r23 = e23 * w <= -CH_R1
    u23 = (-CH_R1 - e23 * (NAKLAD_TICKY + 1) * 0.25 / C[i][-1]) if r23 else e23 * gn
    return dict(CH_k=CH_K, S23_den_vysledku=bool(s23), ucet_S23_pct=round(u23 * 100, 4), ucet_CH_pct=round(uch * 100, 4), CH_R1_zasah=bool(rch), ucet_R12_pct=round(u12 * 100, 4), nejhorsi_R12_pct=round(min(w12, u12) * 100, 4), R1_zasah=bool(r1),
                R2_polovina=bool(nasobek_r2 < 1.0), ucet_A_pct=round(uA * 100, 4), nejhorsi_A_pct=round(min(wA, uA) * 100, 4),den=dny[i].date().isoformat(), obchodu=n, hrube_bp=round(gh * 1e4, 2), ciste_bp=round(gn * 1e4, 2),
                nejhorsi_bp=round(w * 1e4, 2), sd=round(sd, 5), expozice=round(expo, 3),
                ucet_pct=round(expo * gn * 100, 4), nejhorsi_ucet_pct=round(expo * w * 100, 4),
                obchody=[dict(smer=int(p), hrube_bp=round(g * 1e4, 2), ciste_bp=round(c * 1e4, 2)) for p, g, c in ob]), "ok"


R1_LIMIT, R2_PROPAD = 0.015, 0.03


def den_reakce(den, predchozi) -> bool:
    """S23: zveřejnění výsledků NVDA/AAPL/MSFT/AMZN/GOOGL/META/TSLA před 12:00 ET dnes, nebo od 12:00 ET po předchozí seanci."""
    E = pd.read_csv(Path(__file__).resolve().parent.parent / "config/vysledky_firem.csv")
    for t in pd.to_datetime(E.zverejneni_ny):
        if (t.hour < 12 and t.date() == den) or (t.hour >= 12 and predchozi <= t.date() < den):
            return True
    return False
CH_R1 = 0.015  # režim challenge, „Střed“


def ucet_ch(d: pd.DataFrame) -> pd.Series:
    """Režim challenge v dnešní velikosti i u dnů zapsaných dřív s větší. shortcut: den se starým stopem −2 % se jen přepočte poměrem, do 22. 12. 2026 žádný nebyl."""
    k = d.CH_k.fillna(CH_K_DRIV) if "CH_k" in d else CH_K_DRIV
    return d.ucet_CH_pct * CH_K / k


def nasobek_r2() -> float:
    """R2: když je účet s pravidly R1+R2 aspoň 3 % pod svým maximem, další den poloviční velikost."""
    if not DENIK_DNY.exists():
        return 1.0
    d = pd.read_csv(DENIK_DNY).sort_values("den")
    r = d["ucet_R12_pct"].fillna(d["ucet_pct"]) if "ucet_R12_pct" in d else d["ucet_pct"]
    e = (1 + r / 100).cumprod()
    return 0.5 if len(e) and e.iloc[-1] <= max(1.0, e.max()) * (1 - R2_PROPAD) else 1.0


def konf_A() -> dict:
    r = json.loads((K / "vysledky" / "s14c_vysledky.json").read_text())
    return dict(q1=r["A_hranice_tretin_IS"][0], q2=r["A_hranice_tretin_IS"][1], c=r["A_c_normalizace"], k=r["A"]["k"])


def zapis(vysledek: dict) -> None:
    radek = {k: v for k, v in vysledek.items() if k != "obchody"}
    dny = pd.read_csv(DENIK_DNY) if DENIK_DNY.exists() else pd.DataFrame()
    if not dny.empty and radek["den"] in set(dny.den):
        return
    pd.concat([dny, pd.DataFrame([radek])]).to_csv(DENIK_DNY, index=False)
    ob = pd.DataFrame([dict(den=radek["den"], **o) for o in vysledek["obchody"]])
    if not ob.empty:
        ob.to_csv(DENIK_OBCHODY, mode="a", header=not DENIK_OBCHODY.exists(), index=False)


def zapis_md(v: dict) -> None:
    """Lidský deník: co se stalo, proč (pravidlo), výsledek. Řádek na den."""
    if not DENIK_MD.exists():
        DENIK_MD.write_text("# Deník paper tradingu S14 (stínový, NQ, data Yahoo)\n\n"
                            "Pravidla: docs/strategie-s14-prereg.md. Vstup, když cena v půlhodině 10:00–15:30 NY vyjde z pásma šumu; "
                            "výstup pod VWAP/hranicí pásma nebo v 16:00.\n\n| Den | Obchody (směr: čistě bp) | Den čistě bp | Účet S14 | Nejhorší bod dne | Účet varianta A | Účet s R1+R2 |\n|---|---|---|---|---|---|---|\n")
    if f"| {v['den']} |" in DENIK_MD.read_text():  # datum je i v poznámkách
        return
    ob = ", ".join(f"{'long' if o['smer'] > 0 else 'short'}: {o['ciste_bp']:+.1f}" for o in v["obchody"]) or "žádný signál"
    with DENIK_MD.open("a") as f:
        f.write(f"| {v['den']} | {ob} | {v['ciste_bp']:+.1f} | {v['ucet_pct']:+.3f} % | {v['nejhorsi_ucet_pct']:+.3f} % | {v['ucet_A_pct']:+.3f} % | {v['ucet_R12_pct']:+.3f} %{' R1' if v['R1_zasah'] else ''}{' ½' if v['R2_polovina'] else ''} |\n")


def srovnani(konf: dict) -> str:
    """Živé výsledky vs očekávání z backtestu (S14f + pravidla FTMO, 2019–11/2026, náklad 0,975 b)."""
    if not DENIK_OBCHODY.exists():
        return "Zatím žádné obchody."
    t = pd.read_csv(DENIK_OBCHODY)
    d = pd.read_csv(DENIK_DNY)
    n = len(t)
    win = (t.ciste_bp > 0).mean() * 100
    prum = t.ciste_bp.mean()
    se = t.ciste_bp.std(ddof=1) / np.sqrt(n) if n > 1 else float("nan")
    ocek = konf["backtest"]
    ucet = (1 + d.ucet_pct / 100).prod() - 1
    uA = (1 + d.ucet_A_pct.fillna(0) / 100).prod() - 1 if "ucet_A_pct" in d else float("nan")
    r12 = d["ucet_R12_pct"].fillna(d["ucet_pct"]) if "ucet_R12_pct" in d else d["ucet_pct"]
    u12 = (1 + r12 / 100).prod() - 1
    n1 = int(d["R1_zasah"].fillna(False).astype(bool).sum()) if "R1_zasah" in d else 0
    return (f"Paper S14: {len(d)} dní, {n} obchodů. Čistě {prum:.1f} bp/obchod (±{se:.1f}), backtest {ocek['ciste_bp_obchod']} bp. "
            f"Úspěšnost {win:.0f} % (backtest {ocek['win_pct']} %). Virtuální FTMO účet {ucet * 100:+.2f} %, "
            f"nejhorší den {d.nejhorsi_ucet_pct.min():+.2f} % (limit −3 %). Varianta A (stín): účet {uA * 100:+.2f} %. "
            f"S pojistkami R1+R2: účet {u12 * 100:+.2f} %, zásahů R1 {n1}."
            f" Režim challenge (0,75 % denní vol): {((1 + ucet_ch(d).fillna(0) / 100).prod() - 1) * 100:+.2f} %, nejhorší den {ucet_ch(d).min():+.2f} %.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--den")
    ap.add_argument("--dopln", action="store_true")
    a = ap.parse_args()
    konf = json.loads(KONFIG.read_text())
    m = aktualizuj_archiv()
    try:  # výpadek indexu ^NDX nesmí shodit paper; přechod se dohledá příští běh (okno 6 dní)
        aktualizuj_rolovani(m)
    except Exception as e:  # noqa: BLE001
        print("Přechod kontraktu nezkontrolován:", repr(e)[:200])
    D = matice_dnu(bez_rolovani(m))
    dny = [d.date().isoformat() for d in D[0]]
    hotove = set(pd.read_csv(DENIK_DNY).den) if DENIK_DNY.exists() else set()
    cil = dny if a.dopln else [a.den or dny[-1]]
    for den in cil:
        if den in hotove or den not in dny:
            continue
        v, duvod = prehraj_den(D, dny.index(den), konf["k_ftmo"], nasobek_r2())
        print(den, duvod if v is None else f"{v['obchodu']} obchodů, čistě {v['ciste_bp']} bp, účet {v['ucet_pct']:+.3f} %")
        if v:
            zapis(v)
            zapis_md(v)
    print(srovnani(konf))
    try:  # stín S43 nesmí shodit hlavní deník
        import s43_papir
        s43_papir.main()
    except Exception as e:  # noqa: BLE001
        print("Stín S43 selhal:", repr(e)[:200])
    try:  # ani stín Twin
        import twin_papir
        twin_papir.main()
    except Exception as e:  # noqa: BLE001
        print("Stín Twin selhal:", repr(e)[:200])
    return 0


if __name__ == "__main__":
    sys.exit(main())
