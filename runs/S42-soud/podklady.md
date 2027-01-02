# Podklady pro soud S42 (stejné pro obě strany)
- `docs/strategie-s42-prereg.md` (návrh předregistrace, nezamčený)
- `scripts/test_s42.py` (kód testu, na cizích trzích ještě nikdy neběžel), `scripts/overeni_n17_vantor_nq.py` (první pohled)
- `knihovna/neoverene/REGISTR.md`, oddíl „N17 podruhé“ (co je účet zač, tabulka prvního pohledu)
- `docs/test-s10.md` (průraz otevření NQ, neprošel), `docs/test-sv1-videa.md` (VWAP scalping), `docs/test-s24.md` (S14f na Dow a Russellu), `docs/strategie-s14b-prereg.md` a `docs/test-s14b.md` (ES)
- `docs/strazce-dat.md`, `docs/ftmo-spready.md`, `MOZEK.md` §5.2 a §5.10 (stav projektu)
- Pravidlo Duye 22. 12. 10:37: do paperu jde jen model, který projde backtestem i pokusem o zabití a doplní slabiny S14f.

Otázky, ke kterým se musí vyjádřit obě strany:
1. **Zdroj peněz:** kdo je na druhé straně, proč prodělává a proč nemůže přestat? (odměna za riziko / chyba lidí / nucený účastník)
2. **Má smysl test spustit**, když hlavní čísla na NQ už známe a strážce dat (kritérium 7) skoro jistě řekne ne? Nebo spustit jen slepou část (cizí trhy, kritérium 1)? Nebo nespouštět vůbec?
3. Je kritérium 5 (náklady přepočtené na dnešní poměr) poctivé, když s pevnými náklady známe výsledek −1,25?
4. Chyby v kódu nebo v návrhu, které by výsledek zkreslily.

Test ještě neběžel a nikdo ho nesmí spustit. Zamčený rok 12/2025–11/2026 na ES, YM, RTY a zlatě se neotevírá.
Zkrácený soud: jedno kolo a soudce (jako u S26). Druhé kolo jen když si o něj soudce řekne.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S42|S42]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Stejný soud:** [[runs/S42-soud/1-obhajce|S42-soud: 1-obhajce]] · [[runs/S42-soud/1-zalobce|S42-soud: 1-zalobce]] · [[runs/S42-soud/verdikt|S42-soud: verdikt]]
- **Zmiňuje:** [[docs/strategie-s42-prereg|Předregistrace S42: ranní směr podle VWAP na NQ (pravidlo z účtu…]] · [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]] · [[docs/test-sv1-videa|Test SV1: strategie z videí od Duye (22. 12. 2026) – nic neprošlo,…]] · [[docs/test-s24|Test S24: S14f na Dow (YM) a Russell 2000 (RTY) – NEPROŠLA (21. 12.…]] · [[docs/strategie-s14b-prereg|S14b předregistrace: „pásmo šumu“ na NQ + ES, velikost pro FTMO…]] · [[docs/test-s14b|Test S14b: „pásmo šumu“ NQ + ES, velikost pro FTMO – NEPROŠLA (7 z…]] · [[docs/strazce-dat|Strážce dat (od 21. 12. 2026)]]
<!-- /souvisi -->
