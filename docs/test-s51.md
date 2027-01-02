# S51: model na klidné dny na Nasdaqu vedle S14f. Neprošlo nic (23. 12. 2026)

Plán zamčený před výpočtem: `docs/vyvoj-s51-plan.md` (commit c3dc29c). Skript `scripts/s51_klidne_dny.py`, čísla `vysledky/s51.json`. Jen roky 2013–2018 (1 422 dní), 2019+ neotevřeno. 6 pokusů, N 533 (v této větvi).

Odhad klidu je slušný (AUC 0,71): z předpovězených klidných dní se jich do velkého pohybu rozjelo 9 %, z ostatních 28 %.

| Pravidlo, jen předpovězené klidné dny | Sharpe hrubě | čistě | 2013–15 / 2016–18 | korelace s S14f | S14f 1,07 → spolu |
|---|---|---|---|---|---|
| R1 v 10:30 proti pohybu zpět k otevření | 0,55 | 0,36 | 0,68 / −0,01 | −0,21 | 1,22 |
| R2 návrat k průměrné ceně dne | −0,55 | −0,92 | −0,86 / −0,98 | −0,45 | 0,68 |
| R3 proti průlomu první hodiny | 0,40 | 0,08 | −0,48 / 0,70 | −0,23 | 1,10 |

Bez filtru klidu (všechny dny): 0,11 / −1,72 / −0,10. Filtr tedy pomáhá všem třem, ale nestačí.

**Jak dobrý by odhad musel být (popis, umělý odhad, čistý Sharpe R1 / R2 / R3):** AUC 0,8: 0,92 / 0,46 / 1,01. AUC 0,9: 1,18 / 1,09 / 1,39. Dokonalá znalost: 1,65 / 1,97 / 2,07, spolu s S14f 1,8–2,0. Umělý odhad s AUC 0,7 dal 0,65 / −0,15 / 0,65, tedy víc než skutečný odhad se stejným AUC. Tyhle stropy jsou proto spíš optimistické.

**Zjištění navíc:** S14f v předpovězených klidných dnech neprodělává (+4,1 bp za den, jinde +9,8 bp). Prodělává ve dnech, které se klidné teprve ukázaly.

## Závěr
- R1 splnilo společný účet i korelaci, ale ne obě poloviny (2016–18 nula). Sharpe 0,36 za 5,6 roku je t ≈ 0,9, od náhody se neliší. Nepostupuje, žádné další varianty.
- Tvar je správný a rozhoduje odhad dne. Znovu otevřít jen tehdy, když VD1 ukáže, že AI pozná velký den výrazně líp než čísla (AUC kolem 0,8). Pak nová předregistrace jen s R1.

## Chyby cestou
- První běh četl u S14f sloupec s nákladem v pevných bodech, který roky před 2020 přehnaně trestá (vyšlo −0,25 místo 1,07). Opraveno na náklad v bp, stejný jako u S51. Pravidel S51 se to netýká.
- Náklad byl v prvním zápisu kódu započtený dvakrát, opraveno před prvním výsledkem.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S51|S51]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje:** [[docs/vyvoj-s51-plan|S51: samostatný model na klidné dny na Nasdaqu, vedle S14f (23. 12.…]]
<!-- /souvisi -->
