# Test S14g: walk-forward S14f (21. 12. 2026) – verdikt: PEVNÁ S14f ZŮSTÁVÁ (2 z 5 kritérií neprošla)

Předregistrace `docs/strategie-s14g-prereg.md` (soud `runs/S14g-soud/`), skript `scripts/test_s14g.py`, čísla `vysledky/s14g_vysledky.json`.
Holdout 12/2025+ nenačten (poslední den 2025-11-26). Kontrola: pevná S14f 2019–11/2025 = 1,326 (docs/test-s14f.md: 1,33) ✓.

| Období | Sharpe walk-forward (3 roky) | Sharpe pevná S14f | Výnos WF | Výnos pevná |
|---|---|---|---|---|
| 2013–11/2025 | 1,16 | 1,01 | +581 % | +456 % |
| 2013–2018 | 1,04 | 0,69 | +116 % | +73 % |
| 2019–11/2025 | 1,26 | 1,33 | +215 % | +221 % |
| **2020–11/2025** (otázka Duye) | **1,33** | **1,48** | +194 % | +214 % |

Výnosy jsou při velikosti ze studie (cíl 2 % denní vol, páka ≤ 4), ne při FTMO velikosti 0,5 %.

Kritéria: (1) rozdíl +0,15, ale bootstrap p = 0,14 > 0,10 ✗; (2) 2019+ o −0,07 horší ✗; (3) 2× náklady WF 0,84 ≥ 0,5 i ≥ pevná 0,63 ✓;
(3b) WF 1,16 > 90. percentil náhodného výběru 1,12 ✓ (medián 0,98); (3c) 4 změny výběru ze 12 ✓. DSR WF 0,944 (N 122) / 0,942 (N 130).

## Co vybíral
2013–2019 vždy delší okno a širší pásmo (28 dní, 1,25). Od 2022 klouzavé 3leté okno „honilo“ nedávné roky: 2022 14/0,75, 2023–24 7/1,0,
2025 7/0,75 → rok 2025 Sharpe −0,03 (pevná 0,42). Rozšiřující okno (info) drželo 28/1,25 celou dobu: 2019–11/2025 1,19.

## Co to znamená
- Ladění na nejnovějších datech v posledních letech **uškodilo**: trh se mění, ale z 3 let nejde poznat, kam. To je přesně DeMiguel 2009.
- Zisk WF stojí na 2013–2018, kdy výběr byl pořád stejný (28/1,25) – to není „aktuálnost“, ale jiné pevné nastavení. Výběr 28/1,25 je
  z mřížky na stejných datech (in-sample), takže z něj **nedělat** novou variantu (pravidlo jednoduchosti, N by rostlo).
- Pevná S14f zůstává v paperu. Předpověď předem („nepomůže“) se potvrdila jen napůl: celkem +0,15, ale ne významně a ne v novějších letech.

## Audit po testu (vlastní, krátký)
Výběr používá jen roky < obchodovaný rok (`walk`), stejné dny pro obě varianty, holdout odříznut v `S.nacti`, pevná varianta reprodukuje
1,33. Začátek od 30. dne (kvůli oknu 28) mění jen 2010, ne 2013+. Bez dalších nálezů.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14g|S14g]]
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje:** [[docs/strategie-s14g-prereg|S14g předregistrace: walk-forward S14f – přelaďování po roce jen z…]] · [[docs/test-s14f|Test S14f: S14 s opraveným vstupem podle studie (21. 12. 2026)]]
<!-- /souvisi -->
