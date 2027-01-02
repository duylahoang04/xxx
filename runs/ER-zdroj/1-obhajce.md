# 1. kolo – Obhájce: ER filtr pro NQ
(Zapsáno hlavní relací z výstupu agenta obhájce, který nemá nástroj pro zápis.)

**Nejsilnější argument:** ER model předpovídá hlavně volatilitu zítřka, ne trend: horní třetina predikce 107 bp vs spodní 77 bp |pohybu| (podklady.md ř. 18). S14 (pásmo šumu NQ) vydělává z velkých pohybů (hrubě 5,0 bp OOS vs náklad 0,6 bp, test-s14.md) a v IS 2010–18 je slabá (Sharpe 0,25, t 0,7) – filtr by mohl pomoct právě tam.

## Co uznávám
- OOS AUC 0,529 ≈ náhoda; autokorelace ER lag 1 = −0,07.
- Zdroj: celé období Sharpe 1,42 → 1,43; zlepšení 0,87 → 1,24 na 384 seancích při SE ≈ 0,8 = šum; překrývá se s naším holdoutem.
- Filtr sám nemá zdroj peněz („kdo je na druhé straně“); zdroj je jen v S14, a ta po zveřejnění slábne (McLean & Pontiff −58 %).
- Pokus č. 142 zhorší DSR (S14 měla DSR 0,73 při N = 107).
- ODHAD: jednoduchá kontrola (včerejší realizovaná vol) pravděpodobně vyhraje.

## Minimální test (1 pokus, předregistrovaný, hotová data vysledky/s14_dny.csv, bez holdoutu)
- Logistická regrese 12 vstupů napevno, trénink jen 2010–18; pravidlo: nehrát S14 ve spodní třetině predikce.
- Kontrola ve stejné předregistraci: 1 vstup, tercil včerejší realizované vol.
- Laťky (všechny): OOS 2019–11/2025 čistý Sharpe ≥ 1,51 (dnes 1,21, +0,30); zlepšení v obou půlkách OOS (dnes 0,87 / 1,56); zlepšení i v IS (0,25); zůstane ≥ 60 % dnů; porazí 1vstupovou kontrolu o ≥ 0,10 Sharpe; DSR s N = 142 ne horší než 0,73.
- Zlepšení Sharpe pod +0,15 = šum, ER se zahodí.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Stejný soud:** [[runs/ER-zdroj/1-zalobce|ER-zdroj: 1-zalobce]] · [[runs/ER-zdroj/verdikt|ER-zdroj: verdikt]]
- **Zmiňuje:** [[runs/ER-zdroj/podklady|ER-zdroj: podklady]] · [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
<!-- /souvisi -->
