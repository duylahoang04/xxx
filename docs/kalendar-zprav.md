# Kalendář zpráv USA 2010–2026 (bod 3 plánu, 21. 12. 2026)

Soubor `config/kalendar_historie.csv` (sloupce datum, typ, cas_ny), skript `scripts/kalendar_zprav.py` (běh ~1 min, zdarma).

| Typ | Počet | Zdroj | Čas (NY) |
|---|---|---|---|
| FOMC (rozhodnutí + mimořádná prohlášení 3/2020) | 8–9 ročně | federalreserve.gov (odkazy na prohlášení) | 14:00 (před 2013 ODHAD) |
| FED_jine (swapy, repo, rámec politiky) | 5 | federalreserve.gov, ověřeno podle titulků | – |
| CPI | 12 ročně (2025: 11, výpadek kvůli zastavení vlády USA) | ALFRED, řada CPIAUCNS (data vintage = den zveřejnění) | 08:30 |
| NFP | 12 ročně (2025: 11) | ALFRED, řada PAYEMS | 08:30 |

- bls.gov automatický přístup blokuje („Access Denied“), proto ALFRED (St. Louis Fed), který ukládá každé zveřejnění s datem.
- Opravné vintage do 5 dnů po předchozím jsou vynechány (např. NFP 2020-05-11).
- Budoucí termíny (2027) pro živého bota jsou ve větvi zpravodajského bota (PR 2, `config/kalendar_udalosti.yaml`).

**Záměrně jsme se zatím NEPODÍVALI, jak S14 vydělává ve dny zpráv.** Podle `docs/jak-backtest-lze.md` (body 3 a 10) by každý pohled
před předregistrací byl skrytý pokus. Použití: S14c předregistrace (velikost / filtr ve dny FOMC, CPI, NFP) → soud → test.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
- **Zmiňuje:** [[docs/jak-backtest-lze|Jak backtest lže: kontrolní seznam před každým testem]]
- **Zmiňuje ji:** [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[runs/S14c-soud/podklady|S14c-soud: podklady]]
<!-- /souvisi -->
