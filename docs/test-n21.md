# N21: průlom prvních 30 minut na Nasdaqu, reel @thatonequant (23. 12. 2026)
Zadání Duy 23. 12. 2026 16:02. Plán zamčený předem `docs/test-n21-prereg.md` (d958e8a), kód `scripts/test_n21.py`, čísla `vysledky/n21.json`.

## Verdikt: NEPROŠLO, 0 z 5. N 383 → 384
Autor neprodává strategii. Ukazuje, jak ze 100 000 verzí vybrat vítěze (+154 186 USD na 2023–24) a že na nových letech selže. Má pravdu.

| Vítěz (30 min, stop 2×, cíl 2,5×, konec 14:30) | 6/2010–2022 | 2023–24 (tady vybíral) | 2025–11/2026 |
|---|---|---|---|
| Zisk 1 kontraktu s jeho náklady | **−70 333 USD** | +143 687 USD | +22 721 USD |
| Pořadí mezi 100 000 verzemi | 96 484. | 15. | 24 877. |
| Sharpe s náklady FTMO | **−0,43** | 1,99 | **0,03** |
| Sharpe s 2× náklady | −0,65 | 1,79 | −0,16 |
| Okolní nastavení, střední Sharpe | −0,46 | 1,51 | 0,11 |
| S14f ve stejných letech | 0,94 | 2,07 | 0,61 |

Podmínky: 2010–22 ≥ 0,5 ne; 2025–26 ≥ 0,5 ne; přidá k S14f ne (−0,63 a −0,20, p 1,0, korelace 0,33); okolí ne; strážce ne (DSR 0,007).

## Sedí jeho čísla? Ano (známka A)
| Tvrzení | Video | My |
|---|---|---|
| Zisk vítěze 2023–24 | 154 186 USD, 493 obchodů, 55,0 % | 143 687 USD, 485, 54,6 % |
| Ukázkový obchod 10. 11. 2023 | vstup 15 391,00, +170,5 bodu | totéž na tick |
| Přeučení (PBO) | 17,2 % | 17,5 % |
| Nejlepší verze čistým štěstím | 84 877 USD | 86 071 USD |
| Vítěz lepší než štěstí | 98 % | 94 % |
| Pořadí na 2025–26 | 24 126. | 24 877. |

Rozdíl v zisku dělá 8 pátků, kdy končí kontrakt (4 ročně). V našem souboru NQ chybí, stejně tak ve všech našich testech na něm (1,6 % dnů).

**Co ve videu není:** vítěz v letech 2010–2022 prodělával, z těch 13 let byly v R plusové jen 4. Samotné 2 roky dat jsou na výběr málo.
Topstep (20 z 24 před, 14 z 24 zrušených po) jsme nepřepočítávali.

## Co si z toho vzít
- Whiteův test prošel na 94–98 %, a strategie přesto selhala. Jeden test náhody nestačí, rozhodly starší roky a zamčená data.
- Jeho postup je stejný jako náš (zamčená data, laťka podle počtu pokusů). My navíc chceme roky před obdobím výběru.
- Průlomy ráno na NQ jsou tím uzavřené: S10, N20 (Legion, Sovereign, Reaper) i N21 neprošly. Kdyby se z mřížky něco bralo, přičíst k N všech 100 000 verzí.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/N21|N21]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/test-n21-prereg|N21: předregistrace testu „průlom prvních 30 minut“ (23. 12. 2026,…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
