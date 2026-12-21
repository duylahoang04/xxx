# Risk management projektu (21. 12. 2026, návrh v1)

Duy 21. 12. 1:17: „vůbec nemáme při analýze risk management, to je brutálně důležité pro škálování portfolia“.
Co máme dosud: velikost podle volatility (páka min(4, 2 %/σ), Moreira & Muir 2017), FTMO Monte Carlo s denním limitem 3 % a max. ztrátou 10 %.
Co chybí: pevné pojistky během dne, pravidla při propadu, rozpočet rizika mezi strategiemi, pravidla škálování a vypínač při odchylce od backtestu.
Hodnoty níže jsou **ODHAD k ověření testem** (každá změna velikosti = pokus do N, viz `docs/jak-backtest-lze.md`).

## 5 úrovní
| Úroveň | Pravidlo | Proč / zdroj |
|---|---|---|
| 1. Obchod | Expozice max. 4× (NQ notional / účet), max. ztráta obchodu ~nejhorší historický obchod (S14 OOS −511 bp na NQ × expozice) | Strop páky ze studie Zarattini 2024; nejhorší obchod z `vysledky/s14d_vysledky.json` |
| 2. Den | **Vypínač −2 %** účtu za den (včetně otevřené ztráty): zavřít vše, do konce dne nic | FTMO limit 3 % (`docs/ftmo-pravidla-2step-swing.md`); nejhorší den A2 −2,87 % je jen 0,13 % od limitu → nutná rezerva |
| 3. Propad účtu | Žebříček: od −2 % od maxima expozice −20 %, od −4 % −40 %, od −6 % stop a pauza do rozboru | Talyxion (MOZEK §5.1, `knihovna/karticky/`); FTMO max. ztráta 10 % statická |
| 4. Portfolio | Každá strategie stejný díl rizika; celková cílová denní vol 0,40 %; korelace > 0,7 = počítat jako jedna strategie (NQ/ES 0,92 v S14b) | Rozpočet rizika (skill bet-sizing), S14b měření korelace |
| 5. Model | Vypínač odchylky: po ≥ 100 živých/paper obchodech, když průměr čistě bp/obchod < backtest − 2 SE, strategie se zastaví a jde k soudu | Srovnání v `paper/s14_papir.py`; backtest 4,4 bp/obchod |

## Škálování (víc peněz / víc účtů)
1. Paper trading ≥ 100 obchodů (S14 ~1 obchod denně → ~5 měsíců) bez spuštění vypínače odchylky.
2. FTMO Free Trial s pravidly 1–3, změřený spread US100.
3. Jeden challenge. Další účet až po projití a 3 měsících bez porušení úrovně 2–3.
4. Velikost nikdy podle plného Kelly: Kelly je horní mez, při bariéře prop účtu menší sázka (MOZEK §5.5b, kap. 10). U S14 velikost určuje FTMO MC (cíl denní vol 0,40 %).
5. Víc účtů u stejné firmy se stejnou strategií = **stejné riziko vícekrát** (korelace 1). Škálovat přes nekorelované strategie, ne přes kopie.

## Další krok
Pravidla 2 a 3 přidat do paper tradingu (stínově) a jednou je otestovat jako překryv na S14/A2 s předregistrací (předpověď: nižší FTMO
pravděpodobnost projití za rok, ale méně porušení; rozhoduje počet porušení limitu 3 % a max. propad).
