# Pokus zabít S14f na NQ (21. 12. 2026) – diagnostika, žádný výběr varianty (N beze změny)

Skript `scripts/zabij_s14f.py`, čísla `vysledky/zabij_s14f.json`. Data NQ 2010–11/2026, velikost ze studie. Základ: Sharpe 2010–26 0,85, 2019–26 1,31.

| Útok | Výsledek | Přežila? |
|---|---|---|
| Bez 5 / 10 / 20 / 50 nejlepších dní (2010–26) | 0,70 / 0,58 / 0,37 / −0,19 | ano do 20 dní; zisk stojí na velkých dnech |
| Náklady 2× / 3× / 4× (2010–26) | 0,39 / −0,06 / −0,51 | celé období jen do ~2,5× |
| Náklady 2× / 3× (2019–26) | 1,15 / 1,00 | ano (vyšší cena NQ = levnější v bp) |
| Vstup i výstup za **nejhorší cenu minuty** | **−1,40** | **ne** – extrémní mez, ale výhoda na obchod je jen pár bp |
| Zpoždění 1 / 5 min (test S14f) | 1,10 / 0,95 | ano |
| Jen long / jen short | 0,83 / 0,44 | obě strany kladné |
| Sousední nastavení (S14g, 9 kombinací 2013–25) | 0,88–1,12 | ano, není to špička jednoho čísla |
| Krize 2–4/2020 / medvěd 2022 / Q4 2018 / klid 2017 | +1,4 % / +25 % / +20 % / +10 % | ano, v krizích vydělává |
| Záporné roky | 2010 (půl roku), 2013, 2016 | 3 ze 17 |
| MC max. propad za rok (2019–26, plná velikost): medián / 5 % / 1 % | −6,8 / −13,7 / −17,4 % | při FTMO velikosti zhruba ×0,6–0,9 |

## Závěr
S14f se nedá zabít náklady do ~3× (2019+), zpožděním, sousedními parametry ani krizemi. **Slabá místa:** (1) závisí na malém počtu velkých
dní – nesmí se vynechávat dny; (2) **kvalita plnění**: když se plní systematicky za horší cenu (celá minuta proti nám), výhoda zmizí.
→ Na FTMO změřit nejen spread US100, ale i skutečný skluz tržních příkazů v 10:00–15:30 ET; laťka: celkem ≤ ~3× náš model
(≈ 1,1 bodu na stranu včetně spreadu).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje ji:** [[docs/challenge-2026|Kdyby challenge začala v lednu 2026 (Duy 23. 12. 2026 3:33)]] · [[docs/plan-challenge|Plán FTMO challenge se S14f (23. 12. 2026)]] · [[docs/sebereflexe-2026-12-21|Sebereflexe 21. 12. 2026: co děláme špatně a co musíme udělat (Duy…]] · [[runs/S33/podklady|S33: podklady]]
<!-- /souvisi -->
