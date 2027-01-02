# Stín „Twin“: sledování nanečisto vedle S14f (zamčeno 23. 12. 2026)

Duy schválil 23. 12. 2026 v 19:03 kartou („Sledovat nanečisto“), i když strategie testem neprošla (`docs/test-n23.md`, 1 z 5). Je to výjimka z pravidla, že do paperu jde jen to, co prošlo.
Nic se neobchoduje. Kód `paper/twin_papir.py`, čísla backtestu `paper/twin_ocekavani.json`.

## Co se sleduje
| | kopie | malý stop |
|---|---|---|
| Pravidla | `docs/test-n23.md`, průlom swingu + ranní momentum | stejná, jen stop průlomu 2 × ATR místo 8 × ATR |
| Backtest 2018–11/2026, čistě na obchod | 7,9 bp | 6,1 bp |
| Úspěšnost | 61 % | 49 % |
| Sharpe 2010–17 / 2018+ | −0,28 / 1,58 | 0,34 / 1,53 |

- **Začátek:** seance 24. 12. 2026. Dny 1.–23. 12. se do sledování nepočítají.
- **Data:** minutové ceny NQ z Yahoo včetně noci, stejný archiv jako S14f. Seance se zapíše, až když skončí. Když je ve 22:17 ještě otevřený průlom (konec 22:45), výsledek přibude další večer.
- **Velikost:** 1 % děleno denní volatilitou posledních 20 dnů, strop 4×, stejně jako v testu. Účet se pak hýbe asi o 0,3–0,4 % denně.
- **Náklad:** 1,95 bodu při 25 000 na obchod, jako u S14f.

## Kdy se rozhodne
Každá verze zvlášť, bez změny pravidel během sledování.
1. **Konec hned:** propad účtu verze od maxima dosáhne 8,1 % (kopie) nebo 6,1 % (malý stop). Tak hluboko by se podle backtestu dostala do 100 obchodů jen v 1 % případů.
2. **Po 100 obchodech** (asi 9 měsíců):
   - účet pod nulou → konec,
   - čistý průměr aspoň polovina backtestu (kopie 3,9 bp, malý stop 3,1 bp) → kandidát na druhou strategii, soud a rozhodnutí Duye,
   - mezi tím → pokračovat do 200 obchodů a pak rozhodnout stejně, bez dalšího prodloužení.

**Poctivě:** 100 obchodů je málo. Výsledek má chybu ± 6 bp (kopie) a ± 5 bp (malý stop), takže i strategie bez výhody projde bodem 2 asi v jednom případě ze čtyř. Proto je to jen postup ke kandidátovi, ne povolení obchodovat.
Sledují se dvě verze, šance na náhodný úspěch jedné z nich je vyšší. Do N jde 1 pokus navíc (celá strategie s malým stopem).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/N23|N23]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Průraz|Průraz]]
- **Zmiňuje:** [[docs/test-n23|N23: „Twin Continuation“ z TikToku @matfinaps (23. 12. 2026)]]
- **Zmiňuje ji:** [[docs/tym-stin|Stín „Tým“: S14f + Twin + S43 na jednom účtu nanečisto (zamčeno 23.…]] · [[paper/README|Paper trading S14 (bod 4 a 5 plánu, 21. 12. 2026)]]
<!-- /souvisi -->
