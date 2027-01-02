# Architektura: motor (kód) + mozek (Claude)

## Proč
- Claude odpovídá za několik sekund a každé volání stojí peníze (tokeny).
- Order flow daytrading potřebuje reakce v milisekundách a sleduje tisíce obchodů za minutu.
- Proto **Claude nesmí rozhodovat o každém ticku**. To dělá kód.

## Rozdělení
| Vrstva | Kdo | Co dělá | Rychlost | Cena |
|---|---|---|---|---|
| **Motor** | Python kód | čte data z burzy, počítá order flow (delta, imbalance, objemový profil), kontroluje pevná pravidla strategie, hlídá risk a pravidla prop firmy, posílá příkazy | milisekundy | zdarma |
| **Mozek** | Claude přes API | ráno: rozbor trhu a zpráv, nastavení režimu dne; u signálu: schválit/zamítnout a vysvětlit proč; večer: rozbor chyb, návrh úprav pravidel | sekundy | platí se, ale málo volání |
| **Paměť** | soubory v repozitáři | pravidla (`config/*.yaml`), deník chyb, výsledky backtestů | – | zdarma |

Pravidla strategie jsou v souboru, ne v hlavě Claude. Claude navrhuje změny, kód je provádí,
backtest je ověří. Tím je systém rychlý, levný a opakovatelný.

## Backtest
- Rozhodnutí podle pravidel dělá kód na celé historii (rychle, zdarma).
- Claude rozebírá jen chybné obchody a vzorek ostatních (ne každý obchod).
- Hromadné rozbory přes Batch API (o 50 % levnější) a s prompt cachingem.

## Levnější modely
- Filtrování zpráv a jednoduché třídění: nejlevnější model (Haiku).
- Rozhodnutí a rozbor chyb: silnější model.

## Šetření tokenů při vývoji (sessions s Claude)
- Co se jednou zjistí, zapíše se do `docs/` a příště se čte ze souboru, ne znovu z webu.
- Krátké, soustředěné sessions s jedním cílem. Opakované kroky jako skripty (`scripts/`).
- Velký průzkum (např. prop firmy) jen jednou a pak jen aktualizace změn.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
