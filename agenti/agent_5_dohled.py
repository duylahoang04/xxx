"""Agent 5, Dohled: změří skluz, sepíše přehled a po zavření burzy denní report. Nic neobchoduje.

Přehled agentů.md se přepisuje, když se něco změní, jinak po 15 minutách. Report: reporty/<den>.md.
Když je ve Windows proměnná AGENT_REPORT s adresou Discord webhooku, report se tam jednou denně pošle.
"""
import os
import re
import urllib.request

import spolecne as S

nazev = lambda slozka, j: f"[[agenti/{slozka}/{j}\\|{j}]]"
cas = lambda t: f"{t.astimezone():%d. %m. %Y %H:%M}"


def ucet(radky):
    soucin = 1.0
    for r in radky:
        soucin *= 1 + float(r["ucet_pct"]) / 100
    return (soucin - 1) * 100


def nacti():
    sig = S.cti_json(S.DATA / "signal.json", {"strategie": {}, "chyby": {}})
    return dict(stav=S.cti_json(S.DATA / "stav.json", {"trhy": {}, "zdroje": {}}), sig=sig,
                riz=S.cti_json(S.DATA / "riziko.json", {"chyba": "", "strategie": {}, "mt5": None}), ex=S.cti_json(S.DATA / "exekuce_stav.json", {"chyba": ""}),
                dny={j: [r for r in S.cti_csv(S.OBCHODY / j / "dny.csv") if r["verze"] == s["verze"]] for j, s in sig["strategie"].items()},
                obchody={j: [r for r in S.cti_csv(S.OBCHODY / j / "obchody.csv") if r["verze"] == s["verze"]] for j, s in sig["strategie"].items()},
                prikazy=S.cti_csv(S.OBCHODY / "mt5_prikazy.csv"), vypadky=S.cti_csv(S.DATA / "vypadky.csv"), mt5=S.cti_json(S.DATA / "riziko_mt5.json", {}))


def skluz(prikazy, sig):
    """Kolik bodů stálo plnění proti středu trhu (půl spreadu + skluz) a kolik s tím strategie počítá."""
    x = [float(p["zhorseni_bodu"]) for p in prikazy if p["zhorseni_bodu"]]
    if not x:
        return "zatím není co měřit"
    s = sig["strategie"].get(prikazy[-1]["strategie"])
    z = [float(p["zpozdeni_s"]) for p in prikazy if p["zpozdeni_s"]]
    return (f"průměr {S.cz(sum(x) / len(x), 3, ' bodu')}, nejhorší {S.cz(max(x), 3, ' bodu')} na stranu z {len(x)} plnění"
            + (f"; strategie počítá s {S.cz(s['naklad'], 3, ' bodu')}" if s else "") + (f"; příkaz odešel průměrně {sum(z) / len(z):.0f} s po signálu" if z else ""))


def prehled(x, ted):
    sig, riz = x["sig"], x["riz"]
    t = ["## Strategie nanečisto", "", "| Strategie | Trh | Teď | Dnes | Účet od začátku | Dnů / obchodů | Počítá se od | Poznámka |", "|---|---|---|---|---|---|---|---|"]
    for j, s in sig["strategie"].items():
        d, r = s["dnes"], (riz["strategie"].get(j) or {}).get("dnes")
        ted_ = "bez pozice"
        if r and r["poznamka"]:
            ted_ = "neobchoduje: " + r["poznamka"]
        elif r and r["denni_stop"] == "ano":
            ted_ = "bez pozice, zasáhl denní stop"
        elif d and d.get("otevrena"):
            ted_ = f"{d['otevrena']['smer']} od {d['otevrena']['vstup_ny']} NY za {d['otevrena']['vstup']}"
        ostre = [q for q in x["dny"][j] if q["rezim"] == "naživo"]
        t.append(f"| {nazev('strategie', j)} | {s['trh']} | {S.bunka(ted_)} | {S.cz(r['ucet_pct']) if r else '–'} | {S.cz(ucet(ostre))} | {len(ostre)} / {sum(int(q['obchodu']) for q in ostre)} | {s['start']} | {S.bunka(s['poznamka'])} |")
    for j, c in sig["chyby"].items():
        t.append(f"| {nazev('strategie', j)} | | **neběží** | | | | | chyba: {S.bunka(c)} |")
    if not sig["strategie"] and not sig["chyby"]:
        t.append("| žádná není zapnutá | | | | | | | |")
    t += ["", "## Riziko a MT5", ""]
    if riz["chyba"]:
        t.append(f"- **Riziko má chybu, neobchoduje se:** {S.bunka(riz['chyba'])}")
    if riz["mt5"] is None:
        t.append("- Příkazy do MT5 jsou vypnuté, zapneš je v [[agenti/nastaveni/Exekuce|Exekuci]].")
    else:
        m = riz["mt5"]
        t.append(f"- Demo účet: {'**povoleno**' if m['povoleno'] else '**zákaz**, ' + S.bunka(m['duvod'])}" + (", vše se zavírá" if m["zavrit_vse"] else ""))
        if x["ex"]["chyba"]:
            t.append(f"- Exekuce hlásí: {S.bunka(x['ex']['chyba'])}")
        t.append(f"- Skluz: {skluz(x['prikazy'], sig)}")
    t += ["", "## Posledních 20 obchodů nanečisto", "", "| Strategie | Den | Režim | Směr | Vstup NY | Výstup NY | Důvod | Čistě před pákou |", "|---|---|---|---|---|---|---|---|"]
    vse = [(j, o) for j, ob in x["obchody"].items() for o in ob]
    for j, o in sorted(vse, key=lambda y: (y[1]["den"], y[1]["vstup_ny"]), reverse=True)[:20]:
        t.append(f"| {j} | {o['den']} | {o['rezim']} | {o['smer']} | {o['vstup_ny']} | {o['vystup_ny']} | {o['duvod']} | {S.cz(float(o['ciste_pct']))} |")
    t += ["", "Řádky „zpětně“ jsou jen ukázka na starších dnech a do účtu se nepočítají.", "", "## Zdroje dat", "", "| Zdroj | Co dává | Poslední údaj | Stav |", "|---|---|---|---|"]
    for j, z in x["stav"]["zdroje"].items():
        co = f"ceny {z['trh']}" if z["druh"] == "ceny" else {"signaly": "signály", "cisla": "čísla"}[z["druh"]]
        t.append(f"| {nazev('zdroje', j)} | {co} | {z.get('posledni', '–')} | {S.bunka(z['chyba'] or z.get('poznamka') or 'v pořádku')} |")
    chyby = S.vsechny_zdroje()[1]
    for j, c in chyby.items():
        t.append(f"| {nazev('zdroje', j)} | | | chyba: {S.bunka(c)} |")
    if not x["stav"]["zdroje"] and not chyby:
        t.append("| žádný není zapnutý | | | |")
    for trh, d in x["stav"]["trhy"].items():
        if d.get("vypadek"):
            t += ["", f"> [!warning] Ceny {trh} nechodí už {d['stari_min']} min."]
    return "\n".join(t) + "\n"


def uloz_prehled(telo, ted):
    c = S.KOREN / "Přehled agentů.md"
    stary = c.read_text(encoding="utf-8") if c.exists() else ""
    bez_cisel = lambda x: re.sub(r"[+-]?\d+([.,]\d+)?", "#", x)  # kvůli samotným číslům se nepřepisuje každou minutu
    minule = S.cti_json(S.DATA / "dohled.json", {})
    if bez_cisel(telo) in bez_cisel(stary) and minule.get("prehled") and (ted - S.datetime.fromisoformat(minule["prehled"])).total_seconds() < 900:
        return
    hlava = ["# Přehled agentů", "", f"> [!info] Naposledy {cas(ted)}", "> Tuhle poznámku přepisuje agent, neupravuj ji. Denní reporty jsou ve složce `agenti/reporty`.", ""]
    if ted.date().isoformat() > S.KALENDAR_DO:
        hlava += ["> [!warning] Kalendář svátků a zasedání Fedu v `spolecne.py` skončil, je potřeba ho doplnit.", ""]
    S.zapis_text(c, "\n".join(hlava) + "\n" + telo)
    S.zapis_text(S.DATA / "dohled.json", S.json.dumps(minule | dict(prehled=ted.isoformat())))


def report(x, den):
    t = [f"# Report {S.date.fromisoformat(den):%d. %m. %Y}", "", "## Nanečisto", ""]
    for j, dny in x["dny"].items():
        r = next((r for r in dny if r["den"] == den and r["rezim"] == "naživo"), None)
        if not r:
            t.append(f"- **{j}:** den není uzavřený (chybí ceny nebo měření ještě nezačalo)")
            continue
        do = ucet([q for q in dny if q["rezim"] == "naživo" and q["den"] <= den])
        t.append(f"- **{j}:** dnes {S.cz(float(r['ucet_pct']))}, od začátku {S.cz(do)}, obchodů {r['obchodu']}" + (", zasáhl denní stop" if r["denni_stop"] == "ano" else "") + (f" ({r['poznamka']})" if r["poznamka"] else ""))
        for o in x["obchody"][j]:
            if o["den"] == den:
                t.append(f"  - {o['smer']} {o['vstup_ny']}–{o['vystup_ny']} NY, {o['vstup']} → {o['vystup']}, {o['duvod']}, {S.cz(float(o['ciste_pct']))} před pákou")
    if not x["dny"]:
        t.append("- žádná strategie neběží")
    p = [q for q in x["prikazy"] if q["den_ny"] == den]
    m = x["mt5"]
    if p or m.get("den") == den:
        t += ["", "## MT5 demo", ""]
        if m.get("den") == den:
            t.append(f"- Účet: {m['equity']:.2f} {m['mena']}, dnes {S.cz((m['equity'] / m['den_start'] - 1) * 100)}, od začátku {S.cz((m['equity'] / m['zaklad'] - 1) * 100)}")
            t += [f"- **Vypnuto:** {d} stop ({S.cz(v['ztrata_pct'])})" for d, v in m["vypnuto"].items()]
        t.append(f"- Skluz dnes: {skluz(p, x['sig'])}")
        t.append(f"- Skluz celkem: {skluz(x['prikazy'], x['sig'])}")
        t += [f"  - {q['cas'][11:16]} {q['akce']} {q['objem']} {q['symbol']} za {q['cena_plneni'] or '–'}, {S.bunka(q['duvod'])}" + ("" if q["vysledek"] == "ok" else f" (**{S.bunka(q['vysledek'])}**)") for q in p]
    v = [q for q in x["vypadky"] if q["den"] == den]
    t += ["", "## Data", ""] + ([f"- výpadek {q['trh']} {q['zacatek_ny']}–{q['konec_ny'] or '?'} NY {S.bunka(q['duvod'])}" for q in v] or ["- bez zaznamenaného výpadku"])
    return "\n".join(t) + "\n"


def posli(text, adresa):
    if not adresa.startswith("https://"):
        raise RuntimeError("AGENT_REPORT musí být adresa https://")
    text = text if len(text) < 1900 else text[:1900] + "\n…"
    r = urllib.request.Request(adresa, json_bajty(text), {"Content-Type": "application/json", "User-Agent": "agenti"})
    with urllib.request.urlopen(r, timeout=30):
        pass


def json_bajty(text):
    return S.json.dumps({"content": text, "allowed_mentions": {"parse": []}}).encode()


def main(ted=None):
    ted = ted or S.ted()
    x = nacti()
    uloz_prehled(prehled(x, ted), ted)
    den, m = S.seance(ted)
    dny = {r["den"] for d in x["dny"].values() for r in d if r["rezim"] == "naživo"}
    if m is not None and m >= S.ZAVRENI + 5:
        dny.add(den)
    for d in sorted(dny)[-5:]:  # starší dny se doplní, když ceny dorazí později
        S.zapis_text(S.REPORTY / f"{d}.md", report(x, d))
    minule = S.cti_json(S.DATA / "dohled.json", {})
    adresa = os.environ.get("AGENT_REPORT", "").strip()
    if adresa and m is not None and m >= S.ZAVRENI + 5 and minule.get("poslano") != den:
        S.zapis_text(S.DATA / "dohled.json", S.json.dumps(minule | dict(poslano=den)))  # raději neposlat než posílat dokola
        try:
            posli(report(x, den), adresa)
        except (OSError, ValueError) as e:  # adresa je tajná, do chyby nepatří
            raise RuntimeError(f"report se nepodařilo odeslat: {type(e).__name__}") from None


if __name__ == "__main__":
    main()
