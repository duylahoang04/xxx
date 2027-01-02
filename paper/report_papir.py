"""Denní report paper tradingu: obchody na svíčkách, křivka účtu a statistiky S14f, stínů S43 a Twin a jejich společného účtu (Tým). Neobchoduje, jen čte deník.
Spouští se po paper/s14_papir.py: python3 paper/report_papir.py -> /mnt/project-files/paper/report.html (jeden soubor, publikuje se na stejný odkaz).
Každý den se uloží jednou do /mnt/project-files/paper/report/DEN.json, aby se staré ceny po přechodu kontraktu neměnily. Časy obchodů se počítají znovu
a kontrolují proti deníku: když nesedí, den dostane příznak „nesedi“ a stránka to napíše."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

K = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(K / "scripts"), str(K / "paper")]
import s14_papir as P, s43_papir as S43, test_s43 as T43, twin_papir as TW, tym_papir as TYM  # noqa: E402

SL = P.SLOZKA / "report"; VEN = P.SLOZKA / "report.html"; SABLONA = K / "paper" / "report_sablona.html"
UCET, DNU_GRAFU = 100_000, 40


def obchody_s14f(o, h, l, c, v, sig, pc, zak, flat):
    """Stejný postup jako scripts/ftmo_soulad_s14f.den_obchody, navíc časy a ceny. Vrací obchody a čáry do grafu."""
    ub = max(o[0], pc) * (1 + sig); lb = min(o[0], pc) * (1 - sig); vw = np.cumsum((h + l + c) / 3 * v) / np.maximum(np.cumsum(v), 1e-9); ob = []; t = None

    def zavri(i, px, proc):
        s = slice(t["i"], i + 1); d = t["smer"]; z = (np.r_[l[s], h[s]] / t["vstup"] - 1) * d * 1e4; g = (px / t["vstup"] - 1) * d * 1e4
        ob.append(dict(t, i2=i, vystup=float(px), proc=proc, hrube=g, ciste=g - 2 * P.s14.TICKY * P.s14.TICK / c[t["i"]] * 1e4, max_zisk=float(z.max()), max_ztrata=float(z.min())))

    for m in P.s14.DEC:
        k = m - 571; ex = min(k + 1, 389); px = c[k]; cil = 1 if px > max(ub[k], vw[k]) else (-1 if px < min(lb[k], vw[k]) else 0); poz = t["smer"] if t else 0; proc = "cena se vrátila do pásma nebo za VWAP"
        if m in zak:
            if flat is not None and m >= flat: cil = 0; proc = "zavřeno před Fedem"
            elif cil != poz: cil = 0
        if cil != poz:
            if t: zavri(ex, o[ex], proc); t = None
            if cil: t = dict(smer=cil, i=ex, vstup=float(o[ex]))
    if t: zavri(389, c[389], "konec seance")
    return ob, ub, lb, vw


def obchod_s43(den):
    """Obchod S43 s časem výstupu; výsledek musí sedět s test_s43.den."""
    D, o, h, l, c, mm, A, z, j, _ = den
    if abs(z) < .3: return None
    d = 1 if z > 0 else -1; e = o[j]; st = .25 * A; x, _, k = T43.den(o, h, l, c, mm, A, d, j, .25, True); be = False; sl = e - d * st; T = min(np.searchsorted(mm, 385), len(mm) - 1); q = T
    for q in range(j, T + 1):
        a, b = (l[q], h[q]) if d > 0 else (h[q], l[q])
        if q == T or d * (a - sl) <= 0 or d * (b - e) >= A: break
        if not be and d * (b - e) >= st:
            be = True; sl = e
            if d * (a - e) <= 0: break
    proc = {0: "konec v 15:55 NY", 2: "cíl"}.get(k, "stop na vstupu" if be else "stop")
    return dict(smer=d, i=int(mm[j]), i2=int(mm[q]), vstup=float(e), vystup=float(e + d * x), stop=float(e - d * st), cil=float(e + d * A), proc=proc, R=float((x - T43.BODY) / A * 4))


def den_json(D, i, x43, radek):
    dny, O, H, L, C, V = D; o, h, l, c, v = O[i], H[i], L[i], C[i], V[i]; den = pd.Timestamp(dny[i]).date(); sig = np.abs(C / O[:, :1] - 1)[i - 14:i].mean(0)
    zak, flat = P.fs.zakaz_dne(den); ob, ub, lb, vw = obchody_s14f(o, h, l, c, v, sig, C[i - 1, -1], zak, flat); paka = min(4.0, .02 / radek.sd) * P.CH_K if radek.sd > 0 else 0.0
    t0 = pd.Timestamp(den).tz_localize(P.NY) + pd.Timedelta(minutes=570); cas = lambda k: (t0 + pd.Timedelta(minutes=int(k))).tz_convert("Europe/Prague").strftime("%H:%M"); z = lambda y: [round(float(a), 2) for a in y]
    for t in ob: t.update(cas1=cas(t["i"]), cas2=cas(t["i2"]) if t["proc"] != "konec seance" else cas(390), pct=paka * t["ciste"] / 100)
    s = obchod_s43(x43) if x43 is not None and str(den) >= S43.OD else None
    if s: s.update(cas1=cas(s["i"]), cas2=cas(s["i2"]))
    g = np.arange(0, 390, 5)
    return dict(den=str(den), t0=cas(0), o=z(o[g]), h=z(h.reshape(-1, 5).max(1)), l=z(l.reshape(-1, 5).min(1)), c=z(c[g + 4]), ub=z(ub[g + 4]), lb=z(lb[g + 4]), vw=z(vw[g + 4]), paka=round(paka, 2), s14f=ob, s43=s,
                vzdalenost=round(float(x43[7]), 3) if x43 is not None else None, nesedi=bool(abs(sum(t["ciste"] for t in ob) - radek.ciste_bp) > .5 or len(ob) != radek.obchodu))


def statistika(pct):
    """Čísla z výsledků obchodů v % účtu."""
    p = np.asarray(pct, float); w, q = p[p > 0], p[p <= 0]
    return dict(n=len(p), vyher=len(w), prum=float(p.mean()) if len(p) else None, zisk=float(w.mean()) if len(w) else None, ztrata=float(q.mean()) if len(q) else None, pf=float(w.sum() / -q.sum()) if len(q) and q.sum() < 0 else None)


def twin(dny):
    """Stín Twin pro stránku: výsledky po dnech S14f (den bez řádku S14f, třeba zkrácená seance, se přičte k dalšímu) a obchody."""
    if not TW.DENIK.exists(): return {v: {} for v in TW.VERZE}, []
    D = pd.read_csv(TW.DENIK); O = pd.read_csv(TW.OBCHODY); dny = sorted(dny); r = {v: {} for v in TW.VERZE}
    for q in D.itertuples():
        i = int(np.searchsorted(dny, q.den))
        if i < len(dny): z = r[q.verze].setdefault(dny[i], dict(pct=0.0, n=0)); z["pct"] += q.pct; z["n"] += int(q.obchodu)
    c = lambda t, d: t[11:] if t[:10] == d else f"{int(t[8:10])}. {int(t[5:7])}. {t[11:]}"; mn = lambda t: int((pd.Timestamp(t, tz="Europe/Prague").tz_convert(P.NY).tz_localize(None) - pd.Timestamp(t[:10]) - pd.Timedelta(minutes=570)).total_seconds() // 60)
    return r, [dict(den=q.den, verze=q.verze, model=TW.NAZEV[q.verze], smer=int(q.smer), mo=int(q.mo), cas1=c(q.cas1, q.den), cas2=c(q.cas2, q.den), i=mn(q.cas1) if q.cas1[:10] == q.den else -1, i2=min(389, mn(q.cas2)), vstup=q.vstup, vystup=q.vystup, proc=q.proc, pct=q.pct, mira=q.ciste_bp) for q in O.itertuples()]


def tym(d, s43, mam):
    """Společný účet S14f + Twin průlom + S43 (docs/tym-stin.md). Obchod Twin ze dne bez řádku S14f se přičte k dalšímu dni."""
    dny = sorted(d.den); t = {}
    if TW.OBCHODY.exists():
        for q in pd.read_csv(TW.OBCHODY).query("verze == 'kopie' and mo == 0").itertuples():
            i = int(np.searchsorted(dny, q.den))
            if i < len(dny): t[dny[i]] = t.get(dny[i], 0.) + q.pct
    return TYM.ucet(dict(zip(d.den, d.ucet_CH_pct)), dict(zip(s43.den, s43.ucet_pct)), t, mam)


def main():
    SL.mkdir(parents=True, exist_ok=True); d = pd.read_csv(P.DENIK_DNY).sort_values("den").drop_duplicates("den"); m = P.bez_rolovani(pd.read_parquet(P.ARCHIV)); D = P.matice_dnu(m); dny = [str(x.date()) for x in D[0]]
    X = {str(v[0])[:10]: v for v in T43.priprav(m.tz_convert(P.NY).assign(kon=0), "2026-12-01")}
    for r in d.itertuples():
        f = SL / f"{r.den}.json"
        if not f.exists() and r.den in dny: f.write_text(json.dumps(den_json(D, dny.index(r.den), X.get(r.den), r), ensure_ascii=False))
    d["ucet_CH_pct"] = P.ucet_ch(d); paka = dict(zip(d.den, np.minimum(4.0, .02 / d.sd) * P.CH_K)); G = [json.loads(f.read_text()) for f in sorted(SL.glob("20*.json"))]
    for g in G:  # uložené dny mohou mít velikost, která platila dřív
        g["paka"] = round(float(paka.get(g["den"], g["paka"])), 2)
        for t in g["s14f"]: t["pct"] = float(paka.get(g["den"], g["paka"])) * t["ciste"] / 100
    s43 = pd.read_csv(S43.DENIK) if S43.DENIK.exists() else pd.DataFrame(columns=["den", "smer", "ciste_R", "ucet_pct"])
    tw, ot = twin(list(d.den)); mam = set(pd.read_csv(TW.DENIK).den) if TW.DENIK.exists() else set(); oc = json.loads(TW.OCEK.read_text()); ty = tym(d, s43, mam)
    for g in G: g["twin"] = [t for t in ot if t["den"] == g["den"]]; g["twin_stav"] = "" if g["den"] < TW.OD else "ano" if g["den"] in mam else "ceka"
    lev = np.minimum(4.0, .02 / d.sd) * P.CH_K; konf = json.loads(P.KONFIG.read_text())["backtest"]
    data = dict(vytvoreno=pd.Timestamp.now(tz="Europe/Prague").strftime("%d. %m. %Y %H:%M"), ucet=UCET, dny=[dict(den=r.den, s14f=r.ucet_CH_pct, nejhorsi=min(0.0, float(max(-P.CH_R1 * 100, L * r.nejhorsi_bp / 100))), stop=bool(L * r.nejhorsi_bp / 100 <= -P.CH_R1 * 100)) for r, L in zip(d.itertuples(), lev)],
                s43={r.den: dict(pct=r.ucet_pct, R=r.ciste_R, smer=int(r.smer)) for r in s43.itertuples()}, s43_od=S43.OD, twin=tw, twin_od=TW.OD, twin_nazev=TW.NAZEV, tym={k: dict(pct=v["pct"], n=1, cast=v["cast"]) for k, v in ty.items()}, grafy=G[-DNU_GRAFU:],
                obchody=[dict({k: t[k] for k in ("smer", "cas1", "cas2", "vstup", "vystup", "proc")}, den=g["den"], model=n, pct=t["pct"] if n == "S14f" else t["R"] * S43.RIZIKO, mira=t["ciste"] if n == "S14f" else t["R"], max_zisk=t.get("max_zisk"), max_ztrata=t.get("max_ztrata")) for g in G for n, L in (("S14f", g["s14f"]), ("S43", [g["s43"]] if g["s43"] else [])) for t in L] + ot,
                stat={"S14f": statistika([t["pct"] for g in G for t in g["s14f"]]), "S43": statistika(s43.ucet_pct[s43.smer != 0]), **{v: statistika([t["pct"] for t in ot if t["verze"] == v]) for v in TW.VERZE}}, backtest=dict(s14f_vyher=konf["win_pct"], s14f_sharpe=konf["sharpe"], s14f_vol=.75, s43_vyher=25.6, s43_R=.25, twin={v: dict(vyher=oc[v]["uspesnost_pct"], bp=oc[v]["ciste_bp"]) for v in TW.VERZE}))
    VEN.write_text(SABLONA.read_text().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    e = (1 + d.ucet_CH_pct / 100).prod() - 1; spatne = [g["den"] for g in G if g["nesedi"]]
    k = (1 + np.r_[0, d.ucet_CH_pct] / 100).cumprod(); start, vrch = (k[-1] - 1) * 100, (k[-1] - k.max()) * 100  # hranice docs/latka-a-konec.md
    if start <= -10 or vrch <= -15 or (len(d) >= 250 and start < 0): print(f"KONEC S14f podle pravidla z 2. 1. 2027: od startu {start:+.1f} %, od vrcholu {vrch:+.1f} %, dní {len(d)}.")
    elif start <= -6: print(f"PAUZA S14f: od startu {start:+.1f} %, udělat rozbor.")
    print(f"Report {VEN}: {len(d)} dní, S14f {e * 100:+.2f} % ({e * UCET:+,.0f} USD), poslední den {d.den.iloc[-1]} {d.ucet_CH_pct.iloc[-1]:+.2f} %." + (f" POZOR, obchody nesedí s deníkem: {spatne}" if spatne else " Obchody sedí s deníkem.")); print(TYM.zprava(ty))
    return data


if __name__ == "__main__":
    main()
