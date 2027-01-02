---
tags: [navod]
---
# Graf a mapa vaultu

Zpět na [[Návody/Návody|Návody]].

## Ovládání grafu
- Otevřeš ho klávesami **Ctrl+G**.
- Kolečkem myši přibližuješ a oddaluješ. Názvy se ukážou až po přiblížení.
- Najetím na bublinu zvýrazníš, s čím souvisí, kliknutím ji otevřeš.
- Čím víc odkazů bublina má, tím je větší.

## Odstíny
Čím světlejší, tím důležitější. Bílá je hlavní strategie S14f a nejdůležitější poznámky, skoro černá jednotlivá data a skripty.

## Když zmizí barvy nebo tečky
Nastavení grafu se vrátilo na výchozí. Napiš Claudovi „revitalizuj graf“. V nastavení grafu neklikej na šipku pro obnovení výchozího nastavení, barvy smaže.

Když se po úpravě od Clauda nic nezmění, restartuj Obsidian.

## Kde co najdeš
- [[Mapa/Mapa složek|Mapa složek]]: složky jako bubliny. Velikost je objem dat, oranžová je klíčová, modrá důležitá, šedá pomocná.
- [[Mapa/Strategie|Strategie]]: ke každé zadání, testy, skripty a data. Hlavní je [[Mapa/Strategie/S14f|S14f]].
- [[Mapa/Studie|Studie]]: poznámky z knihovny podle témat.
- [[Mapa/Nevyužité soubory|Nevyužité soubory]]: co se kam zařadilo a co je skryté z hledání a grafu.

## Nové poznámky
Poznámka, kterou přidáš, se v grafu objeví hned jako samostatná tečka. Na strategie a pojmy se napojí, až napíšeš „aktualizuj mapu“. Samo se to neděje.

Propojení dělá skript `python3 scripts/propoj_mozek.py`. Doplní seznamy složek a na konec každé poznámky napíše „Souvisí“: ke které strategii a tématu patří a na co navazuje. S přepínačem `--kontrola` jen vypíše, co plave. Blok „Souvisí“ ručně neupravuj, skript ho přepisuje. Zamčená zadání testů (prereg) ho nemají, na ně se dostaneš ze strategie nebo z výsledku testu.
