---
tags: [agenti]
---
# Skilly pro agenty

Tři nástroje z [QuantSkills](https://github.com/quantskills/quantskills), přidané 1. 1. 2027. Do agentů zatím nejsou zapojené. Zpět na [[agenti/Agenti - návod|návod k agentům]].

- [[agenti/skilly/kontrola-dat/SKILL|Kontrola dat]]: najde výpadky, duplicity a nemožné svíčky v minutových cenách. Pro agenta Data.
- [[agenti/skilly/test-preuceni/SKILL|Test přeučení]]: spočítá, jestli dobrý backtest není jen štěstí z mnoha pokusů. Při výběru mezi variantami, např. u [[Mapa/Strategie/S14f|S14f]].
- [[agenti/skilly/skutecne-naklady/SKILL|Skutečné náklady]]: změří skluz a spread z obchodů. Až budou obchody z MT5, pro Dohled.

Kontrole dat stačí samotný Python. Test přeučení potřebuje navíc `numpy`, `scipy` a `pandas`, skutečné náklady `numpy` a `pandas`.
