# Kdyby challenge začala v lednu 2026 (Duy 23. 12. 2026 3:33)

Přehrání už viděných dat, ne nový test: nic se neladilo ani nevybíralo, N zůstává 329. Skript `scripts/challenge_2026.py`, čísla `vysledky/challenge_2026.json`.
Leden–listopad Databento, prosinec Yahoo (do 22. 12.). Pravidla FTMO 2-Step Swing (`docs/ftmo-pravidla-2step-swing.md`), velikosti a brzda před cílem z `docs/pravidla-rizika-s30.md`:
fáze 1 na 1,25 % denní volatility, fáze 2 na 1,00 %, denní stop −2 %, poloviční velikost na posledních 2 % před cílem. Náklady S14f 0,975 bodu na stranu, S43 1,95 bodu na obchod.

## Rok 2026
| | S14f (velikost fáze 1) | S43 (riziko 0,5 % jako v paperu) | S43 (stejně kolísavá jako S14f, riziko 1,64 %) |
|---|---|---|---|
| Výsledek | +19,7 % (běžná velikost paperu +6,75 %) | +10,7 % | +36,5 % |
| Největší propad | −10,9 % | −3,1 % | −9,8 % |
| Sharpe | 1,40 | 1,37 | 1,37 |
| Obchodů | 202 | 74 (27 % ziskových, +0,28 R na obchod) | 74 |
| Součet dní / z toho 5 nejlepších | 23,7 / 26,3 p. b. | 10,4 / 10,0 p. b. | 34,2 / 32,7 p. b. |
| Challenge od 2. 1. | **propadla 30. 1. (−10,9 %)**, druhý pokus od 2. 2.: fáze 1 hotová 8. 5., prošla 3. 8. | do 22. 12. nedokončila fázi 1 (+9,7 %) | prošla 21. 9. na první pokus |

Korelace denních výsledků v roce 2026 je 0,34. Funded účet S14f (běžná velikost paperu, denní stop −1,5 %) by od 4. 8. do 22. 12. vydělal +4,9 % (ODHAD, bez prodlevy na ověření).

## Jak moc je to o štěstí
- **Start v lednu jiných let, první pokus:** S14f prošla ve 4 ze 7 let 2019–2025 (padla 2019, 2020, 2025), s rokem 2026 ve 4 z 8. S43 ve stejné velikosti také 4 ze 7, do konce roku jen 2.
- **Velikost v lednu 2026:** při 0,8× velikosti by S14f leden přežila a 22. 12. by byla ve fázi 2 s +4,4 %.
- **Brzda před cílem:** bez ní by druhý pokus prošel až 16. 10. Rozhodl jediný den (31. 3.).
- **Zisk nese 5 dní.** Bez nich je S14f v mínusu a S43 kolem nuly. Dva z těch dnů (5. 6. a 5. 11.) mají oba modely společné.

## Co jeden rok dokáže říct
- Směrodatná chyba ročního Sharpe je ~1,0. 90% interval (bootstrap bloků 5 dní): S14f −0,4 až 2,5, S43 −0,4 až 2,8. Model bez výhody by takový rok měl v ~9 % případů.
- S předpokladem z `docs/pravidla-rizika-s30.md` (směs Sharpů, 15 % že výhoda není) posune takový rok pravděpodobnost „bez výhody“ z 15 na ~8 % a střední Sharpe z 0,73 na 0,83 (ODHAD). Rozhodnutí to nemění.
- S43 v roce 2026 není čistý důkaz: vantxr ladil své nastavení (stop, cíl, čas) na posledních letech, náš je jen filtr vybraný na 2010–2018.

## Doporučení
1. S43 do challenge ne, dál jen nanečisto (podmínky v `docs/test-s43.md`).
2. S14f zůstává jediný model pro challenge. Rok čekání na papíře o výhodě moc neřekne, papír má ověřit hlavně provedení: skluz a vlastní chyby.
3. Nejdřív 4–6 týdnů FTMO Free Trial se signály S14f. Když je spread se skluzem do 1,1 bodu na stranu (`docs/zabij-s14f.md`), koupit jeden 2-Step 100k s rozpočtem na dva pokusy (~2 × 540 EUR, cena ověřena 21. 12. 2026). Po dvou neúspěších stop.
Koupi rozhoduje Duy.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]]
- **Zmiňuje:** [[docs/ftmo-pravidla-2step-swing|FTMO 2-Step Swing: oficiální pravidla (ověřeno 18. 12. 2026, 22:55…]] · [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[docs/test-s43|Test S43: upravený model vantxr (jen silné dny) – NEPROŠLA, 3 z 5…]] · [[docs/zabij-s14f|Pokus zabít S14f na NQ (21. 12. 2026) – diagnostika, žádný výběr…]]
<!-- /souvisi -->
