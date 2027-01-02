# Vlna 3 – U: Market profile a likvidita (praxe)
Hloubka: CBOT Market Profile Home Study Guide (1996) doslova prvních 120k znaků (části I a začátek II; části III–VI nečteny – limit nástroje); CME příručky, Kaiko, CryptoSlate celé; Amberdata nedostupné (přesměrování).

## CBOT – Market Profile Home Study Guide (Steidlmayer, 1996)
- „Nástroj pro rozhodování, ne obchodní systém."
- Value area = 70 % objemu (algoritmus: od ceny s max. objemem přidávat po dvou cenách větší stranu).
- Initial balance (IB) = čas, než se najde oboustranný obchod (~1 h).
- Typy dnů: normální (~85 % rozpětí v IB), neutrální, normální variace (rozšíření do ~2× IB), **trendový (rozšíření > 2× IB, zavření na extrému)**.
- Iniciativní vs responzivní obchod (nákup nad hodnotou = iniciativní).
- Pravidla: ve vyvážených dnech obchodovat rotace, nehonit průrazy; rostoucí objem s cenou = pokračování.
- Důkaz: jen ilustrace 1986–1991, žádná statistika.
## CME – Treasury a FX Market Profile průvodci
Jen dashboard spreadů a hloubky knihy (T+1). Bez pravidel.
## Kaiko (2024) – Likvidita a velké prodeje
Hloubka 1 %, poměr objem/hloubka, slippage. Slippage BTC 5. 8. 2024 se ztrojnásobila během hodin. → filtr nákladů.
## CryptoSlate/Kaiko (2026) – Víkendová likvidita BTC
US seance ~47 % objemu, víkend ~½ objemu pracovního dne; hloubka 1 %: Binance ~30 mil. $. → víkend menší pozice.

## Kandidáti na nové filtry (k testu, ne přidáno)
- F12 **Typ dne**: momentum jen ve dnech, kdy cena opustila IB / value area se posouvá (trendový den); ve vyvážených dnech ne. Souhlasí se Shen (funguje ve dnech vysoké aktivity).
- F13 **Víkend**: o víkendu poloviční velikost nebo neobchodovat (Kaiko; Hansen 2021).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
- **Zmiňuje ji:** [[knihovna/v5-manual-nastroju|Manuál nástrojů order flow a option flow (BTC, Nasdaq, S&P 500)]]
<!-- /souvisi -->
