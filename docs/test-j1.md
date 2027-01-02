# Test J1 „šíře trhu“ na 2019–3/2026: NEPROŠLA 0/6 (23. 12. 2026)

Předregistrace `docs/strategie-j1-prereg.md` (zámek bfed6fc, jeden běh, Duy schválil kartou), kód `scripts/test_j1.py`, čísla `vysledky/j1.json`, dny `vysledky/j1_dny.csv`, pokus o zabití `vysledky/j1_zabij.json`. N = 358.

| | 2005–2018 | 2019–3/2026 |
|---|---|---|
| Hrubý Sharpe | 1,34 | **−0,13** |
| Čistý Sharpe | 1,01 | **−0,44** |
| Poloviny | 1,48 / 0,56 | 0,13 / −1,17 |
| 2× náklady | 0,69 | −0,74 |
| Stejné pravidlo bez akcií, jen z indexu | 1,11 | −0,10 |

| Společný účet, stejné dny od 2019 | Sharpe |
|---|---|
| S14f | 1,00 |
| S14f + poloviční J1 | 0,63 |
| S14f + S43 | 1,38 |
| S14f + S43 + poloviční J1 | 1,10 |

- Ztrátová je i před náklady, ve všech třech částech (I1, I2, I4) a na SPY i QQQ. Náhodný směr by dopadl líp v 62 % případů. Plusové jen roky 2020 a 2023.
- Šíře 500 akcií nepřidala nic už v letech 2005–2018: pravidlo jen z pohybu indexu tam dalo 1,11 proti 1,01. Zjistili jsme to při kontrole těsně před zámkem.
- Slábnutí bylo vidět i ve vývoji (1,48 → 0,56).
- **Rozdíl proti S14f:** S14f vydělává ve stejných letech, takže zisk nedělá samotný „trend do zavření“, ale její pásmo šumu, stop a Nasdaq. Proč trend do zavření přestal fungovat, nevíme.

**Rozhodnutí:** konec. Žádné ladění, obrácení směru ani další varianty na těchto letech.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/J1|J1]]
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/strategie-j1-prereg|J1 „šíře trhu“: předregistrace jednoho testu na 2019–3/2026 (23.…]]
- **Zmiňuje ji:** [[docs/test-s50|S50: nový model na akciích (23. 12. 2026)]]
<!-- /souvisi -->
