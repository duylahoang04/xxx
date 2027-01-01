"""Agent 1, Data: vezme data ze zdrojů zapnutých ve složce zdroje, zapíše je do agenti/data a hlídá výpadky. Neobchoduje.

data/<TRH>/<den>.csv     minutové ceny 9:30–16:00 New York (cas,o,h,l,c,v)
data/zdroje/<zdroj>.csv  signály a čísla (cas_utc,prijato_utc,hodnota,text); signál: 1 nákup, -1 prodej, 0 zavřít
data/vypadky.csv         kdy během seance přestaly chodit ceny
data/stav.json           co je hotové; zapisuje se poslední a ostatní agenti se řídí jím
"""
import csv
import email.utils
import io
import json
import math
import os
import re
import statistics
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import timedelta
from pathlib import Path

import mt5_spojeni
import spolecne as S

SL = ["cas", "o", "h", "l", "c", "v"]
SL_Z = ["cas_utc", "prijato_utc", "hodnota", "text"]
MAX_MB = 50
# jak se sloupce jmenují v běžných exportech (MetaTrader, TradingView); jiné názvy jdou zadat v položce „sloupce“
ZNAME = {"cas": ("cas", "time", "datetime", "timestamp", "created_at", "date"), "hodina": ("hodina",), "open": ("open", "o"), "high": ("high", "h"),
         "low": ("low", "l"), "close": ("close", "c", "last"), "volume": ("volume", "v", "tickvol", "vol", "tick_volume"),
         "text": ("text", "title", "message", "zprava"), "hodnota": ("hodnota", "value", "close")}


class BezPresmerovani(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):  # jinak by klíč odešel i na cizí adresu
        return None


def stahni(z, od, ted) -> str:
    """Stáhne odpověď z webu. {od} v adrese se nahradí časem posledního známého záznamu, ať se nestahuje (a neplatí) vše znovu."""
    od = min(max(od + timedelta(seconds=1), ted - timedelta(days=6)), ted - timedelta(seconds=30))
    url = z["url"].replace("{od}", od.strftime("%Y-%m-%dT%H:%M:%SZ"))
    hlavicky = {"User-Agent": "Mozilla/5.0"}
    if z["klic"]:
        klic = os.environ.get(z["klic"], "").strip()
        if not klic:
            raise RuntimeError(f"ve Windows chybí proměnná {z['klic']} s klíčem")
        hlavicky["Authorization"] = f"Bearer {klic}"
    try:
        with urllib.request.build_opener(BezPresmerovani).open(urllib.request.Request(url, headers=hlavicky), timeout=60) as r:
            data = r.read(MAX_MB * 2**20 + 1)
    except urllib.error.HTTPError as e:
        duvod = {401: "klíč neplatí", 402: "došel kredit", 403: "přístup odmítnut", 429: "moc dotazů"}.get(e.code, "web odmítl dotaz")
        raise RuntimeError(f"{duvod} (kód {e.code})") from None
    except OSError as e:
        raise RuntimeError(f"web neodpovídá: {type(e).__name__}") from None
    if len(data) > MAX_MB * 2**20:
        raise RuntimeError(f"odpověď je větší než {MAX_MB} MB")
    return dekoduj(data)


def dekoduj(b: bytes) -> str:
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):  # MetaTrader ukládá UTF-16
        return b.decode("utf-16")
    try:
        return b.decode("utf-8-sig")
    except UnicodeDecodeError:
        return b.decode("cp1250", "replace")


def na_radky(text: str, format: str, polozky: str):
    """Jakýkoli formát -> (seznam slovníků, poznámka)."""
    if format == "json":
        x = json.loads(text)
        for k in filter(None, polozky.split(".")):
            if not isinstance(x, dict) or k not in x:
                if isinstance(x, dict) and (x.get("errors") or x.get("error")):
                    raise RuntimeError("web vrátil chybu: " + json.dumps(x.get("errors") or x["error"], ensure_ascii=False)[:150])
                return [], f"v odpovědi teď není „{k}“, nejspíš nic nového"
            x = x[k]
        if not isinstance(x, list) or not all(isinstance(r, dict) for r in x):
            raise RuntimeError("v JSON jsem nenašel seznam záznamů, zkontroluj „polozky“")
        return x, ""
    if format == "rss":
        if "<!DOCTYPE" in text or "<!ENTITY" in text:
            raise RuntimeError("RSS obsahuje nepovolené definice")
        ven = []
        for e in ET.fromstring(text).iter():
            if e.tag.split("}")[-1] in ("item", "entry"):
                d = {u.tag.split("}")[-1]: "".join(u.itertext()).strip() for u in e}
                ven.append({"cas": d.get("pubDate") or d.get("published") or d.get("updated") or d.get("date"),
                            "text": " ".join(filter(None, [d.get("title"), d.get("description") or d.get("summary")]))})
        return ven, ""
    if format == "text":  # řádek = „2027-01-04 15:32 zpráva“
        ven = []
        for r in text.splitlines():
            m = re.match(r"[\s>*\-]*(\d{4}-\d\d-\d\d[ T]\d{1,2}:\d\d(?::\d\d)?|\d{1,2}\. ?\d{1,2}\. ?\d{4} \d{1,2}:\d\d)[\s|:,\-]+(.+)", r)
            if m:
                ven.append({"cas": m[1], "text": m[2].strip()})
        return ven, "" if ven else "žádný řádek nezačíná datem a časem"
    prvni = next((r for r in text.splitlines() if r.strip()), "")
    oddel = max("\t;,", key=prvni.count)
    return list(csv.DictReader(io.StringIO(text), delimiter=oddel)), ""


def na_cas(x, pasmo: str):
    """Čas z exportu -> UTC. Umí sekundy i milisekundy od roku 1970, ISO, MetaTrader 2027.01.04 15:30 a 4. 1. 2027 15:30."""
    x = str(x).strip()
    if re.fullmatch(r"\d{10}(\d{3})?(\.\d+)?", x):
        c = float(x)
        return S.datetime.fromtimestamp(c / 1000 if c > 1e11 else c, S.timezone.utc)
    y = re.sub(r"^(\d{4})\.(\d\d)\.(\d\d)", r"\1-\2-\3", x)
    m = re.match(r"(\d{1,2})\. ?(\d{1,2})\. ?(\d{4})(.*)", y)
    if m:
        y = f"{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}{m[4]}"
    y = re.sub(r"([ T])(\d):", r"\g<1>0\2:", y)
    try:
        t = S.datetime.fromisoformat(y.replace("Z", "+00:00"))
    except ValueError:
        t = email.utils.parsedate_to_datetime(x)  # RSS; neplatný čas vyhodí ValueError
    return t.astimezone(S.timezone.utc) if t.tzinfo else S.na_utc(t, pasmo)


def sloupce(radek: dict, z: dict) -> dict:
    """{naše jméno: jméno sloupce ve zdroji}"""
    cista = {re.sub(r"[<>\s]", "", str(k)).lower(): k for k in radek if k}
    ven = {}
    for nas, mozna in ZNAME.items():
        if nas in z["sloupce"]:
            if z["sloupce"][nas] not in radek:
                raise RuntimeError(f"sloupec „{z['sloupce'][nas]}“ ve zdroji není")
            ven[nas] = z["sloupce"][nas]
        else:
            ven[nas] = next((cista[m] for m in mozna if m in cista), None)
    if {"date", "time"} <= set(cista) and "cas" not in z["sloupce"]:  # MetaTrader má datum a čas zvlášť
        ven["cas"], ven["hodina"] = cista["date"], cista["time"]
    return ven


def cislo(x) -> float:
    c = float(str(x).strip().replace("\u00a0", "").replace(" ", "").replace(",", "."))
    if not math.isfinite(c):
        raise ValueError("není číslo")
    return c


def cas_radku(r, sl, z):
    return na_cas(f"{r[sl['cas']]} {r[sl['hodina']]}" if sl["hodina"] else r[sl["cas"]], z["pasmo"])


def ceny(radky, z, ted):
    """{den: {minuta: [o,h,l,c,v]}}, jen hotové minuty americké seance."""
    if not radky:
        return {}, 0
    sl = sloupce(radky[0], z)
    chybi = [k for k in ("cas", "open", "high", "low", "close") if not sl[k]]
    if chybi:
        raise RuntimeError("v cenách chybí sloupce: " + ", ".join(chybi))
    ven, vadne, casy = {}, 0, []
    for r in radky:
        try:
            t = cas_radku(r, sl, z)
            o, h, l, c = (cislo(r[sl[k]]) for k in ("open", "high", "low", "close"))
            v = cislo(r[sl["volume"]] or 0) if sl["volume"] else 0
            if min(o, h, l, c) <= 0 or h < max(o, l, c) or l > min(o, c):
                raise ValueError
        except (ValueError, TypeError, KeyError, OverflowError):
            vadne += 1
            continue
        casy.append(t)
        n = S.ny(t); m = n.hour * 60 + n.minute
        if n.weekday() < 5 and S.OTEVRENI <= m < S.ZAVRENI and t + timedelta(minutes=1) <= ted:
            ven.setdefault(n.date().isoformat(), {})[m] = [o, h, l, c, int(v)]
    casy.sort()
    if len(casy) > 2 and statistics.median((b - a).total_seconds() for a, b in zip(casy, casy[1:])) != 60:
        raise RuntimeError("potřebuji minutové svíčky, tyhle mají jiný krok")
    return ven, vadne


def obsahuje(text, slova):
    return any(re.search(rf"(?<!\w){re.escape(s.strip())}(?!\w)", text, re.I) for s in slova)


def zaznamy(radky, z, ted):
    """Signály nebo čísla -> [(čas, hodnota, text)]."""
    if not radky:
        return [], 0, False
    sl = sloupce(radky[0], z)
    co = "text" if z["druh"] == "signaly" else "hodnota"
    if not sl["cas"] or not sl[co]:
        raise RuntimeError(f"ve zdroji chybí sloupec s časem nebo „{co}“, doplň „sloupce“")
    ven, vadne, budouci = [], 0, False
    for r in radky:
        try:
            t = cas_radku(r, sl, z)
            if t > ted + timedelta(minutes=2):
                budouci = True
                continue
            if co == "hodnota":
                ven.append((t, cislo(r[sl[co]]), ""))
                continue
        except (ValueError, TypeError, KeyError, OverflowError):
            vadne += 1
            continue
        text = re.sub(r"\s+", " ", str(r[sl["text"]] or "")).strip()
        if z["musi"] and not obsahuje(text, z["musi"]):
            continue
        smery = [h for k, h in (("nakup", 1), ("prodej", -1), ("zavrit", 0)) if obsahuje(text, z["slova"].get(k, []))]
        if len(smery) == 1:  # nic, nebo nákup i prodej najednou = není jasný signál
            ven.append((t, smery[0], text[:200]))
    return ven, vadne, budouci


def nacti_den(cesta) -> dict:
    return {S.minuty(r["cas"]): [float(r[k]) for k in "ohlc"] + [int(r["v"])] for r in S.cti_csv(cesta)}


def uplny(den: str, m: dict, ted) -> bool:
    """Stejné měřítko jako backtest: začíná 9:30 a má aspoň 370 minut. Dnešek až po zavření."""
    n = S.ny(ted)
    po_zavreni = den < n.date().isoformat() or (den == n.date().isoformat() and n.hour * 60 + n.minute > S.ZAVRENI and 959 in m)
    return po_zavreni and len(m) >= 370 and S.OTEVRENI in m


def soubory_slozky(z):
    sl = Path(z["cesta"]) if z["cesta"] else S.KOREN / "vstup" / z["jmeno"]
    if not z["cesta"]:
        sl.mkdir(parents=True, exist_ok=True)
    if not sl.is_dir():
        raise RuntimeError(f"složka {sl} neexistuje")
    return sorted((c for c in sl.iterdir() if c.is_file() and c.suffix.lower() in (".csv", ".txt", ".md", ".json")), key=lambda c: (c.stat().st_mtime, c.name))


def obnov(z: dict, minule: dict, ted) -> dict:
    """Načte jeden zdroj, uloží nové údaje a vrátí jeho stav."""
    ceny_ = z["druh"] == "ceny"
    cil = S.DATA / "zdroje" / f"{z['jmeno']}.csv"
    stare = [] if ceny_ else S.cti_csv(cil)
    davky, nactene, poznamky = [], {}, []
    if z["odkud"] == "mt5":
        posl = minule.get("ceny", {}).get("posledni_den") if minule.get("verze") == z["verze"] else ""
        dni = (ted.date() - S.date.fromisoformat(posl)).days + 2 if posl else 31
        davky.append(mt5_spojeni.svicky(z, min(dni, 31) * 1440, ted))  # jen to, co od minula chybí
    elif z["odkud"] == "web":
        od = max((S.datetime.fromisoformat(r["cas_utc"]) for r in stare), default=ted - timedelta(days=1))
        videno = minule.get("videno")
        if videno:  # i příspěvky, které nebyly signál, už stahovat nemusíme
            od = max(od, S.datetime.fromisoformat(videno))
        r, p = na_radky(stahni(z, od, ted), z["format"], z["polozky"])
        davky.append(r); poznamky.append(p)
    else:
        for c in soubory_slozky(z):
            st = c.stat(); otisk = f"{st.st_mtime_ns}-{st.st_size}"
            nactene[c.name] = otisk
            if minule.get("verze") == z["verze"] and minule.get("soubory", {}).get(c.name) == otisk:
                continue
            if st.st_size > MAX_MB * 2**20:
                raise RuntimeError(f"{c.name} je větší než {MAX_MB} MB")
            pripona = c.suffix.lower()
            text = dekoduj(c.read_bytes())
            tabulka = ceny_ or z["druh"] == "cisla"  # MetaTrader někdy ukládá tabulku jako .txt
            format = {".json": "json", ".csv": "csv"}.get(pripona, "csv" if tabulka else "text")
            try:
                r, p = na_radky(text, format, z["polozky"])
            except (ValueError, RuntimeError) as e:
                raise RuntimeError(f"{c.name}: {e}") from None
            davky.append(r); poznamky.append(p and f"{c.name}: {p}")
        if not nactene:
            poznamky.append("složka je zatím prázdná")
    vadne, budouci, videno = 0, False, minule.get("videno", "")
    nove_dny, nove = {}, []
    for r in davky:
        if ceny_:
            d, v = ceny(r, z, ted)
            for den, m in d.items():
                nove_dny.setdefault(den, {}).update(m)
        else:
            d, v, b = zaznamy(r, z, ted)
            budouci |= b
            nove += d
        vadne += v
        if z["odkud"] == "web" and r:
            sl = sloupce(r[0], z); casy = []
            for x in r:
                try:
                    casy.append(cas_radku(x, sl, z))
                except (ValueError, TypeError, KeyError, OverflowError):
                    pass
            videno = max([videno] + [t.isoformat(timespec="seconds") for t in casy if t <= ted])
    if budouci:  # řádky s časem v budoucnu se zkusí znovu, soubor se nebere jako hotový
        nactene = {k: "" for k in nactene}
        poznamky.append("některé řádky mají čas v budoucnu, čekají (nebo nesedí „pasmo“)")
    if vadne:
        poznamky.append(f"přeskočeno nečitelných řádků: {vadne}")
    stav = dict(druh=z["druh"], trh=z["trh"], platnost=z["platnost"], verze=z["verze"], soubory=nactene, videno=videno, chyba="")
    if ceny_:
        sl = S.DATA / z["trh"]
        for den, m in nove_dny.items():
            m = nacti_den(sl / f"{den}.csv") | m
            S.zapis_csv(sl / f"{den}.csv", SL, [dict(zip(SL, [S.hhmm(k)] + m[k])) for k in sorted(m)])
        dny = {c.stem: nacti_den(c) for c in sorted(sl.glob("20*.csv"))[-90:]}
        if dny:
            posl = max(dny)
            stav["posledni"] = f"{posl} {S.hhmm(max(dny[posl]))} NY"
        elif nactene or davky:
            poznamky.append("žádná minuta nepadla do 9:30–16:00 New York, zkontroluj „pasmo“")
        stav["ceny"] = dict(posledni_den=max(dny, default=""), posledni_minuta=S.hhmm(max(dny[max(dny)])) if dny else "", uplne_dny=[d for d in dny if uplny(d, dny[d], ted)])
    else:
        # stejný čas a text (u čísel stejný čas) už máme; první zápis platí
        klic = lambda t, text: (t, text if z["druh"] == "signaly" else "")
        zname = {klic(r["cas_utc"], r["text"]) for r in stare}
        for t, h, text in sorted(nove):
            k = klic(t.isoformat(timespec="seconds"), text)
            if k not in zname:
                zname.add(k)
                stare.append(dict(cas_utc=k[0], prijato_utc=ted.isoformat(timespec="seconds"), hodnota=h, text=text))
        stare.sort(key=lambda r: r["cas_utc"])
        S.zapis_csv(cil, SL_Z, stare)
        if stare:
            p = stare[-1]
            smer = {1.0: "nákup", -1.0: "prodej", 0.0: "zavřít"}[float(p["hodnota"])] if z["druh"] == "signaly" else p["hodnota"]
            stav["posledni"] = f"{smer}, {S.datetime.fromisoformat(p['cas_utc']).astimezone():%d. %m. %H:%M}"
    stav["poznamka"] = "; ".join(filter(None, poznamky))
    return stav


def hlidej_vypadky(stav: dict, zive: set, ted) -> None:
    """Během seance spočítá, jak jsou ceny staré, a u živých zdrojů (web, mt5) zapíše začátek a konec výpadku."""
    den, m = S.seance(ted)
    try:
        limit = S.nacti_riziko()["vypadek_min"]
    except S.ChybaZadani:
        limit = 3
    vypadky = S.cti_csv(S.DATA / "vypadky.csv")
    for trh, d in stav["trhy"].items():
        d["stari_min"] = None
        if m is not None and S.OTEVRENI + 1 < m < S.ZAVRENI and den not in S.ZKRACENE:
            posl = S.minuty(d["posledni_minuta"]) + 1 if d["posledni_den"] == den else S.OTEVRENI
            d["stari_min"] = m - posl
        d["vypadek"] = d["stari_min"] is not None and d["stari_min"] >= limit
        otevreny = next((v for v in vypadky if v["trh"] == trh and not v["konec_ny"]), None)
        if trh in zive and d["vypadek"] and not otevreny:
            vypadky.append(dict(den=den, trh=trh, zacatek_ny=S.hhmm(m - d["stari_min"]), konec_ny="", duvod=d["chyba"]))
        elif otevreny and not d["vypadek"]:
            otevreny["konec_ny"] = S.hhmm(m) if m is not None and den == otevreny["den"] and m < S.ZAVRENI else "konec dne"
    S.zapis_csv(S.DATA / "vypadky.csv", ["den", "trh", "zacatek_ny", "konec_ny", "duvod"], vypadky)


def main(ted=None) -> None:
    ted = ted or S.ted()
    zdroje, chyby = S.vsechny_zdroje()
    minule = S.cti_json(S.DATA / "stav.json", {}).get("zdroje", {})
    stav = {"trhy": {}, "zdroje": {}}
    for z in zdroje:
        m = minule.get(z["jmeno"], {})
        try:
            s = obnov(z, m, ted)
        except Exception as e:  # jeden zdroj nesmí zastavit ostatní; chybu uvidí agent 2 i Přehled
            s = m | dict(druh=z["druh"], trh=z["trh"], platnost=z["platnost"], chyba=str(e)[:200])
        s["zkontrolovano"] = ted.isoformat(timespec="seconds")
        stav["zdroje"][z["jmeno"]] = s
        if z["druh"] == "ceny":
            stav["trhy"][z["trh"]] = {"posledni_den": "", "posledni_minuta": "", "uplne_dny": []} | s.get("ceny", {}) | {"chyba": s["chyba"], "poznamka": s.get("poznamka", "")}
        print(z["jmeno"], s["chyba"] or s.get("poznamka") or "v pořádku")
    for j, c in chyby.items():
        print(j, "chyba:", c)
    hlidej_vypadky(stav, {z["trh"] for z in zdroje if z["druh"] == "ceny" and z["odkud"] != "slozka"}, ted)
    stav["cas"] = ted.isoformat(timespec="seconds")
    S.zapis_text(S.DATA / "stav.json", json.dumps(stav, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
