"""Najde studie přes OpenAlex (zdarma, indexuje i SSRN, arXiv, časopisy).
Použití: python scripts/hledej_studie.py "order flow imbalance bitcoin" [počet]
Výstup: knihovna/nalezene.jsonl (název, rok, citace, zdroj, abstrakt, odkaz na PDF)."""
import json, sys, urllib.parse, urllib.request, pathlib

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

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent.parent / "knihovna" / "nalezene.jsonl"
    vysl = list(hledej(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 25))
    with out.open("a") as f:
        for v in vysl: f.write(json.dumps(v, ensure_ascii=False) + "\n")
    for v in vysl: print(v["rok"], v["citace"], (v["nazev"] or "")[:90])
