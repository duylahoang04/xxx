---
name: test-preuceni
description: "Spočítá, jestli je výsledek backtestu jen štěstí z mnoha pokusů: PBO, Deflated Sharpe, srážka Sharpe. Použij, když se vybírá nejlepší z více variant (S14 až S14g)."
license: GPL-3.0
---

# Test přeučení

Spuštění, potřebuje `numpy`, `scipy` a `pandas`:

    python scripts/overfit_report.py --returns vybrana.csv --trials vsechny.csv --n-trials 200 --out report.json

- `vybrana.csv`: jeden sloupec `returns`, denní výnosy vybrané strategie.
- `vsechny.csv`: denní výnosy všech zkoušených variant, jeden sloupec na variantu, stejné dny, bez sloupce s datem.
- `--n-trials`: poctivý počet všech pokusů včetně zahozených. Nižší číslo výsledek falešně zlepší.

Pozor:
- PBO má smysl zhruba od 10 variant. Bez `--trials` se nepočítá a Deflated Sharpe je mírnější.
- PBO pod 0,5 samo nestačí. Na zkušebním šumu vyšlo 0,34 a chybu odhalil až Deflated Sharpe.
- Skill `quant-formulas-trading` umí Deflated Sharpe také, PBO ne.

Původ: https://github.com/quantskills/skill-backtest-overfit (commit c6c0162, licence GPL-3.0). Upraveno 2027-01-01: nový český SKILL.md, vynechané testy a napojení na PandaData, skripty beze změny.
