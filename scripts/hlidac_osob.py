"""Hlídač lidí, kteří hýbou trhem: Trump, Bílý dům, Fed, Musk, Huang, Bessent. Jen upozorní, není to signál. Bez klíče.
Použití: python3 scripts/hlidac_osob.py [hodin]   vypíše důležité zprávy za posledních N hodin (výchozí 24)
         python3 scripts/hlidac_osob.py --github  pošle nové zprávy jako komentář na GitHub (jen v .github/workflows/hlidac.yml)
Popis, zdroje a měření: docs/hlidac-osob.md"""
import datetime as dt, email.utils, hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

TED = lambda: dt.datetime.now(dt.timezone.utc)
PRAHA = ZoneInfo("Europe/Prague")
# Slova zvolená předem podle toho, co trhem hýbalo (cla, Fed, válka, čipy, jednotlivé firmy). Neladila se na pohybech Nasdaqu.
TEMATA = {
    "cla a obchod": r"tariffs?\b|\btrade (?:deal|war|agreement|talks)|\bliberation day|export controls?|\bsection (?:122|232|301)\b|adjusting imports",
    "Fed a sazby": r"\bfed\b(?! up)|federal reserve|interest rates?|rate (?:cut|hike)s?|\bpowell\b|\bwarsh\b|\bfomc\b",
    "válka a ropa": r"cease ?fire|air ?strikes?|\bmissiles?\b|declar\w+ war|strait of hormuz|\boil price|\bopec\b|strategic petroleum",
    "burza": r"stock market|great time to buy|\bnasdaq\b|\bdow\b|\bs&p\b|wall street",
    "technologie": r"semiconductors?|\bchips?\b|\bnvidia\b|\btsmc?\b|\b(?-i:Intel)\b|\btim cook\b",
    "rozpočet a daně": r"government shutdown|debt ceiling|corporate tax|tax cuts? bill",
}
G = "https://news.google.com/rss/search?hl=en-US&gl=US&ceid=US:en&q="
AGENTURY = r" - (?:Reuters|Bloomberg(?:\.com)?|CNBC|The Wall Street Journal|WSJ|AP News|Financial Times|Associated Press)$"
# (kdo, adresa, filtr): "tema" = jen zprávy s tématem výše, "vse" = všechno, "agentura" = titulek velké agentury se jménem osoby a tématem
ZDROJE = [
    ("Trump", "https://www.trumpstruth.org/feed", "tema"),
    ("Bílý dům", "https://www.whitehouse.gov/presidential-actions/feed/", "tema"),
    ("Fed: rozhodnutí", "https://www.federalreserve.gov/feeds/press_monetary.xml", "vse"),
    ("Fed: projev", "https://www.federalreserve.gov/feeds/speeches_and_testimony.xml", "vse"),
    ("Musk", G + urllib.parse.quote('"Musk" when:1d'), r"\bmusk\b"),
    ("Jensen Huang", G + urllib.parse.quote('"Jensen Huang" when:1d'), r"\bhuang\b"),
    ("Bessent", G + urllib.parse.quote('"Bessent" when:1d'), r"\bbessent\b"),
]


def tema(text):
    text = re.sub(r"https?://\s*\S+(?: *[\w-]*[/-]\S+)*", " ", text)  # slova v adresách odkazů se nepočítají
    return [k for k, v in TEMATA.items() if re.search(v, text, re.I)]


def cti(kdo, xml, filtr):
    """Z RSS vrátí důležité zprávy jako seznam slovníků."""
    ven = []
    for i in ET.fromstring(xml.strip()).iter("item"):
        g = lambda t: (i.findtext(t) or "").strip()
        titulek, popis = g("title"), html.unescape(re.sub(r"<[^>]+>", " ", g("description")))
        text = re.sub(r"\s+", " ", popis if kdo == "Trump" and popis.strip() else titulek).strip()
        t = tema(text)
        if filtr == "tema" and not t: continue
        if filtr not in ("tema", "vse") and not (t and re.search(AGENTURY, titulek) and re.search(filtr, titulek, re.I)): continue
        cas = email.utils.parsedate_to_datetime(g("pubDate"))
        if cas.tzinfo is None: cas = cas.replace(tzinfo=dt.timezone.utc)
        ven.append({"kdo": kdo, "cas": cas, "text": text, "tema": t or ["Fed a sazby"], "odkaz": g("link"),
                    "id": hashlib.sha1((g("guid") or g("link")).encode()).hexdigest()[:12]})
    return ven


def stahni(hodin):
    vse, chyby = [], []
    for kdo, url, filtr in ZDROJE:
        try:
            q = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; feed-reader)"})
            vse += cti(kdo, urllib.request.urlopen(q, timeout=30).read(), filtr)
        except Exception as e: chyby.append(f"{kdo}: {type(e).__name__} {e}")
    od = TED() - dt.timedelta(hours=hodin)
    return sorted((z for z in vse if z["cas"] >= od), key=lambda z: z["cas"]), chyby


def radek(z):
    text = re.sub(r"[@#<>\[\]`]", "", z["text"]); text = text[:277] + "…" if len(text) > 280 else text
    return f"**{z['kdo']}** ({', '.join(z['tema'])}), {z['cas'].astimezone(PRAHA):%d. %m. %H:%M}: {text} [odkaz]({z['odkaz']})"


def github(cesta, data=None, metoda=None):
    q = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/{cesta}", json.dumps(data).encode() if data else None,
                               {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}, method=metoda)
    return json.loads(urllib.request.urlopen(q, timeout=30).read() or "null")


def hlidej(do, pauza=120):
    """Každé 2 minuty zkontroluje zdroje. Co už poslal, pozná podle značek v komentářích, takže nic nepošle dvakrát."""
    komu = os.environ["GITHUB_REPOSITORY_OWNER"]; NAZEV = "Hlídač důležitých osob"
    vlakno = next((i for i in github("issues?state=open&creator=github-actions%5Bbot%5D&per_page=100") if i["title"] == NAZEV), None) \
        or github("issues", {"title": NAZEV, "body": "Sem chodí upozornění na Trumpa, Fed a další. Není to pokyn k obchodu.", "assignees": [komu]})
    n = vlakno["number"]; od = (TED() - dt.timedelta(hours=75)).strftime("%Y-%m-%dT%H:%M:%SZ"); videno = set(); s = 1
    while (k := github(f"issues/{n}/comments?since={od}&per_page=100&page={s}")):
        for c in k: videno |= set(re.findall(r"<!--id:(\w+)-->", c["body"] or ""))
        s += 1
    selhalo = {}; okno = 66 if TED().weekday() == 0 else 18  # první kontrola dne dožene noc, v pondělí i víkend
    while True:
        zpravy, chyby = stahni(okno); okno = 3
        nove = [z for z in zpravy if z["id"] not in videno]
        if nove:
            github(f"issues/{n}/comments", {"body": f"@{komu}\n\n" + "\n\n".join(radek(z) + f"<!--id:{z['id']}-->" for z in nove)})
            videno |= {z["id"] for z in nove}
        for c in chyby: print(c, flush=True)
        kdo_ne = {c.split(": ")[0] if not c.startswith("Fed") else ":".join(c.split(":")[:2]) for c in chyby}
        selhalo = {k: selhalo.get(k, 0) + 1 for k in kdo_ne}
        mrtve = [k for k, v in selhalo.items() if v == 15]  # půl hodiny v kuse nejde číst: ticho by vypadalo jako klid
        if mrtve: github(f"issues/{n}/comments", {"body": f"@{komu}\n\nPozor, půl hodiny nejde číst: {', '.join(mrtve)}. O zprávách odtud teď nevím."})
        if TED() >= do: return
        time.sleep(pauza)


if __name__ == "__main__":
    if "--github" in sys.argv:
        konec = dt.datetime.now(PRAHA).replace(hour=22, minute=5, second=0)
        hlidej(min(konec.astimezone(dt.timezone.utc), TED() + dt.timedelta(hours=5, minutes=40)))
    else:
        z, ch = stahni(float(sys.argv[1]) if len(sys.argv) > 1 else 24)
        print("\n\n".join(map(radek, z)) or "Nic důležitého.")
        for c in ch: print("NEJDE ČÍST", c)
