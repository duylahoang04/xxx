# Stín „Tým“: S14f + Twin + S43 na jednom účtu nanečisto (zamčeno 23. 12. 2026)

Duy schválil 23. 12. 2026 ve 21:19 kartou („Ano, sledovat nanečisto“), i když tým testem neprošel (`docs/test-tym2.md`). Je to výjimka z pravidla, že do paperu jde jen to, co prošlo.
Nic se neobchoduje. Kód `paper/tym_papir.py`, podíly a čísla backtestu `paper/tym_ocekavani.json`.

## Co se sleduje
- **S14f** ve velikosti „Střed“, **S43** a **Twin průlom** (věrná kopie, bez ranní části, ta je skoro S14f). Účet jen skládá výsledky, které už stíny zapisují.
- **Pevné podíly:** každý model stejné riziko, celý účet 0,75 % denně podle let 2019–11/2026. S14f 0,515× (velikost challenge), S43 0,976× (riziko 0,49 % na obchod), Twin 1,328× (velikost svého stínu). Během sledování se nemění.
- **Začátek:** seance 24. 12. 2026. Den se započte, až když má výsledek i Twin. Obchod Twin ze zkráceného dne se přičte k dalšímu dni S14f.
- **Bez společného denního stopu**, stejně jako v testu. V backtestu by den pod −1,5 % přišel asi 4× ročně. Před skutečným účtem by se stop musel dodělat.

| Backtest | 2011–18 | 2019–11/2026 |
|---|---|---|
| Tým ročně / Sharpe / propad | 8,6 % / 0,71 / −15,2 % | 20,7 % / 1,74 / −11,8 % |
| S14f ročně / Sharpe / propad | 15,4 % / 1,16 / −19,8 % | 13,6 % / 1,14 / −15,6 % |

Čísla se od `docs/test-tym2.md` trochu liší, protože podíly jsou tady pevné a Twin průlom vynechá, když mu zrovna běží ranní obchod (stín má jen jednu pozici, test pouštěl průlom samostatně).

## Kdy se rozhodne
1. **Konec hned:** propad účtu od maxima 14,8 %. Tak hluboko by se podle backtestu dostal do 250 dnů jen v 1 % případů.
2. **Po 120 dnech** (asi červen 2027) jen pohled, nic se nemění.
3. **Po 250 dnech** (asi konec roku 2027):
   - účet pod nulou → konec,
   - zároveň vyšší Sharpe i menší propad než S14f ve stejných dnech → kandidát, soud a rozhodnutí Duye,
   - jinak zůstává S14f sama.
4. Když některý model skončí podle svých pravidel (`docs/twin-stin.md`, `docs/test-s43.md`), končí i tým v téhle podobě.

**Poctivě:** 250 dnů je málo. Podle backtestu by rok skončil v 90 % případů mezi +5 a +37 %, a ty podklady jsou nejspíš nadsazené. Úspěch v bodu 3 může být i náhoda, proto není povolením obchodovat.
Do N se nic nepřidává, tříčlenný tým je započtený u Tým 2 (pokus „Tým 3“).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Tým|Tým]]
- **Témata:** [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Průraz|Průraz]]
- **Zmiňuje:** [[docs/test-tym2|Tým 2: výsledek (23. 12. 2026)]] · [[docs/twin-stin|Stín „Twin“: sledování nanečisto vedle S14f (zamčeno 23. 12. 2026)]] · [[docs/test-s43|Test S43: upravený model vantxr (jen silné dny) – NEPROŠLA, 3 z 5…]]
<!-- /souvisi -->
