# VD2 „S14f s odhady bota“: předregistrace (23. 12. 2026, zapsáno dřív, než starší AI dopočítala testovací dny)

Duy 23. 12. 2026 v 17:11: chce vidět, „jak by reagovala naše strategie s tím botem na starších datech“. Doplněk k VD1, jehož laťka (`docs/velky-den-prereg.md`) se nemění.

- **Základ:** S14f beze změny, náklad 0,975 bodu na stranu jako v paperu.
- **Zásah bota:** když je jeho šance na velký den nižší než medián jeho vlastních odhadů za předchozích 60 dnů, obchoduje se poloviční velikost. Jinak plná. Směr, vstupy a výstupy se nemění.
- **Kdo rozhoduje:** a) starší AI z VD1 (hlavní), b) číselný model z VD1 (pro srovnání, jestli je AI potřeba). Dva pokusy, N + 2.
- **Období:** 1. 6. 2025–30. 11. 2026, jedno spuštění. Den bez zpráv nebo bez odpovědi = plná velikost.
- **Ukážu:** Sharpe, součet a největší propad S14f samotné a s botem, po měsících, při stejném kolísání.
- **Laťka:** Sharpe s AI vyšší než bez ní a rozdíl kladný aspoň v 95 % bootstrapů (bloky 20 dnů), a zároveň lepší než 95 % náhodných přeházení stejných zásahů.
- **Zdroj peněz:** žádný nový. S14f vydělává na velkých dnech, bot má jen poznat, kdy riskovat méně. Dřívější diagnostika: ani dokonalá předpověď výkyvů Sharpe průkazně nezvedla.
- **Strop verdiktu:** data už projekt zná, takže nejvýš KANDIDÁT do stínu. Za 18 měsíců se průkazně ukáže jen velký rozdíl; neúspěch tedy znamená „neprokázáno“, ne „bot škodí“.
- **Není to dnešní bot pro Metaculus.** Ten minulost zná z tréninku a zpětný test by byl podvod. Je to stejná role se starším mozkem.
