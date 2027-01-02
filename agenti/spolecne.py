"""Společné věci všech agentů: cesty, newyorský čas, čtení zadání strategie. Jen standardní Python, nic se neinstaluje."""
import ast
import csv
import hashlib
import json
import os
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

KOREN = Path(__file__).resolve().parent
DATA, OBCHODY, STRATEGIE, ZDROJE = KOREN / "data", KOREN / "obchody", KOREN / "strategie", KOREN / "zdroje"
NASTAVENI, REPORTY = KOREN / "nastaveni", KOREN / "reporty"
OTEVRENI, ZAVRENI = 570, 960  # 9:30 a 16:00 New York v minutách

# NYSE: zavřeno / zkráceno. Po roce 2027 doplnit, agent na to upozorní.
SVATKY = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18",
          "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24"}
ZKRACENE = {"2026-11-27", "2026-12-24", "2027-11-26"}
# Zasedání Fedu, oznámení 14:00 NY (config/kalendar_historie.csv a scripts/ftmo_soulad_s14f.py)
FOMC = {"2026-12-09", "2027-01-27", "2027-03-17", "2027-04-28", "2027-06-09", "2027-07-28", "2027-09-15",
        "2027-10-27", "2027-11-17"}
KALENDAR_DO = "2027-12-31"


class ChybaZadani(Exception):
    pass


def ny(t: datetime) -> datetime:
    """UTC -> New York bez databáze pásem (ve Windows v Pythonu chybí). Letní čas: 2. neděle v březnu až 1. v listopadu."""
    def nedele(mesic, kolikata):
        d = date(t.year, mesic, 1)
        return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (kolikata - 1))
    od = datetime.combine(nedele(3, 2), datetime.min.time(), timezone.utc) + timedelta(hours=7)
    do = datetime.combine(nedele(11, 1), datetime.min.time(), timezone.utc) + timedelta(hours=6)
    return (t + timedelta(hours=-4 if od <= t < do else -5)).replace(tzinfo=None)


def ted() -> datetime:
    return datetime.now(timezone.utc)


def minuty(hhmm: str) -> int:
    if not isinstance(hhmm, str) or not re.fullmatch(r"\d{1,2}:\d\d", hhmm):
        raise ChybaZadani(f"čas „{hhmm}“ nemá tvar HH:MM")
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def hhmm(m: int) -> str:
    return f"{m // 60:02d}:{m % 60:02d}"


def zapis_text(cesta: Path, text: str) -> None:
    """Nejdřív vedlejší soubor, pak výměna: druhý agent nikdy neuvidí půlku souboru."""
    cesta.parent.mkdir(parents=True, exist_ok=True)
    if cesta.exists() and cesta.read_text(encoding="utf-8") == text:
        return
    tmp = cesta.with_name(cesta.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, cesta)


def zapis_csv(cesta: Path, sloupce: list, radky: list) -> None:
    import io
    b = io.StringIO()
    w = csv.DictWriter(b, sloupce, lineterminator="\n")
    w.writeheader()
    w.writerows(radky)
    zapis_text(cesta, b.getvalue())


def cti_csv(cesta: Path) -> list:
    if not cesta.exists():
        return []
    with cesta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cti_json(cesta: Path, jinak):
    return json.loads(cesta.read_text(encoding="utf-8")) if cesta.exists() else jinak


# ---------- zadání strategie ----------
JMENA = {"cena", "otevreni", "vcera_zavreni", "vwap", "pasmo_horni", "pasmo_dolni"}
JMENA_N = {"prumer": 50, "max": 50, "min": 50, "max_prvnich": 385, "min_prvnich": 385}  # jméno_N a největší N
KLICE = {"trh", "casy", "nakup", "prodej", "jinak", "konec", "stop_pct", "cil_pct", "pasmo_dni", "velikost",
         "zavrit", "max_skok_pct", "naklad_bodu", "bez_vstupu_pred_volnem", "fomc_zavri"}


def rozloz(jmeno: str):
    m = re.fullmatch(r"(max_prvnich|min_prvnich|prumer|max|min)_(\d+)", jmeno)
    return (m[1], int(m[2])) if m else (jmeno, None)


def over_podminku(text: str):
    """Podmínka = porovnání dvou výrazů z povolených jmen a čísel. Cizí kód se spustit nedá. Vrací (strom, jména)."""
    try:
        s = ast.parse(text, mode="eval").body
    except (SyntaxError, TypeError, ValueError):
        raise ChybaZadani(f"podmínce „{text}“ nerozumím")
    if not (isinstance(s, ast.Compare) and len(s.ops) == 1 and isinstance(s.ops[0], (ast.Gt, ast.Lt, ast.GtE, ast.LtE, ast.Eq, ast.NotEq))):
        raise ChybaZadani(f"podmínka „{text}“ musí být jedno porovnání, např. cena > vwap")
    jmena = set()

    def projdi(u):
        if isinstance(u, ast.BinOp) and isinstance(u.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            projdi(u.left); projdi(u.right)
        elif isinstance(u, ast.UnaryOp) and isinstance(u.op, ast.USub):
            projdi(u.operand)
        elif isinstance(u, ast.Constant) and type(u.value) in (int, float):
            pass
        elif isinstance(u, ast.Name):
            zaklad, n = rozloz(u.id)
            if not (re.fullmatch(r"zdroj_[A-Za-z0-9_]+", u.id) or u.id in JMENA or (n and n <= JMENA_N[zaklad])):
                raise ChybaZadani(f"„{u.id}“ v podmínce „{text}“ neznám (seznam je v README)")
            jmena.add(u.id)
        else:
            raise ChybaZadani(f"podmínce „{text}“ nerozumím")
    projdi(s.left); projdi(s.comparators[0])
    return s, jmena


def vyhodnot(s, h: dict) -> bool:
    """Hodnota, která teď není k dispozici (zdroj mlčí), znamená nesplněnou podmínku."""
    if any(isinstance(u, ast.Name) and h[u.id] is None for u in ast.walk(s)):
        return False

    def v(u):
        if isinstance(u, ast.Constant):
            return u.value
        if isinstance(u, ast.Name):
            return h[u.id]
        if isinstance(u, ast.UnaryOp):
            return -v(u.operand)
        a, b = v(u.left), v(u.right)
        return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b, ast.Div: lambda: a / b}[type(u.op)]()
    a, b = v(s.left), v(s.comparators[0])
    return {ast.Gt: a > b, ast.Lt: a < b, ast.GtE: a >= b, ast.LtE: a <= b, ast.Eq: a == b, ast.NotEq: a != b}[type(s.ops[0])]


def _cislo(z, klic, od, do, povinne=False):
    x = z.get(klic)
    if x is None and not povinne:
        return None
    if type(x) not in (int, float) or not od <= x <= do:
        raise ChybaZadani(f"„{klic}“ musí být číslo od {od} do {do}")
    return x


def nacti_zadani(cesta: Path, pole="zapnuto"):
    """Poznámka -> (zapnuto, pravidla z bloku json). Vypnutou poznámku nekontroluje."""
    text = cesta.read_text(encoding="utf-8")
    hlava = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    zapnuto = pole is None or bool(hlava and re.search(rf"^{pole}:\s*(true|ano)\s*$", hlava[1], re.M | re.I))
    blok = re.search(r"```json\s*\n(.*?)```", text, re.S)
    if not zapnuto:
        return False, {}
    if not blok:
        raise ChybaZadani("v poznámce chybí blok json s pravidly")
    try:
        z = json.loads(blok[1])
    except json.JSONDecodeError as e:
        raise ChybaZadani(f"blok json má chybu na řádku {e.lineno} (často chybí čárka nebo uvozovka)")
    if not isinstance(z, dict):
        raise ChybaZadani("blok json musí být ve složených závorkách")
    return True, z


def nacti_strategii(cesta: Path) -> dict:
    zapnuto, z = nacti_zadani(cesta)
    s = {"jmeno": cesta.stem, "zapnuto": zapnuto}
    if not zapnuto:
        return s
    if set(z) - KLICE:
        raise ChybaZadani("neznámá položka: " + ", ".join(sorted(set(z) - KLICE)))
    trh = z.get("trh")
    if not isinstance(trh, str) or not re.fullmatch(r"[A-Z][A-Z0-9.\-]{0,9}", trh):
        raise ChybaZadani("„trh“ musí být zkratka velkými písmeny, stejná jako u zdroje cen, např. NQ")
    for k in ("casy", "nakup", "prodej", "zavrit", "bez_vstupu_pred_volnem", "fomc_zavri"):
        if not isinstance(z.get(k, []), list):
            raise ChybaZadani(f"„{k}“ musí být seznam v hranatých závorkách")
    casy = [minuty(c) for c in z.get("casy", [])]
    if not casy or casy != sorted(set(casy)) or casy[0] <= OTEVRENI or casy[-1] >= ZAVRENI - 1:
        raise ChybaZadani("„casy“ musí být seznam časů New York mezi 09:31 a 15:58, seřazený")
    nakup, prodej, zavrit = ([over_podminku(p) for p in z.get(k, [])] for k in ("nakup", "prodej", "zavrit"))
    if not nakup and not prodej:
        raise ChybaZadani("chybí podmínky „nakup“ nebo „prodej“")
    jmena = set().union(*(j for _, j in nakup + prodej + zavrit))
    for j in jmena:
        zaklad, n = rozloz(j)
        if "prvnich" in zaklad and casy[0] - OTEVRENI < n:
            raise ChybaZadani(f"„{j}“ v {hhmm(casy[0])} ještě není známé, první čas musí být nejdřív {hhmm(OTEVRENI + n)}")
    if z.get("jinak", "zavri") not in ("zavri", "drz"):
        raise ChybaZadani("„jinak“ může být jen zavri nebo drz")
    konec = minuty(z.get("konec", "16:00"))
    if not casy[-1] < konec <= ZAVRENI:
        raise ChybaZadani("„konec“ musí být po posledním rozhodnutí a nejpozději 16:00 New York")
    v = z.get("velikost", {})
    if not isinstance(v, dict):
        raise ChybaZadani("„velikost“ musí být ve složených závorkách")
    if v.get("typ") == "pevna":
        _cislo(v, "paka", 0.01, 15, True)
    elif v.get("typ") == "volatilita":
        for k, od, do in (("cil_denni", 0.0001, 0.1), ("max_paka", 0.1, 15), ("nasobek", 0.01, 15), ("dni", 5, 50)):
            _cislo(v, k, od, do, True)
        if type(v["dni"]) is not int:
            raise ChybaZadani("„dni“ musí být celé číslo")
    else:
        raise ChybaZadani("„velikost“ musí mít typ „pevna“ nebo „volatilita“")
    pasmo = _cislo(z, "pasmo_dni", 2, 50) or 14
    if type(pasmo) is not int:
        raise ChybaZadani("„pasmo_dni“ musí být celé číslo")
    naklad = _cislo(z, "naklad_bodu", 0, 1000, True)
    return s | dict(trh=trh, casy=casy, nakup=nakup, prodej=prodej, zavrit=zavrit, max_skok=_cislo(z, "max_skok_pct", 0.1, 50), jmena=jmena, drz=z.get("jinak") == "drz", konec=konec,
                    stop=_cislo(z, "stop_pct", 0.01, 20), cil=_cislo(z, "cil_pct", 0.01, 50), pasmo=pasmo, velikost=v,
                    naklad=naklad, pred_volnem={minuty(c) for c in z.get("bez_vstupu_pred_volnem", [])},
                    fomc={minuty(c) for c in z.get("fomc_zavri", [])},
                    verze=hashlib.sha256(json.dumps(z, sort_keys=True).encode()).hexdigest()[:8])


def _vsechny(slozka: Path, nacti):
    """Vrací (zapnuté a platné, {jméno: chyba})."""
    ok, chyby = [], {}
    for c in sorted(slozka.glob("*.md")):
        try:
            s = nacti(c)
            if s["zapnuto"]:
                ok.append(s)
        except ChybaZadani as e:
            chyby[c.stem] = str(e)
    return ok, chyby


def vsechny_strategie():
    return _vsechny(STRATEGIE, nacti_strategii)


# ---------- zadání zdroje ----------
KLICE_ZDROJE = {"druh", "odkud", "cesta", "symbol", "terminal", "url", "format", "klic", "polozky", "sloupce", "pasmo", "trh", "slova", "musi_obsahovat", "platnost_min"}


def _nedele(rok, mesic, posledni_den):
    d = date(rok, mesic, posledni_den)
    return datetime.combine(d - timedelta(days=(d.weekday() + 1) % 7), datetime.min.time()) + timedelta(hours=1)


def na_utc(t: datetime, pasmo: str) -> datetime:
    """Místní čas bez pásma -> UTC. Pásma: UTC, NY, Praha, případně s posunem v hodinách, např. NY+7 nebo UTC-3."""
    m = re.fullmatch(r"(UTC|NY|Praha)([+-]\d{1,2})?", pasmo)
    if not m:
        raise ChybaZadani(f"pásmo „{pasmo}“ neznám, použij UTC, NY, Praha nebo třeba NY+7")
    t = t - timedelta(hours=int(m[2] or 0))
    if m[1] == "NY":
        for h in (4, 5):
            u = (t + timedelta(hours=h)).replace(tzinfo=timezone.utc)
            if ny(u) == t:
                return u
        return u
    if m[1] == "Praha":
        u = t - timedelta(hours=1)
        if _nedele(t.year, 3, 31) <= t - timedelta(hours=2) < _nedele(t.year, 10, 31):
            u -= timedelta(hours=1)
        t = u
    return t.replace(tzinfo=timezone.utc)


def nacti_zdroj(cesta: Path) -> dict:
    zapnuto, z = nacti_zadani(cesta)
    s = {"jmeno": cesta.stem, "zapnuto": zapnuto}
    if not zapnuto:
        return s
    if not re.fullmatch(r"[A-Za-z0-9_]+", cesta.stem):
        raise ChybaZadani("název poznámky smí mít jen písmena bez háčků, číslice a podtržítko, např. x_signaly")
    if set(z) - KLICE_ZDROJE:
        raise ChybaZadani("neznámá položka: " + ", ".join(sorted(set(z) - KLICE_ZDROJE)))
    druh, odkud = z.get("druh"), z.get("odkud")
    if druh not in ("ceny", "signaly", "cisla"):
        raise ChybaZadani("„druh“ musí být ceny, signaly nebo cisla")
    if odkud not in ("slozka", "web", "mt5"):
        raise ChybaZadani("„odkud“ musí být slozka, web nebo mt5")
    if odkud == "mt5" and (druh != "ceny" or not z.get("symbol")):
        raise ChybaZadani("z MT5 jdou číst jen ceny a je potřeba „symbol“, např. US100.cash")
    for k in ("cesta", "symbol", "terminal", "url", "klic", "polozky", "trh"):
        if not isinstance(z.get(k, ""), str):
            raise ChybaZadani(f"„{k}“ musí být text v uvozovkách")
    if druh == "ceny" and not re.fullmatch(r"[A-Z][A-Z0-9.\-]{0,9}", z.get("trh", "")):
        raise ChybaZadani("u cen chybí „trh“, zkratka velkými písmeny, např. NQ")
    if odkud == "web":
        if not z.get("url", "").startswith("https://"):
            raise ChybaZadani("„url“ musí začínat https://")
        if z.get("format") not in ("csv", "json", "rss", "text"):
            raise ChybaZadani("„format“ u webu musí být csv, json, rss nebo text")
        if z.get("klic") and not re.fullmatch(r"AGENT_[A-Z0-9_]+", z["klic"]):
            raise ChybaZadani("„klic“ je jen název proměnné ve Windows a začíná AGENT_, samotný klíč do vaultu nepatří")
    sl = z.get("sloupce", {})
    if not isinstance(sl, dict) or not all(isinstance(x, str) for x in sl.values()):
        raise ChybaZadani("„sloupce“ musí být dvojice název: sloupec ve složených závorkách")
    slova = z.get("slova", {})
    if druh == "signaly":
        if not isinstance(slova, dict) or not slova or set(slova) - {"nakup", "prodej", "zavrit"}:
            raise ChybaZadani("u signálů chybí „slova“ se seznamy nakup, prodej nebo zavrit")
    for seznam in [*(slova.values() if isinstance(slova, dict) else []), z.get("musi_obsahovat", [])]:
        if not isinstance(seznam, list) or not all(isinstance(x, str) and x.strip() for x in seznam):
            raise ChybaZadani("„slova“ a „musi_obsahovat“ musí být seznamy slov v hranatých závorkách")
    pasmo = z.get("pasmo", "Praha")
    if not isinstance(pasmo, str):
        raise ChybaZadani("„pasmo“ musí být text")
    na_utc(datetime(2027, 1, 4), pasmo)
    return s | dict(druh=druh, odkud=odkud, cesta=z.get("cesta", ""), symbol=z.get("symbol", ""), terminal=z.get("terminal", ""), url=z.get("url", ""), format=z.get("format", ""), klic=z.get("klic", ""),
                    polozky=z.get("polozky", ""), sloupce=sl, pasmo=pasmo, trh=z.get("trh", ""), slova=slova, musi=z.get("musi_obsahovat", []),
                    platnost=_cislo(z, "platnost_min", 1, 100000), verze=hashlib.sha256(json.dumps(z, sort_keys=True).encode()).hexdigest()[:8])


def vsechny_zdroje():
    ok, chyby = _vsechny(ZDROJE, nacti_zdroj)
    trhy = {}
    for z in list(ok):
        if z["druh"] == "ceny" and trhy.setdefault(z["trh"], z["jmeno"]) != z["jmeno"]:
            chyby[z["jmeno"]] = f"ceny pro {z['trh']} už dává zdroj {trhy[z['trh']]}, nech zapnutý jen jeden"
            ok.remove(z)
    return ok, chyby


# ---------- nastavení rizika a exekuce ----------
def nacti_riziko() -> dict:
    """Limity pro účet nanečisto i MT5. „stop“ v hlavičce je nouzové vypnutí. Chyba v zápisu = nesmí se obchodovat."""
    c = NASTAVENI / "Riziko.md"
    if not c.exists():
        raise ChybaZadani("chybí poznámka nastaveni/Riziko")
    _, z = nacti_zadani(c, None)
    zna = {"denni_stop_pct": 5, "tydenni_stop_pct": 10, "celkovy_stop_pct": 10, "max_paka": 15, "vypadek_min": 60, "vypadek_zavri_min": 120}
    if set(z) != set(zna):
        raise ChybaZadani("Riziko musí mít právě položky " + ", ".join(zna))
    for k, do in zna.items():
        _cislo(z, k, 0.1, do, True)
    return z | {"stop": bool(re.search(r"^stop:\s*(true|ano)\s*$", c.read_text(encoding="utf-8").split("```")[0], re.M | re.I))}


def nacti_exekuci() -> dict:
    c = NASTAVENI / "Exekuce.md"
    if not c.exists():
        return {"kam": "nanecisto"}
    _, z = nacti_zadani(c, None)
    if set(z) - {"kam", "ucet", "strategie", "symbol", "max_zpozdeni_min", "terminal", "vedle_robota"}:
        raise ChybaZadani("Exekuce má neznámou položku")
    if z.get("kam") not in ("nanecisto", "mt5_demo"):
        raise ChybaZadani("„kam“ může být jen nanecisto nebo mt5_demo")
    if z["kam"] == "mt5_demo":
        if type(z.get("ucet")) is not int or z["ucet"] <= 0:
            raise ChybaZadani("„ucet“ musí být číslo demo účtu v MT5")
        for k in ("strategie", "symbol"):
            if not isinstance(z.get(k), str) or not z[k]:
                raise ChybaZadani(f"chybí „{k}“")
        _cislo(z, "max_zpozdeni_min", 1, 30, True)
        if type(z.get("vedle_robota", False)) is not bool:
            raise ChybaZadani("„vedle_robota“ může být jen true nebo false")
        if not isinstance(z.get("terminal", ""), str):
            raise ChybaZadani("„terminal“ musí být text")
    return z


def seance(ted: datetime):
    """(den, minuta) v New Yorku, když je obchodní den, jinak (den, None)."""
    n = ny(ted); d = n.date().isoformat()
    return d, None if n.weekday() > 4 or d in SVATKY else n.hour * 60 + n.minute


def bunka(x) -> str:
    return str(x).replace("|", "/").replace("\n", " ").replace("[[", "[ [")


def cz(x, mist=2, jednotka=" %") -> str:
    return f"{x:+.{mist}f}{jednotka}".replace(".", ",")
