# Porušuje S14f pravidla FTMO? (21. 12. 2026)

Zdroje (staženo 21. 12. 2026): [Forbidden Trading Practices](https://ftmo.com/en/forbidden-trading-practices/),
[Trading Objectives](https://ftmo.com/en/trading-objectives/), [Swing FAQ](https://ftmo.com/en/faq/ftmo-swing-account-type/),
seznam symbolů a obchodních hodin `ftmo.com/wp-json/ftmo/symbols` (US100.cash: seance 23:05–21:50 UTC, páka Swing 1:15, komise 0).
Diagnostika: `scripts/ftmo_soulad_s14f.py` → `vysledky/ftmo_soulad_s14f.csv`. Není to nový pokus (jen ubírá vstupy), N se nemění.

## Výsledek: S14f v základu pravidla neporušuje, potřebuje 2 úpravy provozu

| Pravidlo FTMO | S14f | Stav |
|---|---|---|
| Denní ztráta 3 %, max. ztráta 10 % statická | plán challenge: denní stop −2 %, simulace s 3 %/10 % | OK, stop musí být v MT5 jako tvrdý příkaz |
| Min. 4 obchodní dny | obchod v 59 % dnů | OK |
| Páka Swing 1:15 | max. 4× nominál (400k u 100k účtu) | OK |
| Swap / držení přes noc | vše zavřeno v 16:00 ET (21:00 UTC), před přechodem dne | OK, swap 0 |
| Zneužití chyb cen, zpožděných dat | signál z vlastních dat NQ, obchod za tržní cenu | OK |
| Opačné pozice mezi účty | jeden účet, jedna pozice | OK |
| EA „hyperaktivní“ > 2 000 požadavků/den | 0–4 obchody denně, zadává ručně Duy | OK |
| AI/software pro „nefér výhodu“ | AI jen analyzuje a doporučuje, nic nezadává | OK (šedá zóna formulace, riziko nízké – ODHAD) |
| Třetí strana obchoduje za tebe | Claude nikdy nezadává obchody | OK, musí to tak zůstat |
| Řízení rizika: výrazně větší pozice než obvykle | velikost podle volatility, riziko na obchod stejné; max/průměr páky ~2× | OK, nesmí se ručně „přifukovat“ |
| **Gap trading ≤ 2 h před zavřením trhu na ≥ 2 h** | vstupy až do 15:30 ET; v pátek US100 zavírá 21:50 UTC (16:50 ET) na víkend | **PORUŠENÍ v pátek (a před svátkem) v 15:00 a 15:30 ET** → oprava: tehdy žádný nový vstup |
| **Gap trading při velkých plánovaných zprávách** | FOMC 14:00 ET padá do seance; CPI/NFP 8:30 jsou před první kontrolou 10:00 | **riziko u FOMC** → oprava: v den FOMC ve 13:30 zavřít a ve 13:30/14:00 neotvírat |
| Denní přestávka US100 (21:50–23:05 UTC = 1 h 15 min) | kratší než 2 h | netýká se |
| Consistency (nejlepší den ≤ 50 % zisku) | jen 1-Step a odměny na FTMO účtu; u 2-Step výzvy ne | výzvu neblokuje; u výplat zpoždění (viz níže) |

## Co úpravy stojí (2010–11/2026, Sharpe)

| Varianta | náklady 1× | náklady 2× (spread FTMO) | od 2020, 1× | od 2020, 2× | obchodů |
|---|---|---|---|---|---|
| S14f beze změny | 0,85 | 0,39 | 1,44 | 1,31 | 3 357 |
| + bez vstupu v pátek 15:00/15:30 | 0,83 | 0,38 | 1,42 | 1,30 | 3 298 |
| + i FOMC úprava (doporučeno) | 0,87 | 0,42 | 1,40 | 1,27 | 3 301 |

Úpravy stojí ~0,03–0,04 Sharpe od 2020. Tohle je pravidlo provozu, ne ladění: platí i v paperu.

## Consistency u výplat (ODHAD, ověřit u FTMO)
Text pravidla říká „to be eligible for a Reward on an FTMO Account“ a neříká jen 1-Step. Kdyby platilo i u 2-Step,
S14f má zisk soustředěný do málo dní: po 14denním cyklu by podmínku splnilo jen ~8 % cyklů, medián čekání
na výplatu ~50 obchodních dní (90 % do ~160). Není to porušení, jen pozdější výplata. Zeptat se FTMO podpory.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje ji:** [[agenti/strategie/S14f QQQ|S14f na QQQ]] · [[agenti/strategie/S14f|S14f (pásmo šumu, Nasdaq)]] · [[docs/plan-challenge|Plán FTMO challenge se S14f (23. 12. 2026)]] · [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
