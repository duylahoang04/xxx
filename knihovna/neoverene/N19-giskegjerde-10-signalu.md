# N19: TikTok @williamgiskegjerde0, „I tested 10 famous trading signals“ (22. 12. 2026)

Odkaz od Duye: https://vm.tiktok.com/ZN8VC5WwS/ (14 obrázků). Prošel jsem i ostatní jeho obrázkové příspěvky a pět videí.

## Část 1: deset signálů na BTC → **A, pravda**
15minutový BTC od roku 2020, „měl signál pravdu po 2 hodinách?“. Zopakováno na našich datech (`scripts/krypto_10_signalu.py`):
| Signál | autor | my | hrubě na obchod |
|---|---|---|---|
| Head and shoulders | 41,9 % | 43,9 % | −2,9 bp |
| Golden cross 50/200 | 44,8 % | 44,8 % | −2,9 bp |
| Dvojitý vrchol/dno | 47,0 % | 45,2 % | −1,7 bp |
| MACD | 49,2 % | 49,1 % | 0,4 bp |
| Fibonacci 61,8 % | 50,9 % | 51,8 % | −0,9 bp |
| Fair value gap | 51,9 % | 50,3 % | 0,9 bp |
| Liquidity sweep | 53,2 % | 51,9 % | −1,3 bp |
| Support/resistance | 54,7 % | 54,8 % | 2,3 bp |
| RSI 30/70 | 55,3 % | 55,4 % | 0,3 bp |
| Bollinger 20, 2 | 56,2 % | 56,1 % | 1,4 bp |

Poplatek je 10 bp. Nejlepší z 240 verzí: autor 57,8 %, my 57,9 %. Obrazce (H&S, dvojitý vrchol, Fibonacci, sweep) autor přesně nedefinuje, proto malé rozdíly a jiný počet signálů.
Na 10 kryptech, Nasdaqu, Dow, DAX, zlatu a EUR/USD (150 kombinací) není po nákladech žádná průkazně kladná. **Poučení:** úspěšnost 56 % neznamená zisk, ztráty jsou větší než výhry.

## Část 2: jeho AI „Theta“ → **D, nedá se ověřit, čísla vypadají na únik dat**
Tvrzení (příspěvek 18. 10. 2026): 58,7 % správných tipů na hodinu dopředu, 71,8 % na nejjistější desetině, 74,3 % na 434 obchodech, +33 % po poplatcích za limitní příkazy, 4–10/2026.
- Model učil na 681 mincích od roku 2020 do října 2026. Mince se hýbou spolu, takže když se učí i na jiných mincích z testovacích měsíců, zná odpověď. V obrázku píše „2025 on: checks and tests“, oddělení tedy tvrdí, ale nedokládá.
- Zkusil jsem to (`scripts/krypto_theta_unik.py`, BTC 4–10/2023):

| Model | všechny hodiny | nejjistější desetina | součet hrubě |
|---|---|---|---|
| poctivý, malý | 54,1 % | 58,3 % | +3 % |
| poctivý, velký | 50,9 % | 52,4 % | −12 % |
| **s únikem přes 8 jiných mincí** | **55,7 %** | **68,0 %** | **+47 %** |
| jeho Theta | 58,7 % | 71,8 % | +50 % |

Únik dává stejný obrázek jako Theta. Není to důkaz, že ho má, je to nejjednodušší vysvětlení. Poctivé je i to, že jeho starší model Apex (51,8 % a 59,0 %) vypadá jako náš poctivý.
- I podle jeho čísel zbývá s běžnými poplatky (market) jen +9 %, bez skluzu a fundingu. Limitní příkaz se navíc plní hlavně tehdy, když jde cena proti nám.
- Novější test předpovídá volatilitu (34 dní): je lepší než XGBoost o 0,006 bodu, na celých 10 minutách statisticky neprůkazně. Že jde volatilita předpovídat, víme (HAR, `vol-har-kontrola.md`).
- Zisky na obrázcích (+18 824 USD, +427 584 USD) nejsou doložené výpisem. Zve do Discordu, kde má učit „real edge“.

**Bereme:** (1) test 240 verzí jako vzor poctivosti, (2) kontrolu „učil se model na jiných trzích ve stejných dnech?“ do každého AI testu, (3) výnosy s náklady místo úspěšnosti.
**Pomůže to k projití challenge?** Přímo ne. Ušetří čas s grafickými obrazci a varuje před AI s podezřele vysokou úspěšností.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje:** [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]]
- **Zmiňuje ji:** [[knihovna/neoverene/REGISTR|Registr neověřených zdrojů]]
<!-- /souvisi -->
