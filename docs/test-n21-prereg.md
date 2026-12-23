# N21: předregistrace testu „průlom prvních 30 minut“ (23. 12. 2026, před otevřením dalších let)

Zadání Duy 23. 12. 2026 16:02: ověřit strategii z [reelu @thatonequant](https://www.instagram.com/reel/DhQUxx6ho3T/) (22. 12. 2026).
Kód `scripts/test_n21.py`. Data NQ 1 min 2010–11/2026 (Databento, viděná), bez 4 pátků ročně, kdy se střídá kontrakt (v našich datech chybí).

## Pravidla (z obrazu, přesně)
- Nasdaq futures, 1 kontrakt, nejvýš jeden obchod denně, jen 9:30–16:00 NY.
- Rozpětí prvních 30 minut. Nákup o 1 tick nad maximem, prodej o 1 tick pod minimem, platí první průraz.
- Stop 2× šířka rozpětí od vstupu, cíl 2,5× stop, konec 14:30 NY, obě strany. Náklady autora 14,50 USD na obchod.
- Vybráno ze 100 000 verzí na letech 2023–24. Autor sám ukazuje, že na 2025–26 selhala.

**Kontrola kódu hotová (jen 2023–24):** náš zisk vítěze 143 687 USD proti 154 186, 485 obchodů proti 493, úspěšnost 54,6 proti 55,0 %. Chybí nám přesně 8 dnů výměny kontraktu. Ukázkový obchod z 10. 11. 2023 sedí na tick.

## Co se testuje
Jen vítěz, jedna verze, N +1. Roky, na kterých ji autor nevybíral: 6/2010–2022 (neukazuje je vůbec) a 2025–11/2026.
Výsledek v R (stejné riziko na obchod), v jedné minutě má přednost stop, konec na otevření minuty 14:30. Náklady FTMO 0,78 bp z ceny na obchod (1,95 bodu při 25 000).
Zdroj peněz: stejný jako S14f (opožděné reakce a zajišťování ve dnech, kdy se Nasdaq rozjede jedním směrem). Podobný průlom S10 neprošel.

## Laťka (zamčeno), projde jen při 5 z 5
1. 6/2010–2022: Sharpe ≥ 0,5.
2. 2025–11/2026: Sharpe ≥ 0,5 a s dvojnásobnými náklady ≥ 0,3.
3. Přidá k S14f (půl na půl, stejná volatilita) aspoň 0,10 v obou obdobích a p < 0,10 za celek bez 2023–24 (bloky 20 dnů).
4. Okolí (rozpětí 25–35, cíl 2–3, stop 1,8–2,0, konec 13:30–16:00): střední Sharpe ≥ 0,5 v 2010–2022 a ≥ 0,3 v 2025–26.
5. Strážce dat: deflated Sharpe ≥ 0,95 na 2019–11/2025 bez 2023–24.

## Jen popis, nerozhoduje
Pořadí vítěze mezi 100 000 verzemi v každém období, podíl ziskových verzí, zopakování jeho dvou testů náhody (PBO, White), šance na FTMO do roka.
Kdyby se z mřížky cokoli dál bralo, přičíst k N všech 100 000 verzí.
