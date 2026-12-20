# S14b předregistrace: „pásmo šumu“ na NQ + ES, velikost pro FTMO (20. 12. 2026)

Soud proběhl (`runs/S14b-soud/`, 1 kolo + soudce kvůli úspoře tokenů), 7 povinných úprav zapracováno níže. Zamčeno commitem **před** spuštěním. Potom se pravidla ani kritéria nemění.
Navazuje na S14 (`docs/test-s14.md`): OOS 2019–11/2025 Sharpe 1,21, splněno 6 z 8, chyběly DSR a FTMO.

## Co je stejné jako v S14 (beze změny jediného čísla)
Pravidla vstupu a výstupu, σ ze 14 dnů, hranice max/min(open, včerejší close) × (1 ± σ_t), rozhodnutí 10:00–15:30 po 30 min,
výstup pod/nad max(UB, VWAP) / min(LB, VWAP), vše zavřít v 16:00, páka podle studie min(4, 2 % / σ_d), náklady 1,5 ticku/stranu,
zátěže 2× náklady a CFD +3 ticky, dny rolování a dny s < 380 minutami vynechány. Kód S14 (`scripts/test_s14_noise_area.py`)
se použije jako funkce. Mění se jen trh (přidán ES) a velikost pro FTMO.

## Co je nové
1. **ES (S&P 500 futures) jako druhý trh.** Na ES jsme tuto strategii nikdy nespustili. Data: Databento GLBX.MDP3 `ES.v.0`
   ohlcv-1m 2010-06..2026-11 (rolování podle objemu, takže oba kontrakty obchodují, bez chyby `.c.0`). Tick ES 0,25 b.
   Holdout 12/2025–11/2026 se **před jakoukoli analýzou oddělí do samostatného souboru** a ten se nečte.
   Rolování ES (úprava 5): žádná zpětná úprava cen. Den se vynechá, když se kontrakt změní během dne nebo proti předchozímu dni;
   denní výnosy pro σ_d a „včerejší close“ se berou jen z dvojic dnů se stejným kontraktem (jinak se výnos vynechá).
   **Korelace NQ/ES** (úprava 1, změřeno před zamčením na denních výnosech RTH 15:00 ES 1h vs NQ 15:59, IS 2010–2018): **0,92**.
   ES proto není nezávislý trh, je to hlavně kontrola dat a nákladů, ne druhý nezávislý důkaz.
2. **Portfolio NQ + ES**, každý trh polovina rizika: denní výnos = 0,5 × NQ + 0,5 × ES (dny, kdy obchoduje jen jeden, mají jeho polovinu).
3. **Velikost pro FTMO 2-Step Swing (nová pravidla od 17. 12. 2026):** cíl 10 %, pak 6 %, denní ztráta 3 % počátečního účtu
   od stavu na začátku dne (vnitrodenní minimum), max. ztráta 10 % statická, min. 4 obchodní dny, bez časového limitu.
   Pravidla: https://ftmo.com/en/trading-objectives/ (přečteno 17. 12. 2026, `strategie/nasdaq-prop-a-data.md`); zda se týkají ČR, neověřeno.
   Spread a swap FTMO US100/US500 neověřeny (ODHAD = zátěž CFD +3 ticky na výstupu). Swing: přes noc nedržíme, swap nevzniká.
   Měřítko k = jedno číslo, které na **IS 2010–2018** dá denní volatilitu portfolia 0,40 % (≈ 6,3 % ročně). Zdůvodnění:
   `scripts/challenge_matematika.py` dává bez časového limitu optimum 5–7,5 % ročně; 0,40 % denně = denní limit 3 % je ~7,5σ.
   k se počítá jen z IS, na OOS se nesahá. Páka po škálování max. 4× na trh. Předem dané pásmo (úprava 6):
   skutečná denní vol portfolia na OOS musí být 0,30–0,50 %, jinak kritérium 8 NEPROŠLO (velikost není přenositelná).
4. **Nezávislá kontrola kódu** (agent Auditor) před zveřejněním výsledků: look-ahead, náklady, VWAP, časy, rolování ES.

## Období
IS 2010-06..2018-12 (jen popis + výpočet k), **OOS 2019-01..2025-11 (rozhoduje)**, holdout 2025-12..2026-11 zamčený,
otevře se jen když projdou všechna kritéria. Poloviny OOS: 2019-01..2022-06 a 2022-07..2025-11.

## Zdroj peněz (kdo je na druhé straně)
- **Nucení účastníci:** dealeři opcí v záporné gammě a pákové/inverzní ETF musí na konci dne nakupovat po růstu a prodávat po poklesu
  (Baltussen a kol. 2021, karta `knihovna/karticky/baltussen-2021.md`: intradenní momentum na 62 futures, silnější při záporné gammě,
  NQ R² OOS 3,76 %). Rebalancují podle pravidla, ne podle ceny, takže nemohou přestat.
- **Pomalá reakce na informaci** během dne (Gao a kol. 2018, karta `v2H`).
- **Proti:** efekt je zveřejněný (2018, 2021, 2024) a hrubý zisk je jen ~5 bp/obchod; S14 měla slabé IS 2010–18 (Sharpe 0,25),
  takže může jít o režim. Proto ES jako nezávislá kontrola a holdout.

## Kritéria (všechna, jinak NEPROŠLA a nic se nepřelaďuje)
1. ES OOS čistý Sharpe ≥ 0,7 a t ≥ 2.
2. Portfolio OOS čistý Sharpe ≥ 1,0 a t ≥ 2,5. **Pozor (úprava 2):** kritérium 7 je přísnější a rozhoduje: DSR 0,95 při N = 112 odpovídá
   Sharpe ≈ **1,60** (laťka náhody 0,98; výpočet T = 1 740 dnů, šikmost 0, špičatost 3).
3. Portfolio OOS při 2× nákladech > 0 a se zátěží CFD > 0.
4. Obě poloviny OOS > 0 pro portfolio i pro ES.
5. Zpoždění vstupu 1 a 5 minut: portfolio OOS > 0.
6. Permutace směru obchodů (10 000×) na OOS portfolia: p < 0,05.
7. DSR portfolia ≥ 0,95 při N = 112 (metoda S14, rozptyl Sharpe 1/T = ODHAD). Pro informaci N = 150 (laťka Sharpe ≈ 1,64).
   Rozptyl ze skutečných pokusů projektu nelze spočítat jednotně (pokusy jsou různé trhy a frekvence), proto přísnější N = 150 jako druhé číslo.
8. FTMO MC (100 000 cest, bloky 20 dnů z OOS portfolia, velikost podle „Co je nové“ bod 3): bez časového limitu (strop 2 520 dnů)
   úspěšnost ≥ 60 % a ≥ 20 p. b. nad strategií bez výhody (aktivní dny posunuté o −průměr) **a** OOS denní vol v pásmu 0,30–0,50 %.
   Informativně: okna 126 a 252 dnů a MC s polovičním průměrem (práh ≥ 30 %).
9. **Mechanismus (úprava 3), předpověď předem,** na OOS portfolia, vše musí platit:
   a) průměrný čistý zisk obchodů otevřených 14:00–15:30 ≥ obchodů otevřených 10:00–11:30 (zajišťovací tok je nejsilnější ke konci dne);
   b) long i short obchody mají každý zvlášť čistý průměr > 0 (nejde jen o růst trhu);
   c) obchody ve dnech s |výnos od včerejšího close do vstupu| v horní třetině mají vyšší průměr než v dolní třetině.
   Dny expirace opcí (3. pátek) pro informaci.
10. **Ne štěstí pár dnů, ne jen long (úprava 4):** portfolio OOS Sharpe > 0 i bez 10 nejlepších dnů, a vyšší než intradenní long-only
   (long open 9:31 → close 15:59 každý den, stejná velikost).
11. Audit kódu nenajde chybu, která mění verdikt (po opravě se vše přepočítá a kritéria 1–10 platí na opravených číslech).
12. Vše 1–4 se navíc hlásí zvlášť pro 06/2024–11/2025 (po zveřejnění studie), pro informaci.

Holdout: když projde 1–9, otevře se jednou a musí mít portfolio Sharpe > 0 a FTMO-velikostí max. propad < 10 %.

## Mimo rozsah
Kontrola na top 20–50 akciích (cena dat, tokeny) a gamma filtr (data zdarma nejsou). Případně až jako S14c.
