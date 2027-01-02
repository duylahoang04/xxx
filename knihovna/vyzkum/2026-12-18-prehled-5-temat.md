# Přehled rešerše 5 témat (18. 12. 2026, 5 agentů quant-researcher, sonnet)

Hloubka u všech: **jen abstrakty z OpenAlex/arXiv a shrnutí z vyhledávače, 0 celých studií**. Cloud blokuje NBER, NY Fed,
RePEc, FTMO a univerzitní weby. Nic z toho není otestované.

| # | Téma | Verdikt | Nejlepší stopa | První levný výpočet | Soubor |
|---|---|---|---|---|---|
| 1 | Portfolio slabých výhod | Pomůže jen při velmi nízké korelaci: 4× Sharpe 0,4 při ρ=0,1 → ~0,70; strop při ρ=0,3 je ~0,73 (vzorec, ODHAD) | Asness/Moskowitz/Pedersen 2013 (trend+carry+value); měnové styly po zveřejnění OOS +0,39 → −0,32 | Korelační matice výnosů S6/S9/kalendář/návrat, váhy 1/N | t1-portfolio-vyhod.md |
| 2 | Kalendářní toky | Nejzajímavější nová stopa | NBER w33554 (2025): po převážení penzijních fondů akcie další den ~−17 bp (≈ 8× náklad NQ) | Výnos NQ den po silném měsíci/čtvrtletí akcií vs. dluhopisů, 2010–19 vs. 2020–26 | t2-kalendarni-toky.md |
| 3 | Velikost pozice | Výhodu nevytvoří, jen mění šanci projít; povinná ochranná vrstva | Harvey et al. 2018 (cílení volatility zmenšuje extrémní ztráty) | Simulace šance projít dvou kroků FTMO: konstantní riziko vs. cílení vol vs. žebřík | t3-velikost-pozice.md |
| 4 | Rizikové prémie | Samostatně Sharpe 1 nedá; FX carry jen jako filtr k trendu | Pricing Currency Risks (J. Finance 2022) | Duy zjistí swapy G10 v MT5 (Specifikace symbolu) | t4-rizikove-premie.md |
| 5 | Návrat po propadu | Doloženo hlavně u jednotlivých akcií, u indexu slabé | Nagel 2012 (nepřečteno, blokováno) | Event-study NQ: výnos 1/3/5 dní po dni ≤ −2σ, počet epizod | t5-navrat-po-propadu.md |

Poznámka z rešerše: `config/ftmo.yaml` v repu neexistuje; pravidla FTMO (denní limit 5 % vs. nově 3 %) ověřit na oficiální stránce.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje ji:** [[docs/rychle-kontroly-nq|4 hrubé kontroly na NQ (18. 12. 2026)]]
<!-- /souvisi -->
