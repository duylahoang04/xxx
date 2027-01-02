# Obhajoba S14b (1. kolo)

**Nejsilnější argument:** jediná strategie projektu, která po nákladech vydělala mimo vzorek (OOS Sharpe 1,21, t 3,1), a S14b ji ověřuje na novém trhu (ES) s předem zamčenými kritérii.

## Argumenty
- Přežila zátěže: 2× náklady 1,02, CFD 1,02, zpoždění 1/5 min 1,03/0,88, permutace p = 0,0008 (test-s14.md)
- Hrubě 5,0 bp/obchod vs. náklad 0,6 bp, tedy ~8× (test-s14.md)
- Obě poloviny OOS kladné: 0,87 / 1,56; od 06/2024 Sharpe 1,12 (test-s14.md)
- Férovost: pravidla S14 beze změny, k jen z IS, holdout zamčený, přísnější laťky (t ≥ 2,5, DSR s N = 112, audit) (prereg)
- Dvě selhání S14 (DSR 0,73, FTMO 0 %) plynula z velikosti (denní vol 0,23 %), ne z výhody (test-s14.md)

## Zdroj peněz
- **Kdo:** dealeři opcí v záporné gammě a pákové/inverzní ETF. Zajišťují mechanicky: kupují po růstu, prodávají po poklesu.
- **Proč prodělávají:** neobchodují za názor, ale z povinnosti, a platí za okamžitou likviditu. Baltussen 2021: NGE < 0 β 6,63 (t 4,78), NGE ≥ 0 β 0,82 (t 1,03); obrat ceny v dalších dnech potvrzuje hedging, ne informaci; NQ β 6,36 (t 7,97), ES 6,18 (t 4,97).
- **Proč nemůžou přestat:** pravidlo zajištění a denní páka ETF jsou dané mandátem, ne cenou. Efekt držel v 1974–1999 i 2000–2020 (tab. 5).
- Doplňkově pomalá reakce na informaci (Gao 2018).
- Poctivě: Baltussen měří poslední půlhodinu, S14 obchoduje 10:00–15:30. Přenos je ODHAD.

## Co uznávám
- IS 2010–18 jen Sharpe 0,25 (t 0,7): může jít o režim.
- Efekt je zveřejněný; hrubý zisk malý.
- Překryv se studií; nová data jen 06/2024+ a holdout.
- Gamma filtr v testu chybí, zdroj peněz tedy není přímo ověřen.
- Slabé roky 2019 (−0,18), 2025 (0,56).

## Co by mě přesvědčilo, že je špatná
- ES OOS Sharpe < 0,7 nebo t < 2.
- Portfolio při 2× nákladech ≤ 0 nebo půlka OOS ≤ 0.
- Audit najde chybu a kritéria 1–8 po opravě padnou.
- DSR < 0,95; holdout Sharpe ≤ 0 nebo propad ≥ 10 %.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14b|S14b]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]]
- **Stejný soud:** [[runs/S14b-soud/1-zalobce|S14b-soud: 1-zalobce]] · [[runs/S14b-soud/verdikt|S14b-soud: verdikt]]
- **Zmiňuje:** [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
<!-- /souvisi -->
