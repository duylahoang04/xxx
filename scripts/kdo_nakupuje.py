"""Kdo hlásí nákupy a prodeje akcií: politici (Kongres) a vedení firem. Jen přehled, ne signál. Bez klíče, zdroj AlphaYou (veřejná hlášení).
Použití: python3 scripts/kdo_nakupuje.py            (7 největších firem Nasdaqu)
         python3 scripts/kdo_nakupuje.py NVDA TSLA"""
import json, re, sys, urllib.request


def dotaz(ticker, kdo):
    d = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "get_smart_money", "arguments": {"ticker": ticker, "category": kdo}}}
    q = urllib.request.Request("https://alphayou.net/api/mcp/market", json.dumps(d).encode(),
                               {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "research-script"})
    t = urllib.request.urlopen(q, timeout=60).read().decode(); r = json.loads(t[t.index("{"):])
    if "error" in r or r["result"].get("isError"): raise RuntimeError(str(r)[:300])
    return r["result"]["content"][0]["text"]


for t in sys.argv[1:] or ["NVDA", "AAPL", "MSFT", "AMZN", "GOOGL", "META", "TSLA"]:
    for kdo, nazev in (("congress", "politici"), ("insiders", "vedení firmy")):
        s = dotaz(t, kdo); r = re.findall(r"source\]\(\S+?\): (.+?); (purchase|sale)\b.*?disclosed (\S+?); reported activity (\S+?); amount (.+?); intent", s)
        print(f"\n{t} – {nazev}" + ("" if r else f": nic ({s[:90].strip()!r})"))
        for a, co, hl, ob, kolik in r[:5]: print(f"  {'KOUPIL' if co == 'purchase' else 'PRODAL'} {a}: obchod {ob}, zveřejněno {hl}, {kolik}")
