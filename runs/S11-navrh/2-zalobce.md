# Žalobce, 2. kolo – S11

## Odpověď bod po bodu
1. **„Nejsilnější na NQ, β 6,36, t 7,97.“** Jde o hrubá čísla ze vzorku studie, ne o výsledek po nákladech na našich datech (baltussen-2021.md ř. 15, 24). Karta sama žádá „OVĚŘIT v PDF“ (ř. 3). Neotřeseno, ale nic to nedokazuje o našem testu.
2. **„Drží v obou půlstoletích.“** Vyvracím trendem: akcie 5,96 → 3,98, tedy −33 % (3,98/5,96 = 0,67; ř. 19). Efekt už slábl před zveřejněním. Také jde o koš akcií, ne o NQ.
3. **„Mechanismus (gamma) nezmizí.“** Mechanismus mluví proti obhajobě: NGE<0 β 6,63, NGE≥0 β 0,82 (ř. 16). Prereg gamma filtr nemá, obhájce to uznává. Efekt na „všech dnech“ je tedy přibližně polovina síly (ODHAD). Argument o mechanismu platí pro nepřítomný filtr, ne pro testovanou strategii.
4. **„Nezávislá replikace SPY, Sharpe 1,08.“** To je jiný signál (první půlhodina, Gao), ne r_ROD (v2H ř. 5). Sharpe je hrubý, po spreadu zbývá 4,5 % p. a. Není to replikace testované varianty.
5. **„Dobře sedí na FTMO Swing, bez noci.“** Nevyvrací hlavní díru: pozice 29 minut bez stopu. Pohyb 5 σ při sizingu 1 % = 1 σ dává −5 %, což je denní limit. Obhájce na MAE neodpověděl.
6. **„Náklady jsou malé.“** Nepopírám, že u futures budou malé. Moje námitka je CFD US100 a slippage ve 15:59, tu obhájce uznává (ř. 26) a nevyvrací. Zůstává požadavek na break-even.
7. **„Zpřísnění proti S10.“** Kritérium 5 je stejně slabé jako u S10 (jen „>0“, test-s10.md ř. 24). Skutečné zpřísnění je jen kritérium 6.
8. **„Pokus je levný, DSR diagnostika.“** Vyvracím: počítadlo má N ≈ 107 (prereg ř. 21) a v7 ř. 56 říká, že se počítají všechny pokusy. Diagnostika, která nic nemění, není kritérium.

## Co uznávám
Úprava „Sharpe ~1 nutný pro 10 % za 126 seancí“ je správná. Obhájcovo kritérium 7 (pokles po 2019 oproti IS) je lepší než moje, přijímám ho. Nepřímo nepopírá ani překryv OOS s daty studie, ani gamma filtr. Obhájce neodpověděl na tyto body: definice průměru a sizingu, Sharpe s pátky (+12 %), holdout, ES jako kontrola.

## Požadavky na test
**Povinné**
1. OOS jen od 6/2020: průměr > 0 a t ≥ 2. Obě poloviny OOS kladné.
2. FTMO MC s minutovým MAE a nejhorší obchod v % účtu. Žádný obchod nesmí přesáhnout 3 %.
3. Hrubý průměr v bp a break-even náklad ≥ 3× náklad. Platí i při CFD spreadu a 3 ticích na výstupu.
4. Sharpe s pátky jako nulovými dny. Definovat průměr, sizing a chybějící minuty.
5. DSR s N = 107 jako kritérium a předem určený postup po průchodu i neprůchodu.
6. Pokles IS → po 6/2020 jako kritérium (obhájcovo 7).

**Vhodné**
7. Regrese β na IS v rozmezí 2 σ od 6,36.
8. Srovnání s „vždy long“ poslední půlhodinou.
9. ES jako nezávislá kontrola.
10. Zpoždění 15:35 s t ≥ 1 a zpoždění výstupu.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S11|S11]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/SP500|SP500]]
- **Stejný soud:** [[runs/S11-navrh/1-obhajce|S11-navrh: 1-obhajce]] · [[runs/S11-navrh/1-zalobce|S11-navrh: 1-zalobce]] · [[runs/S11-navrh/2-obhajce|S11-navrh: 2-obhajce]] · [[runs/S11-navrh/podklady|S11-navrh: podklady]] · [[runs/S11-navrh/verdikt|S11-navrh: verdikt]]
- **Zmiňuje:** [[knihovna/karticky/baltussen-2021|Baltussen, Da, Lammers, Martens (2021) – Hedging Demand and Market…]] · [[docs/test-s10|Test S10: ORB + velký noční gap na NQ – NEPROŠLA (2 ze 6 kritérií)]]
<!-- /souvisi -->
