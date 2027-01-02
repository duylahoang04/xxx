# Pevná laťka a konec S14f nanečisto (2. 1. 2027)

Duy schválil 2. 1. 2027 v komentářích [dokumentu s pravidly](https://claude.ai/artifact/NJb1xv7v9KUFvJiFnXZL9J). Platí pro nové testy, starší verdikty se nemění.

## Schváleno
1. **Jedna laťka pro všechny modely.** Projít znamená splnit všech pět:
   - starší roky, které autor neukazuje: Sharpe ≥ 0,5,
   - novější roky: Sharpe ≥ 0,5 a s dvojnásobnými náklady ≥ 0,3,
   - společný účet s S14f: Sharpe aspoň o 0,10 vyšší, náhoda nejvýš 10 %,
   - medián sousedních nastavení: Sharpe ≥ 0,5,
   - deflated Sharpe ≥ 0,95 při aktuálním N.
2. **Propad:** pauza při −6 % od startu zůstává. Model se neposuzuje podle propadu 6 % v testu, ale podle toho, jak často by porušil limity FTMO. Přesné číslo zatím není určené, doplní se před dalším testem. Řádek `max_drawdown_pct: 6.0` v `ai-obchodni-tym/config/pravidla.yaml` může změnit jen Duy.
3. **Nanečisto:** S43, Twin a Tým doběhnou podle svých pravidel. Další výjimky nejsou.
4. **Koupě challenge:** jestli se před koupí čeká na 100 obchodů nanečisto, se rozhodne až po zkušebním účtu s čísly v ruce.

## Kdy S14f nanečisto končí (Duy vybral na kartě 2. 1. 2027 18:13)
Počítá se od 16. 12. 2026 při velikosti „Střed“.
1. Při −6 % od startu pauza a rozbor (platí už teď).
2. Konec hned při −10 % od startu (FTMO by účet zavřelo) nebo −15 % od vrcholu.
3. Po 100 obchodech jen pohled. Po 250 dnech účet v mínusu znamená konec.

Výpočet `scripts/konec_s14f.py` (dny 2019–11/2026, bloky 10 dnů, 20 000 cest, ODHAD):

| S14f ve skutečnosti | Konec hned | Konec do 250 dnů celkem |
|---|---|---|
| vydělává jako 2019–2026 | 8 % | 15 % |
| vydělává polovinu | 17 % | 32 % |
| nevydělává nic | 34 % | 54 % |
| prodělává stejně, jako dřív vydělávala | 74 % | 88 % |

Po 100 obchodech by v mínusu byla ve 22 % případů i fungující S14f a v 51 % S14f bez výhody, proto se tam ještě nerozhoduje. Přísnější hranice −10 % od vrcholu by do 250 dnů zastavila 22 % fungujících a 55 % nefungujících.

<!-- souvisi -->
---
## Souvisí
- **Patří k:** [[Mapa/Strategie|Strategie]] · [[Mapa/Strategie/S14f|S14f]] · [[docs/strazce-dat|Strážce dat (od 21. 12. 2026)]]
<!-- /souvisi -->
