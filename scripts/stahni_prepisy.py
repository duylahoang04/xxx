"""Stáhne anglické titulky (bez videa) videí z knihovna/prepisy/SEZNAM.md a uloží čistý text.
Spouštět na vlastním počítači (z cloudu YouTube vyžaduje přihlášení).
Instalace: pip install yt-dlp     Použití: python scripts/stahni_prepisy.py
"""
import re, subprocess, sys, tempfile
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
CIL = KOREN / "knihovna" / "prepisy"

def vtt_na_text(vtt):
    radky, posl = [], None
    for r in vtt.splitlines():
        if "-->" in r or r.startswith(("WEBVTT", "Kind:", "Language:")) or not r.strip():
            continue
        r = re.sub(r"<[^>]+>", "", r).strip()
        if r and r != posl:
            radky.append(r); posl = r
    return " ".join(radky)

ids = re.findall(r"^\| ([\w-]{11}) \|", (CIL / "SEZNAM.md").read_text(), re.M)
for i in ids:
    out = CIL / f"{i}.txt"
    if out.exists():
        continue
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--skip-download", "--write-subs", "--write-auto-subs",
                        "--sub-langs", "en.*,en", "--sub-format", "vtt", "-o", f"{d}/%(id)s.%(ext)s",
                        f"https://www.youtube.com/watch?v={i}"], check=False)
        vtts = sorted(Path(d).glob("*.vtt"))
        if not vtts:
            print("bez titulků:", i); continue
        out.write_text(vtt_na_text(vtts[0].read_text(encoding="utf-8")), encoding="utf-8")
        print("ok", i)
