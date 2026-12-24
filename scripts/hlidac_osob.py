"""Hlídač lidí, kteří hýbou trhem: Trump, Bílý dům, Fed, Musk, Huang, Bessent. Jen upozorní, není to signál. Bez klíče.
Použití: python3 scripts/hlidac_osob.py [hodin]   vypíše důležité zprávy za posledních N hodin (výchozí 24)
Spouští ho Claude naplánovanou úlohou ve všední dny a Duyovi napíše jen to důležité.
Popis, zdroje a měření: docs/hlidac-osob.md"""
import datetime as dt, email.utils, html, re, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

TED = lambda: dt.datetime.now(dt.timezone.utc)
PRAHA = ZoneInfo("Europe/Prague")
# Slova zvolená předem podle toho, co trhem hýbalo (cla, Fed, válka, čipy, jednotlivé firmy). Neladila se na pohybech Nasdaqu.
TEMATA = {
    "cla a obchod": r"tariffs?\b|\btrade (?:deal|war|agreement|talks|truce)|\btruce\b|export (?:curbs|restrictions)|rare earths?|\bliberation day|export controls?|\bsection (?:122|232|301)\b|adjusting imports",
    "Fed a sazby": r"\bfed\b(?! up)|federal reserve|interest rates?|rate (?:cut|hike)s?|\bpowell\b|\bwarsh\b|\bfomc\b",
    "válka a ropa": r"cease ?fire|air ?strikes?|\bmissiles?\b|declar\w+ war|strait of hormuz|\boil price|\bopec\b|strategic petroleum",
    "burza": r"stock market|great time to buy|\bnasdaq\b|\bdow\b|\bs&p\b|wall street",
    "technologie": r"semiconductors?|\bchips?\b|\bnvidia\b|\btsmc?\b|\b(?-i:Intel)\b|\btim cook\b",
    "rozpočet a daně": r"government shutdown|debt ceiling|corporate tax|tax cuts? bill",
}
G = "https://news.google.com/rss/search?hl=en-US&gl=US&ceid=US:en&q="
AGENTURY = r" - (?:Reuters|Bloomberg(?:\.com)?|CNBC|The Wall Street Journal|WSJ|AP News|Financial Times|Associated Press|NBC News|BBC)$"
# (kdo, adresa, filtr): "tema" = jen zprávy s tématem výše, "vse" = všechno, "agentura" = titulek velké agentury se jménem osoby a tématem
ZDROJE = [
    ("Trump", "https://www.trumpstruth.org/feed", "tema"),
    ("Bílý dům", "https://www.whitehouse.gov/presidential-actions/feed/", "tema"),
    ("Fed: rozhodnutí", "https://www.federalreserve.gov/feeds/press_monetary.xml", "vse"),
    ("Fed: projev", "https://www.federalreserve.gov/feeds/speeches_and_testimony.xml", "vse"),
    ("Trump v médiích", G + urllib.parse.quote('Trump (tariffs OR truce OR chips OR "export controls" OR Fed OR "rare earth") when:1d'), r"\btrump\b"),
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
        ven.append({"kdo": kdo, "cas": cas, "text": text, "tema": t or ["Fed a sazby"], "odkaz": g("link")})
    return ven


def stahni(hodin):
    vse, chyby = [], []
    for kdo, url, filtr in ZDROJE:
        try:
            q = urllib.request.Request(url.replace("when%3A1d", f"when%3A{max(24, int(hodin) + 1)}h"), headers={"User-Agent": "Mozilla/5.0 (compatible; feed-reader)"})
            vse += cti(kdo, urllib.request.urlopen(q, timeout=30).read(), filtr)
        except Exception as e: chyby.append(f"{kdo}: {type(e).__name__} {e}")
    od = TED() - dt.timedelta(hours=hodin)
    return sorted((z for z in vse if z["cas"] >= od), key=lambda z: z["cas"]), chyby


def radek(z):
    text = re.sub(r"[@#<>\[\]`]", "", z["text"]); text = text[:277] + "…" if len(text) > 280 else text
    return f"**{z['kdo']}** ({', '.join(z['tema'])}), {z['cas'].astimezone(PRAHA):%d. %m. %H:%M}: {text} [odkaz]({z['odkaz']})"


if __name__ == "__main__":
    z, ch = stahni(float(sys.argv[1]) if len(sys.argv) > 1 else 24)
    print("\n\n".join(map(radek, z)) or "Nic důležitého.")
    for c in ch: print("NEJDE ČÍST", c)
