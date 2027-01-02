# Simulace S14f podle pravidel futures prop firem – plán (22. 12. 2026, napsáno před výpočtem)

**Otázka:** vyplatí se S14f (a S32) obchodovat na futures prop účtu místo FTMO 2-Step 100k? Nejde o novou strategii, signály se nemění, počet pokusů N neroste.

**Podle čeho porovnám (stejně pro všechny účty):** 12 a 24 měsíců, nejvýš jeden účet najednou. Když účet padne, koupí se nový pokus (ne v posledních 63 obchodních dnech).
1. šance dostat aspoň jednu výplatu do 12 měsíců,
2. čistý výsledek v USD = výplaty po dělení − poplatky (průměr, medián, podíl cest v mínusu),
3. totéž „bez výhody“ (Sharpe 0), aby bylo vidět, co dělá štěstí a pravidla účtu.

**Výhoda strategie:** hlavní případ = Sharpe 0,86 při nákladech FTMO (S14f po zveřejnění studie), S32 0,925. Na futures zůstává stejný hrubý zisk, mění se jen náklady. Vedle toho „jak naměřeno“ (12/2010–11/2026).

**Náklady na stranu (body NQ):** poplatek z webu firmy + půl spreadu 0,25 (ODHAD: 2 ticky) + skluz 0,25 (ODHAD, stejný jako u FTMO).
MNQ Topstep 0,305 + 0,5 = 0,805; Lucid 0,25 + 0,5 = 0,75; FTMO Futures poplatek neuveden → jako Topstep. Levně: polovina spreadu i skluzu. Draze: dvojnásobek. FTMO CFD 0,975.

**Velikost (pevně, převod dnešních pravidel rizika, limit ztráty = 100 %):** zkouška 12,5 % limitu ztráty denní volatility, půlka, když do cíle zbývá ≤ 20 %; funded 7,5 %, půlka, když do dna zbývá pod 50 %;
vlastní denní stop 20 % limitu. Celé kontrakty MNQ, nejméně 1. Výplata, když je zůstatek ≥ 1× limit ztráty. Citlivost: velikost ×0,5/×2/×3, výplata od 0,5×/2×.

**Co by znamenalo „ano, futures“:** čistý výsledek na jeden účet i na nejvyšší povolený počet účtů vyšší než u FTMO 2-Step, a to i při drahých nákladech.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje ji:** [[docs/sim-futures-prop|S14f na futures prop účtech vs. FTMO 2-Step 100k (22. 12. 2026)]]
<!-- /souvisi -->
