---
tags: [mapa]
popis: "Hlavní mapa vaultu"
stav: "4d6bf05 24. 12. 2026"
---

# Mapa složek

Větší bublina znamená víc dat ve složce, barva a blízkost ke středu její důležitost. Složky otevřeš odkazem v tabulce pod mapou. Velikosti jsou zmenšené, aby malé složky nezmizely, proto je na bublině i skutečný objem.

Barvy: oranžová je klíčová složka, modrá důležitá, šedá pomocná.

![[Mapa/bubliny.svg]]

## Kam rovnou

- [[Mapa/Strategie/S14f|S14f, hlavní strategie]]: pravidla, výsledky, rizika a co dál
- [[MOZEK|MOZEK]]: aktuální stav projektu, začni sekcí 0
- [[Mapa/Studie|Studie podle témat]]
- [[docs/latka-a-konec|Laťka]]: kdy je strategie dobrá a kdy končí
- [[Mapa/Agenti|Agenti]] a [[docs/mt5-robot-navod|robot]] do MetaTraderu
- [[Mapa/Strategie|Strategie a jejich data]]
- [[Mapa/Pojmy|Pojmy napříč složkami]]
- [[Mapa/Nevyužité soubory|Nevyužité soubory]]: co se zařadilo a co je skryté

## Všechny složky

| Složka | Co v ní je | Soubory | Objem | Důležitost | Odkazů z projektu |
|---|---|--:|--:|---|--:|
| [[Mapa/Dokumenty\|Dokumenty]] (`docs`) | Plány, zadání testů, výsledky testů, pravidla FTMO a řízení rizika. | 157 | 0,6 MB | Klíčová | 435 |
| [[Mapa/Výsledky\|Výsledky]] (`vysledky`) | Naměřená čísla z testů: CSV a JSON ke každé strategii. | 134 | 11,9 MB | Klíčová | 298 |
| [[Mapa/Skripty\|Skripty]] (`scripts`) | Programy, které testy počítají a stahují data. | 124 | 0,7 MB | Klíčová | 223 |
| [[Mapa/Knihovna\|Knihovna]] (`knihovna`) | Přečtené studie, rešerše, kvantové kapitoly a výtahy z videí. | 168 | 3,7 MB | Klíčová | 96 |
| [[Mapa/Soudy\|Soudy]] (`runs`) | Pro a proti u každé strategie a verdikt soudce. | 93 | 0,2 MB | Důležitá | 45 |
| [[Mapa/Nastavení\|Nastavení]] (`config`) | Kalendář zpráv, výsledky firem a hranice datových období. | 3 | 29 kB | Důležitá | 35 |
| [[Mapa/Deník chyb\|Deník chyb]] (`journal`) | Chyby z testů a obchodování nanečisto a co se změnilo. | 1 | 19 kB | Důležitá | 27 |
| [[Mapa/Obchodování nanečisto\|Obchodování nanečisto]] (`paper`) | Modely, které teď běží nanečisto, a jejich nastavení. | 14 | 80 kB | Důležitá | 26 |
| [[Mapa/Přepis chatu\|Přepis chatu]] (`mozek`) | Celý dosavadní rozhovor s AI. | 1 | 65 kB | Důležitá | 2 |
| [[Mapa/Kontroly kódu\|Kontroly kódu]] (`tests`) | Automatické kontroly, že skripty počítají správně. | 25 | 48 kB | Pomocná | 11 |
| Nastavení AI (`.claude`) | Aktivní návody a pomocníci pro Claude. Obsidian skryté složky neukazuje. | 73 | 0,5 MB | Pomocná | 10 |
| [[Mapa/Agenti\|Agenti]] (`agenti`) | Pět programů od Draga pro MetaTrader na Windows. | 41 | 0,2 MB | Důležitá | |
| [[Mapa/MetaTrader\|MetaTrader]] (`mt5`) | Indikátor se signály S14f pro MetaTrader 5. | 7 | 25 kB | Pomocná | 6 |
| [[Mapa/Prognózy\|Prognózy]] (`prognozy`) | Předpovídací bot a číselný model. | 2 | 13 kB | Pomocná | 6 |
| [[Mapa/Sklad dovedností\|Sklad dovedností]] (`sklad`) | Stažené návody pro AI. Zabírají hodně místa, pro obchodování nejsou zdrojem dat. | 1162 | 12,5 MB | Pomocná | 5 |
| [[Mapa/Reporty\|Reporty]] (`reporty`) | Šablony stránek s výsledky. | 5 | 75 kB | Pomocná | 3 |
| [[Mapa/Cizí knihovny\|Cizí knihovny]] (`vendor`) | Převzatý kód: permutační test a kvantové vzorce. | 19 | 54 kB | Pomocná | 3 |
| GitHub (`.github`) | Automatická úloha na GitHubu. Obsidian skryté složky neukazuje. | 1 | 1 kB | Pomocná | 0 |

Důležitost se počítá podle toho, kolikrát na složku odkazují ostatní poznámky a skripty: od 90 klíčová, od 20 důležitá, jinak pomocná. Přepis chatu je zařazený výš ručně, protože ho MOZEK doporučuje číst hned po pravidlech.
