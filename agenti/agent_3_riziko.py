"""Agent 3, Riziko: schvaluje obchody a při limitu ztráty vypne všechno. Limity jsou v nastaveni/Riziko.md.

Účet nanečisto: dny od agenta 2 přepočítá na účet s denním, týdenním a celkovým stopem.
Účet MT5: hlídá skutečný stav účtu. Když něco nejde ověřit, obchod nepovolí.
Výstup: data/riziko.json. Paměť limitů MT5: data/riziko_mt5.json.
"""
import mt5_spojeni
import spolecne as S


def na_ucet(r, p, limity):
    """Výsledek dne na účtu v % s denním stopem (stejný výpočet jako paper/s14_papir.py, režim challenge)."""
    limit = limity["denni_stop_pct"] / 100
    if p * r["nejhorsi"] <= -limit:
        return (-limit - p * r["naklad"] * (1 + 0.25 / 0.975) / r["zaver"]) * 100, True  # skluz navíc: u NQ 0,25 bodu, jinde ve stejném poměru
    return p * r["ciste"] * 100, False


def brzda(limity, radky, den):
    """Týdenní a celkový stop účtu nanečisto z předchozích dnů. Vrací důvod, proč se ten den neobchoduje."""
    soucin = 1.0
    for r in radky:
        soucin *= 1 + float(r["ucet_pct"]) / 100
    if (soucin - 1) * 100 <= -limity["celkovy_stop_pct"]:
        return f"celkový stop: účet je {S.cz((soucin - 1) * 100, 1)}, rozhodni, jak dál"
    tyden = S.date.fromisoformat(den).isocalendar()[:2]
    if sum(float(r["ucet_pct"]) for r in radky if S.date.fromisoformat(r["den"]).isocalendar()[:2] == tyden) <= -limity["tydenni_stop_pct"]:
        return "týdenní stop: do pondělí se neobchoduje"
    return ""


def papir(jmeno, s, limity):
    """Schválí dny jedné strategie na jejím účtu nanečisto."""
    ostre = [r for r in S.cti_csv(S.OBCHODY / jmeno / "dny.csv") if r["verze"] == s["verze"] and r["rezim"] == "naživo"]
    ven = dict(dny=[], obchody=[], dnes=None)

    def den(d, pred):
        r = dict(den=d["den"], verze=s["verze"], rezim=d["rezim"], obchodu=0, ciste_pct=0, paka=0, ucet_pct=0, denni_stop="ne",
                 poznamka=d["vynechat"] or brzda(limity, pred, d["den"]))
        if not r["poznamka"]:
            p = min(d["paka"], limity["max_paka"])
            u, stop = na_ucet(d | {"naklad": s["naklad"]}, p, limity)
            r |= dict(obchodu=len(d["obchody"]), ciste_pct=round(d["ciste"] * 100, 4), paka=round(p, 3), ucet_pct=round(u, 4), denni_stop="ano" if stop else "ne")
        return r

    for d in s["dny"]:
        r = den(d, ostre if d["rezim"] == "naživo" else [])
        ven["dny"].append(r)
        if not r["poznamka"]:
            ven["obchody"] += [dict(den=d["den"], verze=s["verze"], rezim=d["rezim"]) | o for o in d["obchody"]]
        if d["rezim"] == "naživo":
            ostre.append(r)
    if s["dnes"]:
        ven["dnes"] = den(s["dnes"], [r for r in ostre if r["den"] < s["dnes"]["den"]])
    return ven


def mt5_ucet(limity, ex, sig, stav, ted):
    """Smí se na demo účtu otevřít obchod? A nemá se všechno zavřít?"""
    u = mt5_spojeni.demo_ucet(mt5_spojeni.pripoj(ex.get("terminal", "")), ex["ucet"])
    den = ted.astimezone().date(); tyden = "-".join(map(str, den.isocalendar()[:2])); den = den.isoformat()
    p = S.cti_json(S.DATA / "riziko_mt5.json", {})
    if p.get("ucet") != u.login:
        p = dict(ucet=u.login, zaklad=u.balance, vypnuto={})
    if p.get("den") != den:
        p |= dict(den=den, den_start=max(u.balance, u.equity))
    if p.get("tyden") != tyden:
        p |= dict(tyden=tyden, tyden_start=max(u.balance, u.equity))
    for druh, klic, od in (("denní", "denni_stop_pct", p["den_start"]), ("týdenní", "tydenni_stop_pct", p["tyden_start"]), ("celkový", "celkovy_stop_pct", p["zaklad"])):
        plati = {"denní": den, "týdenní": tyden, "celkový": limity[klic]}[druh]  # celkový stop drží, dokud se v nastavení nezmění limit
        if p["vypnuto"].get(druh, {}).get("plati") != plati:
            p["vypnuto"].pop(druh, None)
        if u.equity <= od * (1 - limity[klic] / 100) and druh not in p["vypnuto"]:
            p["vypnuto"][druh] = dict(plati=plati, kdy=ted.isoformat(timespec="seconds"), ztrata_pct=round((u.equity / od - 1) * 100, 2))
    p |= dict(equity=u.equity, mena=u.currency)
    S.zapis_text(S.DATA / "riziko_mt5.json", S.json.dumps(p, ensure_ascii=False, indent=1))
    ven = dict(povoleno=True, zavrit_vse=False, duvod="", equity=u.equity, zbyva_dnes=u.equity - p["den_start"] * (1 - limity["denni_stop_pct"] / 100), max_paka=limity["max_paka"])

    def zakaz(duvod, zavrit=False):
        ven.update(povoleno=False, zavrit_vse=ven["zavrit_vse"] or zavrit, duvod=ven["duvod"] or duvod)
    if limity["stop"]:
        zakaz("ruční stop v nastavení", True)
    for druh, v in p["vypnuto"].items():
        zakaz(f"{druh} stop ({S.cz(v['ztrata_pct'])})", True)
    s = sig["strategie"].get(ex["strategie"])
    if not s:
        zakaz(f"strategie {ex['strategie']} neběží: " + sig["chyby"].get(ex["strategie"], "není zapnutá"))
    else:
        trh = stav["trhy"].get(s["trh"])
        if not trh or trh.get("stari_min") is None:
            zakaz("mimo seanci nebo bez cen")
        elif trh["vypadek"]:
            zakaz(f"výpadek cen {trh['stari_min']} min", trh["stari_min"] >= limity["vypadek_zavri_min"])
    return ven


def main(ted=None):
    ted = ted or S.ted()
    sig = S.cti_json(S.DATA / "signal.json", {"cas": "", "strategie": {}, "chyby": {}})
    stav = S.cti_json(S.DATA / "stav.json", {"trhy": {}, "zdroje": {}})
    ven = dict(cas=ted.isoformat(timespec="seconds"), chyba="", strategie={}, mt5=None)
    nic = dict(povoleno=False, zavrit_vse=False)
    try:
        limity = S.nacti_riziko()
        ven["strategie"] = {j: papir(j, s, limity) for j, s in sig["strategie"].items()}
        try:
            ex = S.nacti_exekuci()
            if ex["kam"] == "mt5_demo":
                ven["mt5"] = mt5_ucet(limity, ex, sig, stav, ted)
        except Exception as e:  # co nejde ověřit, to se nepovolí
            ven["mt5"] = nic | dict(duvod=str(e)[:200])
    except S.ChybaZadani as e:
        ven["chyba"] = str(e); ven["mt5"] = nic | dict(duvod=str(e))
    S.zapis_text(S.DATA / "riziko.json", S.json.dumps(ven, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
