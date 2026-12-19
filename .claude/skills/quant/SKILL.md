---
name: quant
description: Spustí quant researchera – hledá na internetu studie a disertace k tématu, kriticky je prověří (kdo platí, hrubý zisk vs. náklady, OOS, FTMO) a připraví 1–3 kandidáty pro soud. Použij, když Duy chce nové nápady na strategii nebo „najdi, co by mohlo fungovat na …“.
---
# /quant <téma nebo otázka>

Příklad: `/quant co funguje na zlatě s držením 1–10 dní` nebo `/quant nejnovější disertace o intradenní sezónnosti futures`.

## Postup
1. Když téma chybí, vezmi další bod z `docs/kandidati-strategii.md` nebo se Duye zeptej jednou větou.
2. Spusť agenta `quant-researcher` s tématem. (Když ho relace nevidí, spusť obecného agenta s obsahem
   `.claude/agents/quant-researcher.md` jako zadáním.) Jeden běh = jedno téma, ne hromadný průzkum.
3. Zkontroluj výstup v `knihovna/vyzkum/`: má každé číslo zdroj? Prošel kandidát sítem „hrubý zisk vs. náklady“?
4. Nejlepšího kandidáta pošli na `/soud` (před testem). Teprve po verdiktu předregistrace a test.
5. Duyovi napiš 3 věty: co se našlo, nejlepší kandidát, doporučený další krok. Zapiš do `docs/POSTUP.md`.

## Náklady
1 běh agenta (sonnet) + čtení abstraktů. Celé PDF čti jen u 1–3 finalistů.
