# Knihovna znalostí (mozek projektu)

Claude se mezi sessions nic „nenaučí" sám. Co ví, je to, co je zapsané tady.
Každá studie nebo kniha → jedna kartička v `karticky/`. Každá session čte kartičky, ne znovu web.

## Jak přidat zdroj
1. Duy nahraje PDF do projektu (SSRN, knihy, studie) nebo pošle odkaz.
2. Claude přečte celé PDF a napíše kartičku podle šablony níže.
3. Kartička se odkáže v `docs/strategie-zdroje.md`, pokud mění hypotézy.

## Šablona kartičky (`karticky/<autor-rok>.md`)
- **Citace:** autoři, rok, časopis/SSRN, odkaz
- **Typ:** recenzovaná studie / pracovní verze / kniha / výzkum prodejce
- **Data:** trh, burza, období, frekvence
- **Měřítko:** přesná definice (vzorec)
- **Hlavní výsledek:** čísla (R², t-stat, přesnost, horizont)
- **Predikuje, nebo jen vysvětluje?**
- **Po poplatcích?**
- **Co z toho bereme do pravidel:** konkrétně
- **Slabiny a rizika:** malý vzorek, jiný trh, look-ahead…

## Automatické získávání znalostí (místo ručního čtení stovek studií)
1. **Hledání:** `scripts/hledej_studie.py` prohledá OpenAlex (indexuje SSRN, arXiv i časopisy),
   uloží název, rok, počet citací, abstrakt a odkaz na volné PDF do `knihovna/nalezene.jsonl`.
2. **Třídění:** podle relevance a citací. Přednost mají přehledové studie (review/survey), které shrnují desítky jiných.
3. **Rychlé shrnutí:** abstrakty zpracuje Claude přímo v session (žádné placené API, 0 Kč).
4. **Plné čtení:** jen top ~20 studií → kartičky.
5. **Hlavní zdroj znalostí jsou naše vlastní data:** backtest na BTC ukáže, co funguje, lépe než jakákoli studie.

Vyžaduje cloudové prostředí `mf-millionaire-trading` (povoluje OpenAlex, Semantic Scholar, arXiv, Binance, Bybit, Deribit).

<!-- souvisi -->
---
## Souvisí
- **Patří k:** [[knihovna/SEZNAM|Seznam studií (cíl: 100 přečtených celých)]] · [[knihovna/kvant/README|Kvantová znalostní báze („mozek“ – mikrostruktura, HFT,…]] · [[Mapa/Studie|Studie]]
- **Zmiňuje:** [[docs/strategie-zdroje|Order flow a option flow: co říká výzkum (ověřeno 2026-12-15)]]
<!-- /souvisi -->
