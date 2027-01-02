# Test S14c: S14 na NQ + varianty A, B, C – všechny NEPROŠLY, A je nejsilnější stopa projektu

Předregistrace `docs/strategie-s14c-prereg.md` (zamčeno commitem 3d6f368 po soudu `runs/S14c-soud/`). Kód `scripts/test_s14c.py`,
čísla `vysledky/s14c_vysledky.json`. Data NQ 1m 2010-06..2025-11, holdout odfiltrován už při čtení, **neotevřen**.
Kontrola: základ reprodukuje S14 přesně (max. rozdíl 4e-16).

| | IS 2010–18 Sharpe | OOS 2019–11/25 | OOS 1. / 2. půlka | FTMO do 12 měs. | DSR N=150 | Verdikt |
|---|---|---|---|---|---|---|
| Základ S14 | 0,25 | 1,21 | 0,87 / 1,56 | 3,0 % | – | – |
| **A velikost podle síly dne** | **0,66** (p 0,0003) | **1,33** | 1,04 / 1,66 | **10,6 %** | 0,80 | NEPROŠLA 7/10 |
| B dny zpráv 1,5× | 0,24 | 1,24 (p 0,29) | 0,78 / 1,69 | 3,5 % | 0,71 | NEPROŠLA 5/9 |
| C posun stopu do zisku (+1 % → +0,5 %) | 0,23 | 1,22 (p 0,37) | 0,97 / 1,49 | 2,2 % | 0,70 | NEPROŠLA 2/6 |

## A – velikost podle síly pohybu od včerejška
- Kritérium 0 (IS, předem): horní třetina +5,7 bp/obchod, dolní −2,0 bp → splněno. Na IS, kde to nikdo předtím neměřil, se efekt potvrdil.
- Zlepšení na IS +0,42 Sharpe, p = 0,0003; na OOS +0,13. Bez 10 nejlepších dnů 0,85, zpoždění 1/5 min 1,23/1,03, 2× náklady 1,17, CFD 1,01,
  alfa proti long-only t 3,6. Čistě 6,6 bp/obchod (vážené velikostí) proti 4,4.
- **Neprošlo:** FTMO +7,6 p. b. (potřeba +10), DSR 0,80 (potřeba 0,95; laťka náhody ~1,04 při N=150) a průměrná expozice na IS 0,93
  (pásmo 0,95–1,05). Expozice: normalizace byla na násobek před pákou; velké pohyby přicházejí ve dnech s vysokou volatilitou, kdy je páka nižší
  → efektivní expozice IS 0,93, OOS 1,13. Chyba návrhu, zapsáno v `journal/chyby.md`.
## B – dny zpráv
197 obchodů OOS, 216 IS (vyhodnotitelné). Zlepšení nulové (OOS +0,03, IS 0,00). Dny zpráv S14 nepomáhají.
## C – posun stopu do zisku (Duyovo pravidlo)
Stop se spustil 85× z 1 610 obchodů OOS. Úspěšnost 40,5 → 41,7 %, poměr výhra/ztráta 1,86 → 1,75, Sharpe beze změny (1,21 → 1,22),
FTMO −0,8 p. b. Předpověď „Sharpe klesne“ se nesplnila: pravidlo **nic nemění** (pomáhá ani neškodí), protože +1 % během dne je u NQ vzácné.

## Co to znamená
1. Velikost podle síly dne je **první vylepšení, které prošlo na nezávislém vzorku** (IS) s p < 0,001. Pořád ale nestačí na laťku náhody projektu.
2. Pravidla se nepřelaďují. Další krok: holdout se neotevírá. Variantu A sledovat v paper tradingu jako stín (bez nového testu na stejných datech).
3. N = 116 (efektivní).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14c|S14c]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/strategie-s14c-prereg|S14c předregistrace: S14 + velikost podle síly dne, dny zpráv,…]] · [[journal/chyby|Deník chyb]]
- **Zmiňuje ji:** [[runs/S14d-soud/podklady|S14d-soud: podklady]]
<!-- /souvisi -->
