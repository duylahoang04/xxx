# Jak postavit přesného předpovídače (23. 12. 2026, zadal Duy 3:48)

Navazuje na rešerši vlákna, které vlastní bota (`prognozy/bot.py`). Tady je jen to, co v ní chybělo.

## 1. Návod s čísly: BLF (Murphy, UBC, [arXiv 2604.18576](https://arxiv.org/abs/2604.18576))
Čteno: abstrakt, metoda, tabulky s vypínáním částí. 400 zpětných otázek ForecastBench; index 0–100, víc je lépe. Autor hlásí 71,0 proti 70,9 u mediánu
superprognostiků (jiné otázky i období, srovnání je opatrné). Otázky jen ano/ne, model Gemini 3.1 Pro.

| Co se vypne | Ztráta bodů | Náš bot dnes |
|---|---|---|
| hledání zpráv i nástroje | 5,6 | má hledání |
| hledání zpráv | 4,6 | má |
| hledání po krocích (místo toho vše naráz, pak úvaha) | 3,8 | **nemá**: hledá jednou |
| průběžný zápis „odhad + důkazy pro a proti“ po každém kroku | 3,0 | **nemá** |
| 5 nezávislých pokusů, zprůměrovaných, místo 1 | 1,2 | má 2 (se 3 pokusy 1,0) |
| kalibrace podle minulých chyb | na ForecastBench neprůkazné | nemá |

- Na 113 otázkách Metaculus (2. čtvrtletí 2025) má totéž pořadí, ale intervaly se překrývají. Slabší model tam stál 7 bodů skóre, kalibrace přidala skoro 7 (.150 → .136 Brier).
- Cena: asi 230 USD za 400 otázek × 5 pokusů, tedy asi 0,12 USD na pokus (jejich model a ceny). Při 0,30 USD na otázku vyjdou 2 pokusy (ODHAD).

## 2. Pozor na zkoušku na vyřešených otázkách
[arXiv 2602.00758](https://arxiv.org/abs/2602.00758): i s filtrem data vrátil Google u 41 % otázek stránku, která přímo prozrazuje výsledek. Brier 0,108 s prozrazením, 0,242 bez něj.
Zkouška se zprávami proto lže. Poctivě jde jen naostro (MiniBench, výsledky do 2 týdnů), nebo na číselných řadách z minulosti.

## 3. Kde se hodí náš vlastní model: Market Pulse
Veřejné API, turnaj 26Q4: z 69 dílčích otázek je 49 (71 %) čistě o rozdělení ceny za 2 týdny (VIX, 10letý výnos, spread HY, NQ − S&P, zlato − S&P, ropa − S&P, Nvidia − Apple a − Microsoft).
Nejde o směr, ale o správnou šířku rozdělení. To umí statistika: volatilita (HAR, `docs/vol-har-kontrola.md`), tlusté okraje, korelace. Zdarma, bez kreditu na AI
a jde poctivě otestovat na minulosti. Výhra tu znamená lepší šířku než ostatní, ne zisk na burze.

## Navržené pořadí
1. Číselný model pro Market Pulse. Laťka předem: na neviděných letech lepší skóre rozdělení (CRPS / log) než prostá historická šířka, t ≥ 2. Potom porovnání s komunitou.
2. Bot: hledání po krocích s průběžným zápisem místo kola s kritikem, 2–3 pokusy a průměr v logitech (dělá vlákno bota).
3. MiniBench naostro, kalibrace až po ODHAD 100+ vyřešených otázkách.

**Neověřeno:** výplaty botům a termín pro Market Pulse 27Q1 (stránka zatím neexistuje), zda BLF funguje s jiným modelem a na číselných otázkách.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje:** [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]]
<!-- /souvisi -->
