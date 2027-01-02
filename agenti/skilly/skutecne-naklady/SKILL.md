---
name: skutecne-naklady
description: "Změří skutečný skluz, spread a náklady z provedených obchodů. Použij pro Dohled, až budou obchody z MT5, a k ověření nákladu, se kterým počítá strategie."
license: GPL-3.0
---

# Skutečné náklady obchodů

Spuštění, potřebuje `pandas` a `numpy`:

    python scripts/calibrate_costs.py --executions obchody.csv --quotes kotace.csv --commission-bps 0 --output-dir vystup

- `obchody.csv`: `timestamp,symbol,side,quantity,price` (`side` = `buy`/`sell`).
- `kotace.csv`: `timestamp,symbol,bid,ask`. Náhradou jde `--bars` s `timestamp,symbol,close,volume`.
- Časy musí být v UTC. MT5 exportuje čas serveru, nejdřív ho převeď.

Pozor:
- Obchody nanečisto mají skluz předem dosazený, měřit na nich skluz nemá smysl.
- Výsledek je v bps z ceny. Body = bps × cena / 10000, teprve pak porovnej s `naklad_bodu` (náklad na jednu stranu).
- Skluz se měří od středu spreadu, takže polovinu spreadu už obsahuje. Nepřičítej ji znovu.
- Dopad na trh (`impact_*`) u CFD nepoužívej, objem v MT5 není objem trhu.

Původ: https://github.com/quantskills/skill-transaction-cost-calibration (commit c443a18, licence GPL-3.0). Upraveno 2027-01-01: nový český SKILL.md, vynechané testy a napojení na PandaData, skripty beze změny.
