"""Hodnocení důležitosti zprávy 0–10.

1) Pravidla (zdarma, vždy): klíčová slova + váha zdroje.
2) Volitelně AI (Claude Haiku) jen u zpráv, které pravidla ohodnotí aspoň na `ai_od_skore`.
   Vypnuto, dokud Duy neschválí cenu (pravidlo 0 Kč).
Bot nikdy neříká kup/prodej. Hodnotí jen riziko pro trh.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

# (regex, body, kategorie). Body se sčítají, max 10. Zdroj pravidel: druhy událostí, které
# podle studií v knihovně hýbou BTC (makro zprávy: Takahashi 2025, Jeon 2026; krach burz,
# depeg, regulace). Konkrétní body jsou ODHAD a ladí se podle deníku journal/zpravy.jsonl.
PRAVIDLA: list[tuple[str, int, str]] = [
    # centrální banka a makro
    (r"\b(fomc|federal open market committee)\b", 4, "centralni_banka"),
    (r"\b(rate|rates) (cut|hike|decision)|federal funds rate|target range", 4, "centralni_banka"),
    (r"\b(emergency|unscheduled|intermeeting)\b", 4, "mimoradne"),
    (r"\b(consumer price index|cpi)\b", 4, "makro"),
    (r"\b(employment situation|nonfarm|payrolls)\b", 4, "makro"),
    (r"\b(gdp|gross domestic product|pce|personal income and outlays)\b", 2, "makro"),
    (r"\b(producer price index|ppi)\b", 2, "makro"),
    (r"\bpowell\b", 2, "centralni_banka"),
    # krypto: burzy a stablecoiny
    (r"\b(hack|hacked|exploit|breach|stolen)\b", 5, "burza"),
    (r"\b(suspend|suspends|suspended|halt|halts|halted|pause[sd]?)\b.*\b(withdraw|deposit|trading)", 5, "burza"),
    (r"\b(withdraw\w*|deposit\w*|trading)\s+(\w+\s+)?(suspend|halt|pause)", 5, "burza"),
    (r"\b(insolv|bankrupt|chapter 11)", 5, "burza"),
    (r"\bdelist", 2, "burza"),
    (r"\b(depeg|de-peg|lost (its )?peg)\b", 5, "stablecoin"),
    (r"\b(tether|usdt|usdc|circle)\b", 1, "stablecoin"),
    (r"\b(bitcoin|btc)\b", 2, "krypto"),
    (r"\b(crypto|digital asset)", 1, "krypto"),
    (r"\b(etf|exchange-traded)\b", 1, "regulace"),
    (r"\b(approv|disapprov|den(y|ies|ied))", 1, "regulace"),
    (r"\b(charges|sues|lawsuit|enforcement action|settle)", 2, "regulace"),
    (r"\b(binance|coinbase|bybit|okx|kraken)\b", 1, "burza"),
    # geopolitika
    (r"\b(war|invasion|missile|nuclear|attack)\b", 3, "geopolitika"),
    (r"\b(sanction|tariff)", 2, "geopolitika"),
    # výpadky
    (r"\b(outage|degraded performance|major outage)\b", 2, "vypadek"),
]

_KOMPILOVANA = [(re.compile(rx, re.IGNORECASE), b, k) for rx, b, k in PRAVIDLA]


@dataclass
class Hodnoceni:
    skore: int
    kategorie: list[str] = field(default_factory=list)
    duvod: str = ""
    metoda: str = "pravidla"


def ohodnot_pravidly(titulek: str, text: str = "", vaha_zdroje: int = 0) -> Hodnoceni:
    obsah = f"{titulek} {text}"
    body, kategorie, shody = vaha_zdroje, [], []
    for rx, b, k in _KOMPILOVANA:
        m = rx.search(obsah)
        if m:
            body += b
            shody.append(m.group(0).lower())
            if k not in kategorie:
                kategorie.append(k)
    if not shody:  # bez jediné shody je zpráva nedůležitá, ať je zdroj jakýkoli
        body = min(body, 1)
    skore = max(0, min(10, body))
    return Hodnoceni(skore, kategorie, "shody: " + ", ".join(shody) if shody else "bez shody", "pravidla")


SYSTEM_AI = (
    "Jsi risk manažer pro intradenní obchodování BTC (držení hodiny, seance Londýn a New York). "
    "Dostaneš titulek a úryvek zprávy z primárního zdroje. Posuď jen RIZIKO, že zpráva během "
    "příštích hodin výrazně pohne BTC nebo zhorší likviditu. Nikdy nedoporučuj nákup ani prodej. "
    "Skóre 0–10: 0–3 nepodstatné, 4–5 sledovat, 6–7 upozornit tradera, 8–10 zastavit nové obchody. "
    "Důvod napiš česky jednou větou."
)


def ohodnot_ai(titulek: str, text: str, zdroj: str, model: str) -> Hodnoceni:
    """Claude Haiku se strukturovaným výstupem. Volá se jen když je AI zapnutá (stojí peníze)."""
    import anthropic  # lazy: bez AI bot nepotřebuje balíček anthropic
    from pydantic import BaseModel, Field

    class Vystup(BaseModel):
        skore: int = Field(ge=0, le=10)
        kategorie: list[str]
        duvod: str

    client = anthropic.Anthropic()  # klíč z ANTHROPIC_API_KEY v .env
    odpoved = client.messages.parse(
        model=model,
        max_tokens=1024,
        system=SYSTEM_AI,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": f"Zdroj: {zdroj}\nTitulek: {titulek}\nText: {text[:3000]}"}],
        output_format=Vystup,
    )
    if odpoved.stop_reason == "refusal" or odpoved.parsed_output is None:
        raise RuntimeError(f"AI hodnocení selhalo: {odpoved.stop_reason}")
    v = odpoved.parsed_output
    return Hodnoceni(v.skore, v.kategorie, v.duvod, "ai")
