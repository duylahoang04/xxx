# S14f předregistrace: S14 s opravenou logikou vstupu podle studie (21. 12. 2026)

Zamčeno commitem PŘED spuštěním plného testu. Důvod: audit `docs/audit-s14-vs-studie.md` (chyba vstupu pod VWAP a znovuvstupu).
Duy 21. 12. 10:10: „chci opravenou verzi S14“.

## Kdo je na druhé straně
Beze změny proti S14: nucení účastníci (dealeři se zápornou gamma a hedging pákových ETF zesilují pohyb dne;
Baltussen a kol. 2021). Typ: nucený účastník. Studie je zveřejněná od 2024 → počítat se slábnutím.

## Jediná změna proti S14 (`docs/strategie-s14-prereg.md`)
V každé kontrole (10:00, 10:30, …, 15:30) se spočte **cílová pozice**:
long, když cena > max(UB, VWAP); short, když cena < min(LB, VWAP); jinak bez pozice.
Když se cíl liší od současné pozice, současná se zavře a cílová otevře (open další minuty). Když je stejný, nic se neděje.
Zdroj: Zarattini, Aziz, Barbon 2024, s. 9 a 13 (stop = max(UB, VWAP), „pozice se zavře, jakmile cena protne pásmo nebo VWAP“);
vstup jen nad stopem je náš výklad (ODHAD), vstup pod vlastním stopem je vnitřně rozporný.
Žádný nový parametr. Data, období, náklady, velikost, zátěže a 8 kritérií **beze změny** jako S14.

## Pokusy
N = 121 (projekt 120 + tato oprava). Holdout 2025-12+ zůstává zamčený. Na IS/OOS jsme už viděli diagnostiku (OOS 1,33) – to je přiznáno, proto se nic dalšího neladí.
