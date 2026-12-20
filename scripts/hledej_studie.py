"""Najde studie přes OpenAlex (zdarma, indexuje i SSRN, arXiv, časopisy).
Použití: python scripts/hledej_studie.py "order flow imbalance bitcoin" [počet] [--arxiv]
--arxiv = hledá i v arXiv (kategorie q-fin) přes export.arxiv.org.
Výstup: knihovna/nalezene.jsonl (název, rok, citace, zdroj, abstrakt, odkaz na PDF)."""
import json, sys, urllib.parse, urllib.request, pathlib, xml.etree.ElementTree as ET

def abstrakt(inv):
    if not inv: return ""
    slova = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in slova)

def hledej(dotaz, pocet=25):
    q = urllib.parse.urlencode({"search": dotaz, "per-page": pocet, "sort": "relevance_score:desc"})
    with urllib.request.urlopen(f"https://api.openalex.org/works?{q}", timeout=30) as r:
        data = json.load(r)
    for w in data["results"]:
        loc = w.get("primary_location") or {}
        yield {"dotaz": dotaz, "id": w["id"], "nazev": w["title"], "rok": w["publication_year"],
               "citace": w["cited_by_count"], "zdroj": (loc.get("source") or {}).get("display_name"),
               "doi": w.get("doi"), "pdf": (w.get("open_access") or {}).get("oa_url"),
               "abstrakt": abstrakt(w.get("abstract_inverted_index"))}

KAT = " OR ".join(f"cat:q-fin.{k}" for k in "TR ST PM CP GN MF PR RM EC".split())

def hledej_arxiv(dotaz, pocet=25):
    slova = " AND ".join(f"all:{w}" for w in dotaz.split())
    q = urllib.parse.urlencode({"search_query": f"({slova}) AND ({KAT})", "max_results": pocet,
                                "sortBy": "relevance"})
    with urllib.request.urlopen(f"https://export.arxiv.org/api/query?{q}", timeout=30) as r:
        root = ET.fromstring(r.read())
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for e in root.findall("a:entry", ns):
        t = lambda k: " ".join((e.findtext(f"a:{k}", "", ns) or "").split())
        yield {"dotaz": dotaz, "id": t("id"), "nazev": t("title"), "rok": int(t("published")[:4] or 0),
               "citace": None, "zdroj": "arXiv", "doi": None, "pdf": t("id").replace("/abs/", "/pdf/"),
               "abstrakt": t("summary")}

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent.parent / "knihovna" / "nalezene.jsonl"
    arg = [a for a in sys.argv[1:] if a != "--arxiv"]
    pocet = int(arg[1]) if len(arg) > 1 else 25
    vysl = list(hledej(arg[0], pocet))
    if "--arxiv" in sys.argv: vysl += list(hledej_arxiv(arg[0], pocet))
    with out.open("a") as f:
        for v in vysl: f.write(json.dumps(v, ensure_ascii=False) + "\n")
    for v in vysl:
        print(v["rok"], v["citace"], v["zdroj"], (v["nazev"] or "")[:90])
        print("   ", (v["abstrakt"] or "(bez abstraktu)")[:400], "|", v["pdf"] or v["doi"] or v["id"])
