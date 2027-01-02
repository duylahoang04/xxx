# Tým: S14f + modely, které po roce 2020 vydělávají (23. 12. 2026)

**Výsledek: neprošlo, tým A i B 2 ze 6.** Plán zamčený předem (`docs/test-tym-prereg.md`, commit e56a174), jeden běh.
Kód `scripts/test_tym.py`, čísla `vysledky/tym.json`, dny `vysledky/tym_dny.csv`. Report s grafy: https://claude.ai/artifact/Pb9s3qrLhHeewM4ffP9kCf (soukromý, vidí ho jen Duy).

Tým A = S14f + Blackout, Havoc, Eclipse, Tyrant X, Revenant. Tým B = A + S43. Každý model stejné riziko, celek má stejný denní výkyv jako S14f (0,75 % na funded 100k, před dělením zisku, náklady FTMO).

| | S14f | Tým A | Tým B |
|---|---|---|---|
| Zisk ročně 2020–11/2026 | 14 600 USD | 16 523 (+13 %) | 18 029 (+23 %) |
| Zisk ročně 2010–2019 | 11 200 USD | 9 666 (−14 %) | 10 833 (−3 %) |
| Sharpe 2020–26 / 2010–19 | 1,23 / 0,89 | 1,39 / 0,79 | 1,51 / 0,92 |
| Největší propad 2020–26 / 2010–19 | −15,4 / −22,0 % | −9,1 / −19,8 % | −7,7 / −18,7 % |
| FTMO do roka podle 2020–26 / 2010–19 (jen štěstí) | 65 / 63 % (14) | 76 / 63 % (17) | 82 / 66 % (18) |
| Challenge začatá každý měsíc, napoprvé prošlo 2020+ / 2010–19 | 43 z 71 / 52 z 114 | 55 / 41 | 55 / 45 |
| Přínos k S14f, p | | 0,47 | 0,19 |
| Deflated Sharpe | | 0,67 | 0,82 |

## Co z toho plyne
1. **Zisk navíc je jen v letech, podle kterých jsme tým vybrali.** V letech 2010–2019 tým nepřidal nic.
2. **Bez znalosti budoucnosti je tým horší než S14f:** výběr každý leden podle posledních 3 let dává 2014–11/2026 Sharpe 1,01, S14f 1,14.
3. **Co opravdu drží v obou obdobích, je o něco menší propad.** Na laťku to nestačí.
4. **Zisky nejdou sečíst.** Šest modelů v plné velikosti: 66 tis. USD ročně na papíře, ale 243 z 1 693 dnů pod −3 % a 94 % funded účtů zrušených do roka.
5. **Po jednom:** Blackout přidal po 2020 nejvíc a před 2020 nejvíc ubral. Havoc a Eclipse přidaly v obou obdobích málo, Tyrant X a Revenant v obou ubraly, S43 v obou přidal (korelace s S14f 0,19, ostatní 0,33–0,47).
6. Když mají modely mimo S14f do budoucna poloviční výhodu: tým A Sharpe 0,85, tým B 0,90.
7. Tým = asi 1 430 obchodů ročně (S14f 212). Ručně nejde.

## Kontroly a výhrady
- Minutový účet dává u všech 11 modelů přesně stejné dny jako dřívější testy (korelace 1,0, žádný den jinak). Nejhorší okamžik dne se počítá ze společné pozice.
- Zkouška nanečisto s náhodně otočenými dny před zámkem. Výběr po letech v ní omylem použil skutečné dny strategií Vader s otočenou S14f, pravidla se podle toho nezměnila.
- Dodatek po testu (challenge začatá každý měsíc, počet obchodů) je jen popis. Počítají se jen začátky s celým rokem před sebou.
- Modely Vader jsou rekonstrukce. Data NQ jsou viděná. N 373 → 383.

**Doporučení:** S14f beze změny, S43 dál jako stín, tým do paperu nedávat a sestavu neladit.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Tým|Tým]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
- **Zmiňuje:** [[docs/test-tym-prereg|Tým: S14f a modely, které po roce 2020 vydělávají. Předregistrace…]]
- **Zmiňuje ji:** [[docs/test-tym2-prereg|Tým 2: modely, které si navzájem kryjí mezery (23. 12. 2026,…]]
<!-- /souvisi -->
