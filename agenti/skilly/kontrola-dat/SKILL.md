---
name: kontrola-dat
description: "Zkontroluje minutové ceny: výpadky, duplicity, přeházené časy a nemožné svíčky. Použij pro Agenta 1 (data) a před každým testem na nových cenách."
license: GPL-3.0
---

# Kontrola minutových cen

Spuštění, stačí samotný Python:

    python scripts/audit_bars.py --input ceny.csv --out kontrola.json --expected-seconds 60

CSV potřebuje sloupce `symbol, trading_date, session, timestamp, open, high, low, close, volume`. Soubory agenta z `agenti/data` mají jen `cas,o,h,l,c,v`, proto je nejdřív převeď do nového souboru: `timestamp` = den + čas (ISO), `session` = např. `US`. Původní data neměň.

Výsledek `status`: `pass`, `fail`, nebo `insufficient-evidence` (chybí sloupce nebo jsou neplatná čísla, kontrola neproběhla).

Pozor:
- Mezera je podezření, ne důkaz chyby. Ověř svátky a zkrácené dny.
- Chybějící začátek nebo konec seance a celý chybějící den skript nepozná. Spočítej minuty: celý den 9:30–16:00 má 390.

Původ: https://github.com/quantskills/skill-intraday-data-quality-auditor (commit b9f6334, licence GPL-3.0). Upraveno 2027-01-01: nový český SKILL.md, vynechané testy a napojení na PandaData, skripty beze změny.
