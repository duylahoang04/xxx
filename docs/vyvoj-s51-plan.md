# S51: samostatný model na klidné dny na Nasdaqu, vedle S14f (23. 12. 2026, zapsáno před výpočtem)

Duy 23. 12. 18:25 a 18:26: S14f neměnit, vedle ní nový model, který obchoduje klidné dny, taky na Nasdaqu. S33 (rodina D) to zkusila jen na jiných indexech a s jednoduchým odhadem klidu.

**Zdroj peněz:** v klidu dealeři s kladnou gammou nakupují poklesy a prodávají růsty ([Baltussen a kol. 2021](https://doi.org/10.1016/j.jfineco.2021.04.029)), platí ten, kdo spěchá. Slabina předem: ve dni, který se nakonec rozjede, je model na druhé straně S14f.

**Data:** NQ 1 min, jen do 31. 12. 2018 (zóna IS, viděná). Obchoduje se 2013–2018, poloviny 2013–2015 a 2016–2018. Roky 2019+ se neotevírají.

**Odhad klidu:** číselný výpočet z VD1 (VIX, noční pohyb, průměrný pohyb za 5 a 22 dní, den události), učený vždy jen na předchozích letech. Klidný den = odhad šance na velký den pod vlastním mediánem za 250 předchozích dní. Velký den = |9:30→16:00| ≥ 1 %.

**Pravidla (A = průměrné denní rozpětí za 14 dní; vstup na otevření další minuty, konec 15:55, stop má v téže minutě přednost):**
- R1: v 10:30, když je cena aspoň 0,25 A od otevření, proti pohybu. Cíl otevírací cena, stop 0,25 A.
- R2: v celou a půl od 10:00 do 15:00, když je cena aspoň 0,25 A od průměrné ceny dne, proti pohybu. Cíl průměrná cena při vstupu, stop 0,25 A, vždy jen jedna pozice.
- R3: po 10:30 první zavření minuty mimo rozpětí první hodiny, proti průlomu. Cíl střed rozpětí, stop půl rozpětí za vstupem, jeden obchod denně, vstup do 15:00.

Každé pravidlo ve dvou verzích: jen klidné dny, a pro kontrolu všechny dny. **6 pokusů do N.** Náklad jako S14f (0,975 bodu na stranu v dnešních bp).

**Postoupí, když** ve verzi „klidné dny“: 1) čistý Sharpe > 0,5 v obou polovinách; 2) je lepší než stejné pravidlo ve všech dnech; 3) společný účet s S14f (model na polovičním riziku) má Sharpe aspoň o 0,1 vyšší než S14f; 4) korelace s S14f ≤ 0,2.
Potom teprve předregistrace a jeden test na 2019+. Když nic, končí to bez dalších variant.

**Jen popis, ne pokus:** strop s dokonalou znalostí klidného dne (podvod s budoucností) a s odhadem uměle zlepšeným na AUC 0,7 / 0,8 / 0,9. Řekne, jak dobrý by bot musel být.

**Předpověď (ODHAD):** neprojde nic, čistý Sharpe −0,5 až 0,2; s dokonalou znalostí klidu výrazně kladný.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S51|S51]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje ji:** [[docs/test-s51|S51: model na klidné dny na Nasdaqu vedle S14f. Neprošlo nic (23.…]]
<!-- /souvisi -->
