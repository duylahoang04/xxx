# S18 předregistrace: přelom měsíce (turn of the month) na US500 jako druhá, nezávislá strategie k S14 (21. 12. 2026)

Zadal Duy 21. 12. 2026 1:36 (volba „víc nezávislých strategií“). Cíl: zdroj zisku, který se nehýbe s S14 (intradenní momentum NQ),
aby portfolio mělo vyšší Sharpe a vyšší šanci projít FTMO. Postup: soud před testem → zámek commitem → test → audit → verdikt.

## Pravidlo (0 volných parametrů, okno přesně ze studie)
Long US500 (futures ES, data `/mnt/project-files/data/s9/s9_upravene.parquet`, trh ES) od close **předposledního** obchodního dne
měsíce do close **třetího** obchodního dne dalšího měsíce. Drží se tedy dny −1, +1, +2, +3 (McConnell & Xu 2008: okno −1 až +3).
Jinak bez pozice. Velikost: denní vol cílená stejně jako S14 (páka min(4, 0,4 % / σ_20d), σ z minulých 20 dnů).
- Zdroj: McConnell & Xu 2008, Financial Analysts Journal, https://doi.org/10.2469/faj.v64.n2.11 (1926–2005: bez přelomu měsíce
  akcie nevydělaly nic; efekt v 31 z 35 zemí). Ogden 1990, Journal of Finance, https://doi.org/10.1111/j.1540-6261.1990.tb02435.x.
- Robustnost (jen informace): stejné pravidlo na NQ (US100).

## Zdroj peněz
Nucený účastník: platby jsou standardizované k přelomu měsíce (mzdy, penzijní příspěvky, výplaty fondů → nákupy na začátku měsíce;
Ogden 1990). Instituce potřebují hotovost ke konci měsíce a prodávají (Etula a kol. 2020, Review of Financial Studies,
https://doi.org/10.1093/rfs/hhz054: dočasně vyšší cena kapitálu kolem dat výplat, náklady nesou fondy). Nemohou přestat, protože termíny
výplat jsou dané. **Pozor:** McConnell & Xu nenašli vysvětlení přes objem ani toky do fondů → částečně „chyba lidí“; efekt je zveřejněný
od 1988 → počítat se slábnutím (McLean & Pontiff 2016: −58 %). Pre-FOMC drift (Lucca & Moench 2015) zamítnut předem: podle
Kurov a kol. 2021 (Finance Research Letters, https://doi.org/10.1016/j.frl.2020.101781) zmizel.

## Náklady (FTMO US500.cash)
Vstup + výstup 1,5 ticku ES na stranu (zátěž +3 ticky); komise 0; **swap long −169,10 bodu/lot/noc** (API FTMO, `docs/ftmo-naklady-us100.md`)
přepočtený na % ceny za každou kalendářní noc držení (konzervativně stejný swap pro celou historii, ODHAD). Hlásit i bez swapu.

## Období, data
IS 2010-06–2018, OOS 2019–11/2025; holdout 12/2025–11/2026 se nenačte (filtr při čtení < 2025-12-01). Efektivní N = 119 + 1 = **120**.

## Kritéria
1. Průměrný čistý výnos na den v okně > 0 na IS i OOS; IS stacionární bootstrap (bloky 20 dnů) p < 0,05 pro rozdíl okno vs. mimo okno.
2. OOS Sharpe čisté denní řady (FTMO náklady + swap) > 0; obě poloviny OOS > 0; zátěž 2× náklady > 0.
3. Korelace denních výnosů s S14 na OOS < 0,3.
4. **Portfolio S14 + S18** (stejný díl rizika, celek škálovaný na 0,40 % denní vol na IS): FTMO MC (jako S14) projití do 12 m
   ≥ S14 samotná + 5 p. b. a OOS Sharpe portfolia > S14 samotná.
5. DSR portfolia při N = 150 hlásit (informace; Sharpe portfolia se porovná s laťkou náhody).
6. Po zveřejnění: výsledek 2019–11/2025 musí být > 0 (slábnutí po publikaci).

## Předpověď předem
Efekt slabší než ve studii (zveřejnění, swap). Čekám OOS Sharpe samotné S18 0,2–0,5 a nízkou korelaci s S14; zlepšení FTMO jen mírné.
**Holdout:** otevře se jednou, jen když projdou kritéria 1–4.
