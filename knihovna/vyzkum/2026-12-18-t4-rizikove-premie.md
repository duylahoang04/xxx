# T4: Rizikové prémie obchodovatelné u FTMO (FX carry, komoditní carry) – 2026-12-18

## 1. Závěr pro Duye
FX carry i komoditní carry jsou skutečné, dobře doložené rizikové prémie (platí za ně ti, kdo se kryjí proti krizím), ale u FTMO jsou slabé ze tří důvodů: swap brokera sežere velkou část úrokového rozdílu, výnos přichází s pravidelnými pády (krize 2008, 2020), které by prorazily denní/max. limit, a pro komoditní carry u CFD nemáme termínovou křivku (FTMO nabízí spot-like CFD, ne celou křivku).
Nejlepší kandidát: **FX carry jako filtr/doplněk ke krátkodobému trendu na G10 párech (long vysoký úrok / short nízký), ale jen po změření swapu v MT5**. Doporučuji nejdřív zjistit swap u 6–8 párů ve Free Trialu, teprve pak cokoli testovat. Komoditní carry zatím zahodit.
Hloubka čtení: **jen abstrakty / výpisy z vyhledávače, žádné PDF jsem nečetl celé**. Čísla Sharpe z těchto studií jsou [Z PAMĚTI – ověřit]. Oficiální stránka FTMO o swapech nebyla dostupná (ftmo.com je v tomto prostředí blokované), swap musí Duy zjistit v MT5.

## 2. Co jsem hledal
- Dotazy (OpenAlex + arXiv přes `hledej_studie.py`): „carry trade currency returns risk premium“, „commodity futures carry term structure roll yield“, „carry trade after transaction costs forward bias“; 1× WebSearch (Koijen et al.); 1× WebFetch ftmo.com/en/faq (selhalo: doména nedostupná). Pokus o nber.org: 403.
- Nalezeno ~24 položek, přečtených abstraktů ~8, celých studií 0. Zápis jde i do `knihovna/nalezene.jsonl`.
- Z projektu: MOZEK.md sekce 5; `docs/nasdaq-prop-a-data.md` říká, že swap u FTMO US100 je NEOVĚŘENO a stránka symbolů se vykresluje JavaScriptem (robot ji nepřečte).

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt |
|---|---|---|---|---|---|---|---|
| FX carry G10 (long vysoký / short nízký úrok) | Lustig–Roussanov–Verdelhan (Common risk factors in currency markets, 2011) [Z PAMĚTI]; Menkhoff et al. 2012 [Z PAMĚTI]; Barroso–Santa-Clara; „Pricing Currency Risks“, J. Finance 2022 ([OpenAlex, abstrakt](https://doi.org/10.1111/jofi.13170) – odkaz z OpenAlexu neověřen) | Ti, kdo se kryjí proti krizím a drží „bezpečné“ měny (JPY, CHF) | Roční prémie ~ úrokový rozdíl (cca 2–5 %/rok ODHAD u jednoho páru), ale brokerská přirážka ke swapu může odebrat velkou část; spread FX malý, protože držíme týdny | Po zveřejnění se prémie zmenšila a má pády (2008) [Z PAMĚTI – ověřit] | Úroky: FRED/BIS zdarma; ceny: už stažitelné | Swing OK (víkend, EA povoleno dle `docs/nasdaq-prop-a-data.md`); málo obchodů (držení dny–týdny) → pozor na 4 dny obchodování; riziko pádu vs. 10 % max. ztráta | **Postoupit jen s ověřeným swapem** |
| FX carry + trend/reverze (kombinace, „Pricing Currency Risks“) | J. Finance 2022, abstrakt: úrokový rozdíl, trend a návrat k průměru stačí na podmíněně efektivní portfolio | stejné + chybně oceněné trendy | Autoři nepíší bp na obchod v abstraktu; nevím | Tvrdí, že cenotvorba pokrývá známé strategie; nepřečteno | stejná | stejně | **Nejlepší nápad k přečtení celého textu** |
| Měnový carry a komodity (Ready–Roussanov–Ward, J. Finance 2017) | OpenAlex abstrakt: komoditní měny (AUD, NOK) mají vysoké úroky, exportéři hotových výrobků nízké | Riziko komoditních šoků | Neuvedeno | Nečteno | stejná | stejně | Podpůrný argument, ne samostatná strategie |
| Komoditní carry / roll yield (Koijen et al. 2018; Gorton–Hayashi–Rouwenhorst, Fundamentals of Commodity Futures Returns, NBER 2007) | [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:127:y:2018:i:2:p:197-225) (sekundární zdroj); OpenAlex abstrakt Gorton | Hedgeři producentů (platí za zajištění); zásoby (Theory of Storage) | Kladné Sharpe napříč třídami podle WP 2013 (sekundárně); konkrétní bp nevím | Publikace 2007/2018; po financializaci slabší [Z PAMĚTI – ověřit] | Křivky futures: placená/Databento kredit; zdarma jen omezeně | **CFD u FTMO nemá křivku**; CFD na ropu se rolují s nákladem v ceně, zisk z roll yield by byl skryt v „swapu“ | **Zahodit** pro FTMO |
| Pokles carry po zveřejnění / krize | Glasgow PhD 2017 „Currency crash risk in the carry trade“ (abstrakt); UNC PhD 2026 „Essays on the Currency Risk Premium“ (abstrakt) | – | – | – | – | – | **Přečíst úvod disertace UNC 2026 (nejnovější přehled)** |

## 4. Nejlepší: FX carry (+ trend) na G10
**Pravidlo podle literatury (obecně, ne přesně z jedné studie, nečteno):** na konci měsíce seřadit měny podle úrokového rozdílu, long horní třetina, short dolní třetina, držet měsíc. U FTMO to jde přes páry vs. USD (AUD, NZD, NOK, MXN? atd. – seznam symbolů v MT5 nutno ověřit).
**Slabiny:** (1) negativní šikmost – pomalý růst, prudké pády (JPY svíčky při vyklízení pozic); (2) swap FTMO = úrok + přirážka; u „long vysoký úrok“ často swap dostaneme kladný jen malý, u „short nízký úrok“ platíme [ODHAD – ověřit v MT5]; (3) CFD swap se platí třikrát o středě; (4) po 2008 byl výkon carry zjevně slabší [Z PAMĚTI – ověřit], 2020–2026 jsem nenašel zdroj.
**Future work autorů (z abstraktů):** Koijen: žádný model carry plně nevysvětlí (riziko recese, likvidity, volatility) → hledat, co to je; J. Finance 2022: kombinovat carry + trend + reverzi v reálném čase.
**Návrh rozšíření:** carry jako znaménko k trendu (obchodovat jen trend, který jde stejným směrem jako carry; to je podobné S6/S9 a vyhne se samostatné carry-pasti) a filtr volatility (VIX/FX vol) – vypnout při poklesu.
**Rychlá kontrola (první, co spočítat):** 1) v MT5 Free Trial zjistit swap long/short u AUDUSD, NZDUSD, USDJPY, USDCHF, USDNOK, USDMXN, USDZAR a porovnat s oficiálním úrokovým rozdílem (FRED/BIS) – rozdíl je přirážka. 2) Roční „zbytek“ = |úrokový rozdíl| − přirážka − spread/počet změn. 3) Pokud zbude < ~1,5 %/rok na pár, hotovo. Pro Sharpe ~1 by carry sám potřeboval volatilitu páru ~8 %/rok a zbytek ≥ 8 %, což u G10 nikdy nebývá, takže carry samostatně Sharpe 1 nedá [ODHAD, výpočet z pořadí velikostí].

## 5. Zahozené
- Komoditní carry přes křivku futures: CFD u FTMO nemá křivku, data zdarma nemáme.
- Samostatný carry jako hlavní strategie: nízký Sharpe po nákladech a pády → nesedí na 10 % limit.
- Carry v krypto (S7): už neprošlo.
- „Forward premium bias“ studie (SSRN 2010, 2016): vysvětlují, proč carry existuje, ne jak ho obchodovat.

## 6. Otevřené otázky
- Swap FTMO u FX párů a komodit: oficiální stránka nedostupná (ftmo.com blokované, FAQ nenačteno; `ftmo.com/en/symbols/` se podle `docs/nasdaq-prop-a-data.md` vykresluje JavaScriptem). Duy musí v MT5 (Specifikace symbolu → Swap Long/Short) nebo u podpory.
- Nikdo jsem nenašel zdroj pro výkon FX carry 2020–2026: stáhnout úroky z FRED/BIS a spočítat jednoduchý G10 carry z cen zdarma (jen kontrola, ne test).
- Povolil by Duy přečíst celý text „Pricing Currency Risks“ (J. Finance 2022; PDF pravděpodobně za paywallem, hledat SSRN verzi)?

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Swap a držení přes noc|Swap a držení přes noc]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[MOZEK|MOZEK]] · [[docs/nasdaq-prop-a-data|Nasdaq: prop firmy a data (rešerše 2026-12-17)]]
- **Zmiňuje ji:** [[knihovna/vyzkum/2026-12-21-nezavisle-strategie|Strategie nezávislé na S14 (intradenní momentum NQ) – 2026-12-21]]
<!-- /souvisi -->
