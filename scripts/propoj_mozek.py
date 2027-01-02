"""Propojí poznámky projektu, aby v Obsidianu nic neplavalo. Spusť po každé nové poznámce, výsledku nebo skriptu.

python3 scripts/propoj_mozek.py            doplní seznamy složek v Mapa/, rejstřík a na konec každé poznámky „Souvisí“
python3 scripts/propoj_mozek.py --kontrola  nic nemění, vypíše, co plave (kód 1, když něco)

Odkazy se nevymýšlejí: berou se z toho, co poznámka sama zmiňuje, kdo zmiňuje ji a na kterou strategii a pojem ji řadí Mapa.
Mění se jen blok mezi značkami <!-- souvisi --> a <!-- /souvisi -->. Zamčené předregistrace, poznámky agentů (čte je program) a CLAUDE.md se nemění."""
import json, posixpath, re, subprocess, sys, unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

K = Path(__file__).resolve().parent.parent
Z, KZ = "<!-- souvisi -->", "<!-- /souvisi -->"; BLOK = re.compile(r"\n*" + Z + r".*?" + KZ + r"\n*", re.S)
START = "MF-Millionaire - rozcestnik.md"; SKRYTE = (".", "sklad/", "vendor/", "tests/", "mt5/test/")
BEZ_PATY = ("Mapa/", "Návody/", "agenti/", "CLAUDE.md", "README.md", START)
SEZNAMY = {"docs/": "Dokumenty", "scripts/": "Skripty", "vysledky/": "Výsledky", "reporty/": "Reporty", "mt5/": "MetaTrader", "paper/": "Obchodování nanečisto",
           "runs/": "Soudy", "knihovna/": "Knihovna", "prognozy/": "Prognózy", "config/": "Nastavení", "journal/": "Deník chyb", "agenti/": "Agenti"}
# kde text sám souvislost neprozradí, určeno ručně po přečtení
RUCNE = {"knihovna/karticky/fieberg-2025.md": ["Mapa/Pojmy/Bitcoin.md", "Mapa/Pojmy/Momentum.md"], "knihovna/karticky/wang-2025.md": ["Mapa/Pojmy/Kniha příkazů.md", "Mapa/Pojmy/Bitcoin.md"],
         "knihovna/videa/sest-kanalu/vytahy-bmg.md": ["docs/videa-6-kanalu.md"], "knihovna/videa/sest-kanalu/vytahy-pl.md": ["docs/videa-6-kanalu.md"],
         "knihovna/kvant/ZADANI-AGENT.md": ["knihovna/kvant/README.md"], "knihovna/README.md": ["knihovna/SEZNAM.md", "knihovna/kvant/README.md", "Mapa/Studie.md"],
         "docs/latka-a-konec.md": ["Mapa/Strategie.md", "Mapa/Strategie/S14f.md", "docs/strazce-dat.md"], "docs/mapa-casu-s14f.md": ["Mapa/Strategie/S14f.md", "docs/zabij-s14f.md"],
         "docs/mt5-robot-navod.md": ["Mapa/Strategie/S14f.md", "docs/mt5-signaly-navod.md", "Mapa/Agenti.md"], "docs/test-s14x.md": ["Mapa/Strategie/S14f.md"],
         "MOZEK.md": ["Mapa/Strategie/S14f.md", "Mapa/Strategie.md", "docs/latka-a-konec.md", "docs/plan-challenge.md", "docs/risk-plan-challenge.md", "docs/mt5-robot-navod.md", "Mapa/Agenti.md", "docs/POSTUP.md", "journal/chyby.md"]}
nfc = lambda s: unicodedata.normalize("NFC", s)


def soubory():
    o = subprocess.run(["git", "ls-files", "-z", "-co", "--exclude-standard"], cwd=K, capture_output=True, text=True, check=True).stdout
    return sorted({nfc(f) for f in o.split("\0") if f and (K / f).exists()})


class Graf:
    def __init__(s):
        s.vse = soubory(); s.mn = set(s.vse); s.md = [f for f in s.vse if f.endswith(".md") and not f.startswith(SKRYTE)]
        s.jmena = defaultdict(list)
        for f in s.vse:
            if not f.startswith(SKRYTE): s.jmena[posixpath.basename(f).lower()].append(f)
        s.text = {f: (K / f).read_text(encoding="utf8") for f in s.md}; s.ven = {}; s.mrtve = []
        for f in s.md: s.ven[f] = s.odkazy(f)
        s.dovnitr = defaultdict(set)
        for f, c in s.ven.items(): [s.dovnitr[x].add(f) for x in c]

    def cil(s, t, z):
        t = nfc(unquote(re.split(r"[#|]", t)[0].rstrip("\\"))).strip()
        for c in (t, t + ".md", posixpath.join(posixpath.dirname(z), t), posixpath.join(posixpath.dirname(z), t) + ".md"):
            if t and posixpath.normpath(c) in s.mn: return posixpath.normpath(c)
        k = s.jmena.get(t.lower()) or s.jmena.get(t.lower() + ".md") or []
        return k[0] if len(k) == 1 and "/" not in t else None

    def odkazy(s, f):
        t = re.sub(r"```.*?```|`[^`\n]*`", "", s.text[f], flags=re.S); ven = set()
        for m in re.findall(r"\[\[([^\]]+?)\]\]", t) + [m for m in re.findall(r"\]\(<?([^)>]+?)>?\)", t) if not re.match(r"[a-z]+:|#|/", m)]:
            c = s.cil(m, f)
            if c and c != f: ven.add(c)
            elif not c and nfc(m).split("\\")[0].split("|")[0] != "agenti/Přehled agentů": s.mrtve.append((f, m))  # ten vznikne až spuštěním agentů
        return ven

    def zminky(s, f):
        """Poznámky, které text jmenuje cestou nebo názvem souboru, v pořadí výskytu."""
        o = []
        for m in re.findall(r"[\w./-]+\.md\b|(?:docs|knihovna|runs|journal|paper)/[\w./-]+", BLOK.sub("\n", s.text[f])):
            c = s.cil(m.rstrip("./"), f)
            if c in s.text and c != f and c not in o and c != "CLAUDE.md": o.append(c)
        return o

    def dosah(s):
        v = {START}; q = [START]
        while q:
            for y in s.ven.get(q.pop(), ()):
                if y not in v: v.add(y); q.append(y)
        return v


def nazev(g, f):
    if f.startswith("Mapa/") or f.count("/") == 0: return posixpath.basename(f)[:-3]
    m = re.search(r"^#+ +(.+)$", g.text[f], re.M); n = re.sub(r"[\[\]|`*]", "", m[1]).strip() if m and not f.startswith("knihovna/videa/") else posixpath.basename(f)[:-3]
    if f.startswith("runs/"): n = f"{f.split('/')[1]}: {posixpath.basename(f)[:-3]}"
    return n if len(n) <= 70 else n[:68].rsplit(" ", 1)[0] + "…"


odkaz = lambda g, f: f"[[{f[:-3]}|{nazev(g, f)}]]"


def pata(g, f, zm, zpet):
    if f in RUCNE and f == "MOZEK.md": return ["**Kam dál:** " + " · ".join(odkaz(g, x) for x in RUCNE[f])]
    r = RUCNE.get(f, []); ven = []
    if r: ven.append("**Patří k:** " + " · ".join(odkaz(g, x) for x in r))
    st = [x for x in sorted(g.dovnitr[f]) if x.startswith("Mapa/Strategie/") and x not in r][:4]
    if st: ven.append("**Strategie:** " + " · ".join(odkaz(g, x) for x in st))
    pv = {}
    for p in g.dovnitr[f]:
        if p.startswith("Mapa/Pojmy/") and p not in r: m = re.search(re.escape("[[" + f[:-3]) + r"[^\n]*\((\d+)×\)", g.text[p]); pv[p] = int(m[1]) if m else 0
    if pv: ven.append("**Témata:** " + " · ".join(odkaz(g, x) for x in sorted(pv, key=lambda p: (-pv[p], p))[:3]))
    z = [x for x in zm[f] if x not in r][:8]; b = [x for x in sorted(zpet[f]) if x not in z and x not in r and x not in ("docs/POSTUP.md", "MOZEK.md", "CLAUDE.md", "README.md", START)][:5]
    d = f.split("/")[0]
    if d == "runs" or f.startswith("knihovna/kvant/"):
        sl = [x for x in g.md if posixpath.dirname(x) == posixpath.dirname(f) and x != f and x not in z]
        if d == "runs": ven.append("**Stejný soud:** " + " · ".join(odkaz(g, x) for x in sl)) if sl else None
        elif re.match(r"\d\d-", posixpath.basename(f)):
            n = int(posixpath.basename(f)[:2]); so = [x for x in g.md if re.match(rf"knihovna/kvant/({n - 1:02d}|{n + 1:02d})-", x)]; ven.append("**Vedlejší kapitoly:** " + " · ".join(odkaz(g, x) for x in so + ["knihovna/kvant/README.md"]))
    if z: ven.append("**Zmiňuje:** " + " · ".join(odkaz(g, x) for x in z))
    if b: ven.append("**Zmiňuje ji:** " + " · ".join(odkaz(g, x) for x in b))
    if not ven: ven.append("**Přehled:** " + odkaz(g, f"Mapa/{SEZNAMY.get(d + '/', 'Mapa složek')}.md"))
    return ven


def main():
    g = Graf(); zmen = 0
    for sl, s in SEZNAMY.items():  # 1. soubory, které chybí v seznamu složky
        p = f"Mapa/{s}.md"; chybi = [f for f in g.vse if f.startswith(sl) and not f.startswith(SKRYTE) and "/." not in f and not f.endswith("LICENSE") and f not in g.ven.get(p, ())]
        if p in g.text and chybi:
            (K / p).write_text(g.text[p].rstrip("\n") + "\n" + "".join(f"- [[{f[:-3]}|{nazev(g, f)}]]\n" if f.endswith(".md") else f"- [[{f}|{f[len(sl):]}]]\n" for f in chybi), encoding="utf8"); zmen += 1; print(p, "doplněno", len(chybi))
    g = Graf(); zm = {f: g.zminky(f) for f in g.md}; zpet = defaultdict(set)
    for f, c in zm.items():
        if not f.startswith("Mapa/"): [zpet[x].add(f) for x in c]
    for f in g.md:  # 2. patička Souvisí
        if f.startswith(BEZ_PATY) or "prereg" in f or f == "docs/vyvoj-s32-plan.md": continue
        t = BLOK.sub("\n\n", g.text[f]).rstrip("\n") + f"\n\n{Z}\n---\n## Souvisí\n" + "\n".join("- " + x for x in pata(g, f, zm, zpet)) + f"\n{KZ}\n"
        if t != g.text[f]: (K / f).write_text(t, encoding="utf8"); zmen += 1
    R = K / "Mapa/rejstrik.jsonl"; rj = [json.loads(x) for x in R.read_text(encoding="utf8").splitlines()]; ma = {nfc(x["cesta"]) for x in rj}  # 3. rejstřík pro hledání AI
    for f in g.vse:
        if f in ma or f.startswith((".",) + SKRYTE[1:]) or f == "Mapa/rejstrik.jsonl": continue
        kap = [f"{i}: {m[1]}" for i, l in enumerate(g.text[f].splitlines(), 1) if (m := re.match(r"##+ (.+)", l)) and m[1] != "Souvisí"] if f in g.text else []
        rj.append(dict(cesta=f, bajty=(K / f).stat().st_size, nazev=nazev(g, f) if f in g.text else posixpath.basename(f), kapitoly=kap))
    n = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rj)
    if n != R.read_text(encoding="utf8"): R.write_text(n, encoding="utf8"); zmen += 1
    print("změněných souborů:", zmen)


def plave():
    g = Graf(); d = g.dosah(); return {"nedosažitelné z rozcestníku": [f for f in g.md if f not in d], "bez odkazu dál": [f for f in g.md if not g.ven[f] and "prereg" not in f and not f.startswith("agenti/") and f not in ("CLAUDE.md", "README.md", "docs/vyvoj-s32-plan.md")],
        "soubory bez jediného odkazu": [f for f in g.vse if not f.endswith(".md") and not f.startswith(SKRYTE) and "/." not in f and not f.endswith("LICENSE") and f != "Mapa/rejstrik.jsonl" and not f.endswith("bubliny-knihovna.svg") and not g.dovnitr[f]], "mrtvé odkazy": [f"{a} -> {b}" for a, b in g.mrtve]}


if __name__ == "__main__":
    if "--kontrola" not in sys.argv: main()
    p = plave(); [print(f"{k}: {len(v)}", *v[:10], sep="\n   ") for k, v in p.items()]; sys.exit(any(p.values()))
