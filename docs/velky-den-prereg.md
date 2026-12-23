# VD1 „Bude dnes velký den?“: předregistrace (23. 12. 2026, zapsáno před testem)

Duy 23. 12. 2026 schválil kartou „Ano, historie i dopředu“. Je to test **předpovědi**, ne strategie: žádné obchody, žádný výnos, do N nepřibývá nic.

**Otázka:** 1) Pozná číselný výpočet před otevřením velký den líp než samotný VIX? 2) Přidá k němu AI, která čte zprávy, něco navíc?

- **Velký den:** Nasdaq (NQ) se mezi 9:30 a 16:00 New York pohne aspoň o 1 % kterýmkoli směrem. Zkrácené dny se vynechají.
- **Známé v 9:20:** VIX z předchozího dne, noční pohyb, velikost pohybu minulých 1/5/22 dnů, kalendář CPI/NFP/FOMC, titulky z GDELT s razítkem 8:15–9:15.
- **Proč nejde podvádět:** AI je Qwen3-30B-A3B (Alibaba, váhy zveřejněné 28. 4. 2025, zmenšená verze Q3_K_S od unsloth, sha256 e0019fd897448d81…). Dny od června 2025 v tréninku mít nemohla.
  Dny 8/2024–5/2025 slouží jen k nastavení její váhy a může si je zčásti pamatovat. To by jí váhu nafouklo a v testu spíš uškodilo.
- **Číselný model:** logistická regrese na ln VIX, |noc|, ln průměru pohybu 5 a 22 dnů a příznaku CPI/NFP/FOMC. Naučená na 2012–5/2025, pak se nemění. Soupeř: totéž jen s ln VIX.
- **AI navíc:** logit p = logit(číselný) + c · (to, co AI říká jinak než číselný model). Jediné číslo c se odhadne na 8/2024–5/2025. AI odpovídá jednou, bez náhody.
- **Test:** 1. 6. 2025–30. 11. 2026, jedno spuštění. Dny bez zpráv (výpadek GDELT 16. 6.–1. 7. 2025) se vynechají u všech modelů. Skóre: ln pravděpodobnosti skutečného výsledku.

**Laťka A, číselný model proti samotnému VIX:** zlepšení s Newey-West t ≥ 2 (5 zpoždění) a kladné v obou polovinách testu.
**Laťka B, AI navíc proti číselnému modelu:** zlepšení s t ≥ 2, kladné v obou polovinách a AI sama řadí dny aspoň tak dobře jako VIX (AUC).

**Meze předem:**
- Data Nasdaqu z testu už projekt zná, ale tuto otázku na nich nikdo neladil.
- Neúspěch B neříká nic o dnešní silnější AI, jen o téhle.
- Úspěch není zisk. Dřívější diagnostika (`docs/test-kronos-volatilita.md`): ani dokonalá předpověď výkyvů nezvedla Sharpe S14f průkazně (1,21 proti 1,06), šanci na FTMO do roka zvedla z 56,5 na 68,5 %.
  Použití ve velikosti pozice by potřebovalo další předregistraci.
- Před zámkem jsem zkoušel jen květen 2024 (tvar odpovědi, rychlost, výběr mezi 8B a 30B podle rychlosti). Výsledky testovacích dnů jsem neviděl.
