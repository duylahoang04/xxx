---
tema: S14 protistrana a filtr režimu (kdo je na druhé straně intradenního momenta)
datum: 2026-12-21
autor: Quant researcher (agent)
hloubka_cteni: jen karty knihovny (Baltussen 2021, Barbon+ 2021, SqueezeMetrics) + abstrakty z webu; původní PDF jsem nečetl celé
data_overena: SqueezeMetrics DIX.csv (stažen 21. 12. 2026), Cboe/FRED ne
---
# Závěr pro Duye
Intradenní momentum na indexu má dva zdokumentované zdroje: **nucené zajišťování** (dealeři opcí se zápornou gammou a pákové ETF dokupují po pohybu trhu). Baltussen a kol. ukazují, že efekt je skoro celý ve dnech se zápornou gammou. S14 je tedy dost možná **režimová**, což sedí na slabé IS 2010–18. Zdarma existuje denní GEX od 2011-05 (SqueezeMetrics), ale záporná gamma je jen ~9 % dnů, takže filtr nechá málo obchodů.

# Studie
| Studie (zdroj) | Zjištění | Hloubka čtení |
|---|---|---|
| Baltussen, Da, Lammers, Martens 2021, JFE 142 (https://www3.nd.edu/~zda/intramom.pdf) | NQ β 6,36 (t 7,97), OOS R² 3,76 %. NGE<0: β 6,63 (t 4,78), R² 3,58 %; NGE≥0: β 0,82 (t 1,03), R² 0,05 %. Tab. 6 hrubý Sharpe akcie 1,73, **bez nákladů** (karta knihovny, čísla OVĚŘIT v PDF) | karta, ne celé PDF |
| Barbon, Beckmeyer, Buraschi, Moerke (SSRN 3925725; kopie https://www3.nd.edu/~zda/EOD.pdf) | Gamma tlak → reverze poslední půlhodiny (t −5,4), LETF → momentum, silnější; abstrakt: **efekt LETF v čase slábne, gamma přetrvává**. Sharpe 3–5 hrubě (karta v2F) | abstrakt + karta |
| Ni, Pearson, Poteshman, White 2021, RFS 34(4) 1952–86 (https://econpapers.repec.org/RePEc:oup:rfinst:v:34:y:2021:i:4:p:1952-1986.) | Rebalancování zajištění tvůrců trhu zvyšuje volatilitu a pravděpodobnost velkých pohybů (nezávisle na informaci). Čísla jsem neviděl (placený časopis) | jen abstrakt, sekundární zdroj |
| Pearson, Poteshman, White (2006/21) (karta v2F) | Záporná gamma → vyšší volatilita další den, t −7,6 | karta |
| SqueezeMetrics GEX white paper (karta v3T) | Nejvyšší kvartil GEX: SD SPX 0,55 % vs 0,85 %. Marketingový dokument, bez období vzorku | karta |
| Baltussen, Da, Soebhag 2026 (karta v2F) | Na úrovni trhu na konci dne momentum; autoři: po nákladech možná nevyužitelné | karta |
| arXiv 2608.03703 „Preying on Leveraged ETFs“ | Snippet: rebalancování LETF je vždy po směru pohybu, vykonává se v closing auction. Tvrzení o Koreji 2026; **neověřeno, jen úryvek** | snippet |
| NEPŘEČTENO: Cheng & Madhavan 2009, Ivanov & Lenkey, Barbon & Buraschi „Gamma fragility“, studie o 0DTE | Hledání o 0DTE nic nenašlo (limit vyčerpán, druhý dotaz neproběhl). Mezera | nic |

# Zdroj peněz S14
Typ: **nucený účastník** (dealeři s krátkou gammou a LETF musí dokupovat po růstu / dopředávat po poklesu, bez ohledu na cenu), ne chyba lidí. To je silnější než čistá anomálie. Slabiny: (1) NGE je jen proxy (předpoklad, že investoři prodávají cally a kupují puty), (2) LETF efekt podle Barbon a kol. slábne, (3) 0DTE od 2022+ mění profil gammy; tohle jsem nenašel doloženo, jen ODHAD. (4) Baltussen netestoval náklady. Moje čtení S14: hrubý zisk 5 bp/obchod OOS vs. 1,3 bp IS souhlasí s režimem, ale důkaz to není.

# Testovatelné filtry (jen předregistrace, netestoval jsem)
**F1 – záporná gamma dealerů.** Pravidlo: S14 obchoduje jen v den D, když GEX z konce dne D−1 < 0 (jinak flat). Žádný nový parametr kromě prahu 0.
- Data zdarma: ANO, https://squeezemetrics.com/monitor/static/DIX.csv (sloupce date, price, dix, gex; ověřeno 21. 12. 2026: 3 933 řádků, 2011-05-02 až 2026-12-18). Podmínky použití stránky jsem nečetl, před trvalým použitím zkontrolovat. Je to GEX pro S&P 500, ne NQ (proxy).
- Dnů s GEX<0: 353 z 3 933 (~9 %); po letech 2019: 18, 2020: 31, 2021: 16, **2022: 104**, 2023: 23, 2024: 1, 2025: 9 (vlastní spočet z CSV). Filtr by nechal ~200 dnů v OOS, a většina v 2022. **Nízká síla testu a riziko, že jde o 1 rok**; S14 mělo v 2022 Sharpe 2,03, což to podporuje, ale v 2023–24 filtr skoro nic neobchoduje, kde S14 vydělalo nejvíc (2,56 / 1,96). To je varování, že filtr S14 spíš zničí.
- Očekávaný efekt (ODHAD): v ~10 % dnů vyšší zisk na obchod, celkový Sharpe nejspíš ne vyšší; užitečné spíš jako **zesílení velikosti** (např. ×1,5 při GEX<0), ne jako vypnutí.

**F2 – velký pohyb dne před 15:30 (proxy toku LETF).** Pravidlo: obchodovat jen když |výnos od včerejšího close do 15:30 ET| ≥ medián za posledních 250 dnů. Rebalancování LETF roste s kvadrátem denního pohybu (obecně známý vzorec L·(L−1)·AUM·r², [Z PAMĚTI – ověřit v Cheng & Madhavan]).
- Data zdarma: ANO, vlastní NQ 1m, nic nestahovat. 1 parametr (percentil).
- Očekávaný efekt (ODHAD): S14 pásmo šumu už vybírá dny s pohybem, takže překryv je velký a přínos malý; úplně nový podnět to nedává. Spíš test, zda S14 je jen volatilitní filtr.

# Nedostupná data
- Cboe VIX/VIX9D CSV: cdn.cboe.com vrátil 307 přesměrování (nezkoušel jsem dál). Cboe totalpc.csv (put/call) stáhnout šlo (200). FRED: 403 přes proxy. Pro filtr nepotřebné.
- Opční řetězce pro vlastní GEX NQ: zdarma historicky ne (ODHAD, neověřeno).

# Zahozeno
- DIX (dark pool index) jako filtr: žádná recenzovaná podpora, Confirm Signal test autor odvolal (karta v3T).
- Vlastní výpočet GEX z Deribit: pro NQ nesmysl.

# Otevřené otázky
- Čísla Baltussen tab. 7 ověřit v PDF před předregistrací.
- Dohledat 0DTE a LETF 2023–26 (nepodařilo se), Cheng & Madhavan, Gamma fragility.
- Test F1 jen jako rozdělení výsledků IS/OOS S14 podle znaménka GEX (bez ladění prahu), holdout 2025-12+ nechat zamčený.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]] · [[Mapa/Strategie/S27|S27]]
- **Témata:** [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Momentum|Momentum]]
<!-- /souvisi -->
