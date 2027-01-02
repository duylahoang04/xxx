# Test S25: Markovovy režimy (HMM) jako filtr S14f (21. 12. 2026) – verdikt: NEFUNGUJE (0/4)

Prereg `docs/strategie-s25-prereg.md` (zámek bfbd4f8), skript `scripts/test_s25_hmm.py`, čísla `vysledky/s25_hmm.json`, signál `vysledky/s25_signal.csv`.
Nástroj nastaven podle praxe: Hamilton 2 režimy, jen filtrované pravděpodobnosti (jednokroková předpověď, žádná budoucnost),
přeodhad každých 21 dní jen na minulosti, 20 startů optimalizace, režimy pojmenované podle rozptylu, srovnání s obyčejnou volatilitou.

| Sharpe (denní, po nákladech) | IS 2013–18 | OOS 2019–11/2025 | Holdout 12/25–11/26 (info) |
|---|---|---|---|
| S14f (vše) 1× | 0,69 | **1,33** | 1,19 |
| S25 (jen vysoká vol) 1× | 0,68 | **0,45** | 1,06 |
| S14f 2× náklady | 0,09 | 1,16 | 1,11 |
| S25 2× náklady | 0,36 | 0,35 | 1,02 |
| Základna (14denní vol nad mediánem) | 0,44 | 1,13 | 1,33 |
| bp/den S14f: vysoká vs nízká vol | 10,4 vs 5,4 (p 0,29) | **5,5 vs 18,0** (p 0,96) | 13,5 vs 8,9 (p 0,40) |
| Změn režimu za rok | 38 | 27 | 20 |

Kritéria: 1 lepší než S14f ❌, 2 rozdíl režimů průkazný v IS i OOS ❌, 3 lepší než základna ❌, 4 strážce DSR 0,06 (N 132) ❌.

**Citlivost (jen informace, nerozhoduje):** práh 0,3/0,5/0,7 i opačný směr (obchodovat jen v klidu) – žádná varianta není
lepší než „obchodovat vždy“ v IS i OOS zároveň (OOS nejlépe 1,30 vs 1,33).

## Co to znamená
- Režim podle HMM neříká, kdy S14f vydělá: v IS byla lepší vysoká vol, v OOS naopak nízká, nic průkazné. Filtr jen ubírá obchodní dny.
- Ani jednoduchá volatilita, ani HMM nepomáhají; S14f si volatilitu řeší sama (velikost pozice, šířka pásma).
- Neotestováno: „jump model“ (Shu, Yu, Mulvey 2024) s menším zpožděním – víc parametrů, na viděných datech NQ by dal nanejvýš kandidáta.
- S14f beze změny.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S25|S25]]
- **Témata:** [[Mapa/Pojmy/Režim trhu|Režim trhu]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje:** [[docs/strategie-s25-prereg|S25 předregistrace: Markovovy režimy (HMM) jako filtr S14f (21. 12.…]]
<!-- /souvisi -->
