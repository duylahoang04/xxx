# Test S43: upravený model vantxr (jen silné dny) – NEPROŠLA, 3 z 5 kritérií (23. 12. 2026)

Předregistrace `docs/strategie-s43-prereg.md` (zámek 78961ed, jeden běh), kód `scripts/test_s43.py`, čísla `vysledky/s43.json`, dny `vysledky/s43_dny.csv`,
pokus o zabití `scripts/zabij_s43.py` → `vysledky/s43_zabij.json`. Data NQ jsou viděná, nejvýš KANDIDÁT. N = 329 (24 variant vývoj, 1 test).

**Pravidlo:** v 9:35 NY ve směru ceny vůči VWAP od 18:00, ale jen když je cena aspoň 0,3 běžného denního rozpětí daleko. Stop 0,25, cíl 1 rozpětí, po 1R stop na vstup, konec 15:55.

| Čistý Sharpe | 2010–2018, náklad v dnešním poměru | 2010–2018, pevných 1,95 b | 2019–11/2026, pevných 1,95 b |
|---|---|---|---|
| Původní vantxr (přísná verze) | 0,57 | −1,30 | 0,83 |
| **S43** | **0,76** | **0,31** | **1,05** (t 2,96) |
| S14f | 0,93 | −0,66 | 1,06 |
| S14f + S43 půl na půl | – | – | 1,38 |

Vývojové roky nejsou důkaz, S43 se na nich vybírala.

| Kritérium | Výsledek | |
|---|---|---|
| 1 Sharpe ≥ 0,5, obě části kladné | 1,05; do 2022 0,90; od 2023 1,20 | ✅ |
| 2 lepší než neupravené | 1,05 vs 0,83 | ✅ |
| 3 náklady 2× ≥ 0,3 | 0,87 | ✅ |
| 4 doplněk S14f | rozdíl +0,32, **p 0,13** (chtěli jsme < 0,10); šance na FTMO do roka 71 vs 57 % | ❌ |
| 5 strážce dat | DSR **0,44** (chtěli jsme 0,95) | ❌ |

**Obchody 2019–11/2026:** 407, tj. 51 ročně, úspěšnost 26 %, průměr +0,25 R po nákladech. Při riziku 0,5 % na obchod +6,6 % ročně a největší propad 11,6 %.
S14f při 1 % denní volatility +14,8 % ročně a propad 18,4 %, na stejný propad tedy vydělá víc.

## Jak moc se liší od S14f
- Denní korelace 0,19, ve dnech obchodu S43 0,29. S43 obchoduje asi 50 dnů ročně, S14f asi 140.
- V 68 % dnů S43 obchoduje i S14f, z toho v 84 % stejným směrem.
- Vydělávají ve stejných dnech: 24 % obchodních dnů S14f, které sdílí se S43, nese 70 % jejího zisku. Když S43 obchoduje sama, prodělává 0,59 R na obchod.
- Je to tedy příbuzný model (stejný zdroj: velké dny Nasdaqu), jen s jiným vstupem a výstupem. Klidné dny neřeší.

## Pokus o zabití
Přežila: 3× náklady 0,69, vstup o 5 minut později 1,20, o 10 minut 0,74, bez 10 nejlepších dnů 0,69, stop o 5 b horší 0,69. Náhodný směr ve stejných dnech je lepší jen v 0,1 % případů, náhodný výběr dnů v 0,8 %.
Slabiny: vstup za nejhorší cenu minuty −0,06, stop o 10 b horší 0,34, bez 20 nejlepších dnů 0,28. Tři čtvrtiny obchodů končí na stopu, takže rozhoduje skluz, který nemáme změřený.

## Co to znamená
- Filtr silných dnů pomohl. Širší stop ani pozdější posun stopu nepomohly (výběr 2010–2018), první odhad v chatu byl v tomhle špatně.
- Přínos ke S14f není prokázaný. Kdyby S43 byla ve skutečnosti poloviční (0,53), spojení vyjde na ~1,03, tedy nic navíc.
- Další varianty na těchto datech se nedělají. Čistý důkaz může dát jen sledování nanečisto od 12/2026.

## Sledování nanečisto (Duy schválil 23. 12. 2026 3:21)
Výjimka z pravidla z 22. 12. (do paperu jen model, který projde testem). `paper/s43_papir.py`, výsledky `/mnt/project-files/paper/s43_dny.csv`, od seance 23. 12. 2026, tedy první po zamčení pravidel.
Riziko 0,5 % účtu na obchod, náklad 1,95 b. Data Yahoo: na 24., 25. a 30. 11. sedí s burzou na 1,3 b v ceně a na 5 b ve VWAP.

Podmínky dané předem, neměnit:
- **Konec bez dalších variant:** propad 24,2 R od maxima (nejhorší v backtestu), nebo po 50 obchodech celkový výsledek pod nulou.
- **První hodnocení po 100 obchodech** (asi 2 roky). Ani pak to nebude důkaz: i když backtest platí, čeká se t jen asi 1,5.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]] · [[Mapa/Strategie/S43|S43]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/strategie-s43-prereg|Předregistrace S43: upravený model vantxr (NQ, 9:35 podle VWAP, jen…]]
- **Zmiňuje ji:** [[docs/challenge-2026|Kdyby challenge začala v lednu 2026 (Duy 23. 12. 2026 3:33)]] · [[docs/test-s50|S50: nový model na akciích (23. 12. 2026)]] · [[docs/tym-stin|Stín „Tým“: S14f + Twin + S43 na jednom účtu nanečisto (zamčeno 23.…]] · [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]]
<!-- /souvisi -->
