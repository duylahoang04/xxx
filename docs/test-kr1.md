# KR1: krypto, top 10 mincí (22. 12. 2026)

Předregistrace `docs/strategie-kr1-prereg.md` (zámek 684d2d9), kód `scripts/krypto_strategie.py`, `scripts/test_kr1_krypto.py`, `scripts/zabij_kr1.py`, testy `tests/test_kr1_krypto.py`.
Jméno: při zámku a v registru pokusů se test jmenuje S33 (S33T, S33L, S33N, S33K). Souběžné vlákno použilo S33 pro ropu, proto přejmenováno na KR1, obsah předregistrace se nezměnil.
N = 348 platí pro tuto větev, po sloučení s main 23. 12. je N = 527 (včetně S33, SV1, SV2, S43, J1 a N20–N22). Dalším slučováním ještě vzroste, laťka se tím jen zvedne.
Data v `/mnt/project-files/data/krypto/`, zdarma z data.binance.vision.

**Verdikt:** jednotlivé nohy neprošly. Součet K splnil předem zamčené podmínky pro **KANDIDÁTA**, ne pro PROŠLO (DSR 0,08 a 0,03 místo 0,95). Pokus o zabití nepřežil: bez 10 nejlepších dnů skoro nic nezbude a důvod jedné nohy neplatí. Podle Duyova pravidla z 22. 12. proto **nepatří do paperu**.
Na FTMO se obchodovat nedá.

## Výsledky (Sharpe po nákladech)
| | vývoj do 2023 | 2024 | 1–11/2025 | 1/2024–11/2025 | zamčený rok 12/2025–11/2026 | 2× náklady (OOS / zamčený) |
|---|---|---|---|---|---|---|
| T trend 7/14/28 dní | 0,84 | 0,25 | −0,01 | **0,11** neprošel | (1,47)* | −0,02 |
| L nákup po likvidacích | 0,43 | 1,73 | 1,20 | **1,50** | **0,12** neprošel | 1,30 / −0,12 |
| N short nových mincí proti BTC | 0,39 | 1,03 | 0,12 | **0,56** neprošel (placebo p 0,94) | (0,07)* | 0,49 |
| **K = T + L + N** | 1,12 (2022–23) | 1,73 | 0,57 | **1,16** | **1,05** | 0,96 / 0,75 |

\* T a N se měly na zamčeném roce hodnotit jen po splnění OOS. Čísla jsou vidět proto, že z nich je složený K. Nic se podle nich nevybírá.

K za 1/2024–11/2026: Sharpe 1,12, 90% interval 0,31 až 1,93, propad −21,5 % při volatilitě kolem 20 %, korelace s S14f 0,07.
Součet S14f a K při stejném riziku má Sharpe 1,58, samotná S14f za stejné dny 1,19. K je součet tří noh a dvě z nich samy neprošly, takže jde o hypotézu.

## Pokus o zabití K
| Kontrola | Sharpe 2024–11/2026 |
|---|---|
| základ | 1,12 |
| skluz 3× | 0,96 |
| trend o den a likvidace o 5 minut později | 0,89 |
| bez 5 nejlepších dnů | 0,55 |
| **bez 10 nejlepších dnů z 1 064** | **0,20** |
| **T s náklady FTMO** (0,065 % na stranu + skluz, swap 30 % ročně) | **0,09** |

- **Mechanismus N neplatí:** short starších mincí vydělal v letech 2024–25 totéž co short nových (medián placeba 0,93). Vydělával pokles menších mincí proti BTC, ne odemykání tokenů. V letech 2021 a 2026 stejný obchod prodělal (−2,17 a −1,14).
- **L slábne:** zisk na obchod 123 bp v letech 2024–25, 24 bp v posledním roce (78 obchodů). Bez 5 nejlepších dnů má na OOS Sharpe 0,32.
- L není nesmysl: samotný pád bez úbytku otevřených pozic na vývoji nevydělal nic (−0,12) a čím víc pozic zmizí, tím větší odraz.

## Oprava během testu
První placebo u L mířilo i do měsíců, kdy mince v top 10 nebyla (medián 160 platných obchodů z 234, někdy žádný), a dalo p 0,144. Podle něj by L neprošla.
Opraveno po prvním běhu, před otevřením zamčeného roku: celé dny událostí se přesouvají na jiné dny, kdy tytéž mince v top 10 byly. Nové p 0,0001. L stejně skončila na zamčeném roce, verdikt tedy na opravě nestojí.

## Dá se to použít jinde? (`scripts/pad_a_odraz_trhy.py`, `scripts/krypto_10_signalu_trhy.py`)
- Nákup po hodinovém pádu přes 4 σ: Nasdaq −0,1 bp, Dow 1,6, DAX 0,4, zlato 0,4, EUR/USD 0,2 na obchod hrubě. To je pod náklady nebo na jejich úrovni, takže **ne**.
- Odraz po 15minutovém vychýlení (RSI, Bollinger) existuje jen v kryptu. Na indexech a zlatu je úspěšnost 50–52 %.

## Co se zamítlo při vývoji
- **Dnešní top 10 místo tehdejší:** trend 28 dní 1,43 proti 0,64. Test na dnešních vítězích by lhal.
- **Funding (long spot, short perpetual):** BTC vynášel 30,6 % v roce 2021, ale jen 5,1 % v 2025 a 3,1 % v 2026.
- **Carry mezi mincemi, denní obrat, hodiny dne:** po roce 2022 nic, nebo to sní poplatky.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/KR1|KR1]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
- **Zmiňuje:** [[docs/strategie-kr1-prereg|Předregistrace S33: krypto, tři nové zdroje peněz na 10 největších…]]
- **Zmiňuje ji:** [[journal/chyby|Deník chyb]]
<!-- /souvisi -->
