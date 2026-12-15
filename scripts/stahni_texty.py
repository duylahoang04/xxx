"""Stáhne volně dostupná PDF z knihovna/nalezene.jsonl a převede je na celý text,
aby Claude mohl přečíst studii KOMPLETNĚ (ne jen začátek).
Použití: python scripts/stahni_texty.py [max_pocet]
Výstup: knihovna/texty/<id>.txt  (celý text studie)."""
import json, sys, pathlib, re, subprocess, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXTY = ROOT / "knihovna" / "texty"; TEXTY.mkdir(exist_ok=True)

def nazev_souboru(z):
    return re.sub(r"[^A-Za-z0-9]+", "_", z["id"].rsplit("/", 1)[-1]) + ".txt"

def stahni(url, cil):
    req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
    with urllib.request.urlopen(req, timeout=60) as r:
        cil.write_bytes(r.read())

def do_textu(pdf):
    try:
        return subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    except (FileNotFoundError, subprocess.CalledProcessError):
        from pypdf import PdfReader
        return "\n".join(p.extract_text() or "" for p in PdfReader(str(pdf)).pages)

if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    hotovo = 0
    for radek in (ROOT / "knihovna" / "nalezene.jsonl").read_text().splitlines():
        z = json.loads(radek)
        cil = TEXTY / nazev_souboru(z)
        if not z.get("pdf") or cil.exists(): continue
        pdf = cil.with_suffix(".pdf")
        try:
            stahni(z["pdf"], pdf); txt = do_textu(pdf); pdf.unlink()
            cil.write_text(f"# {z['nazev']} ({z['rok']})\n# zdroj: {z['pdf']}\n\n{txt}")
            print("OK ", len(txt), "znaků", z["nazev"][:80]); hotovo += 1
        except Exception as e:
            print("CHYBA", z["nazev"][:60], e)
        if hotovo >= limit: break
