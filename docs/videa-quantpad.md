# Videa „Thomas / QuantPad“ + video o order flow imbalance (přepisy vložil Duy 18. 12. 2026)

Neověřený zdroj. Autor (student aplikované fyziky, Columbia) prodává vlastní platformu QuantPad → reklama,
ale metodika je poctivá a sám většinu nápadů zamítá. Nic netestováno.

| Video | Co říká | Pro nás | Známka |
|---|---|---|---|
| Order flow imbalance (Cont 2011) | Reprodukce: OFI vysvětlí ~63 % pohybu ve **stejném** 10s okně; posunuto o 1 okno R² klesne 78× → nedá se obchodovat | Přesně náš nález (order flow vysvětluje současný pohyb, ne další; BTC 0,1–3 s) | A (souhlasí s naším testem) |
| ORB + kontextové rysy, ES 1m | Open range 9:30–10:00 ET, vstup na první close mimo, stop druhá strana, 1:1, timeout konec dne. Dev 2010–20: 2 417 událostí, win 48 %, průměr R záporný. 7 z 9 rysů nulových (čas průrazu, rel. objem, rychlost pásky, šířka range…). **Velikost overnight gapu**: win 42 → 52 % po kvintilech, p = 0,000012; plochý open = jistě ztrátový. Long > short = jen drift. | **Nový testovatelný kandidát**: ORB jen ve dnech s velkým gapem, na našich NQ 1m datech (2010–2026). Bez nákladů a bez korekce na ~45 košů → nutno ověřit. Stop = šířka range → náklady relativně malé. | B |
| Události / CUSUM (BTC) | Neobchodovat každý bar, jen „události“ (CUSUM filtr s prahem v ATR, López de Prado) | Shoda s naším závěrem (minutové signály = šum). Metoda pro rychlý engine. | B |
| 3× Monte Carlo | Přeházení obchodů, režimové MC (Markovova matice přechodů), parametrické | Režimové MC je slušná alternativa k našemu blokovému bootstrapu; nic zásadně nového | B |
| „Powell“ strategie | Regime filtr laděný na in-sample; OOS propad 116k → 2k USD, Topstep pass 22 % | Varování: 22 % ≈ šance náhody (naše diagnóza 20–30 %); filtr vybraný na datech = přeučení | C |
| Kariéra, QuantPad, „trading je publishing byznys“ | Reklama, kritika guru (ICT) | Nic | – |

## Co si vzít
1. Test zpoždění (předchozí video) + MCPT + **Wilsonovy intervaly** pro win rate v koších.
2. Kandidát „ORB + velký gap“ na NQ – levný test na datech, která už máme. Předregistrace před během
   (definice gapu v ATR, kvintily jen z tréninku, náklady FTMO US100, holdout poslední rok zamčený).
3. Pozor: koše s p < 0,05 bez ekonomického příběhu autor sám zahazuje (1 z 20 je náhoda) – stejné pravidlo pro nás.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Order flow|Order flow]] · [[Mapa/Pojmy/Průraz|Průraz]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
- **Zmiňuje ji:** [[docs/strategie-s10-prereg|S10 předregistrace: ORB (open range breakout) jen ve dnech s velkým…]]
<!-- /souvisi -->
