---
tags: [zdroj-agent]
zapnuto: false
---
# Vzor: signály z X automaticky

Čte příspěvky vybraného účtu přes oficiální rozhraní X. **Je placené**, podle [ceníku](https://docs.x.com/x-api/getting-started/pricing) 0,005 USD za přečtený příspěvek. V nastavení X si dej měsíční strop.

1. Na [developer.x.com](https://developer.x.com/) si založ přístup a zkopíruj „Bearer Token“.
2. Klíč nikdy nepiš do vaultu, synchronizuje se. Ve Windows otevři „Upravit proměnné prostředí pro váš účet“ a přidej proměnnou `AGENT_X` s klíčem. Pak se odhlas a přihlas.
3. V adrese níž přepiš `UCET` na jméno účtu bez zavináče a zaškrtni `zapnuto`.

```json
{
  "druh": "signaly",
  "odkud": "web",
  "url": "https://api.x.com/2/tweets/search/recent?query=from%3AUCET%20-is%3Aretweet&tweet.fields=created_at&max_results=100&start_time={od}",
  "format": "json",
  "polozky": "data",
  "klic": "AGENT_X",
  "sloupce": {"cas": "created_at", "text": "text"},
  "musi_obsahovat": ["NQ", "$NQ", "Nasdaq"],
  "slova": {
    "nakup": ["long", "buy"],
    "prodej": ["short", "sell"],
    "zavrit": ["close", "closed", "flat"]
  }
}
```
