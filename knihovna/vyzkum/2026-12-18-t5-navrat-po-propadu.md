# T5: Krátkodobý návrat ceny po prudkém propadu indexu (ES/NQ, zlato, měny)
Datum: 2026-12-18. Role: Quant researcher. Hloubka čtení: jen abstrakty a snippety, žádné PDF celé.

## 1. Závěr pro Duye
Akademický efekt „poskytování likvidity“ (Nagel 2012) je dokázaný hlavně pro **akcie v průřezu** (long poražení, short vítězové, dolarově neutrální), ne pro index/futures. Pro ES/NQ existuje jen slabší důkaz („po velkém propadu je zisk vyšší než průměr“) a ten je z velké části z dob před 2010 a hlavně bez nákladů v bp.
Nejlepší kandidát: **jednoduchý denní event-study test na NQ/ES: long po dni s poklesem ≤ −2σ a VIX nad percentilem, držení 1–5 dní**, jen jako rychlý hrubý test (levný, data už máme). Je to ale málo obchodů (desítky za 15 let), takže na FTMO 6 měsíců nestačí jako samostatná strategie; vhodné spíše jako doplněk/filtr.
Doporučuji: nejdřív spočítat hrubý průměr a počet událostí na NQ 2010–2026 (hodina práce), a až při hrubém zisku ≥ 6 bp na obchod (3× náklady NQ) jít dál.

## 2. Co jsem hledal
- 6 dotazů přes `hledej_studie.py` (+arXiv) a 1 WebSearch; 2 stažení selhala (NBER, newyorkfed: host zablokovaný, nutno povolit v síti). Přečteno: abstrakty/snippety ~10, celé 0.
- Interně: MOZEK.md sekce 5, karta v2H (De Nicola: fade ≥3σ na BTC 1–2 h, hrubě 0,49 % při 3σ; prahy zvoleny libovolně; netestováno jako H6 na denních indexech).

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt |
|---|---|---|---|---|---|---|---|
| Nagel „Evaporating Liquidity“: reverzní zisk roste s VIX | NBER/RFS 2012, abstrakt (nenačten celý) | Nucení/averzní poskytovatelé likvidity, kteří stahují nabídku | Čísla v abstraktu nejsou; **[Z PAMĚTI – ověřit]** podmíněný Sharpe extrémně vysoký při VIX>30, ale je to průřez akcií, ~1000 titulů | Autor sám; po 2012 neověřeno mnou | akcie CRSP (placené), ne ES/NQ | Nelze přímo (shorty akcií, CFD) | Princip OK, přenos na index nepotvrzen |
| Index-level mean reversion po velkých propadech (Dunis, Laws, Rudy 2011, J. Asset Mgmt) | ideas.repec (jen název, sekundární) | Panika, nucení prodejci | Neznámé (nenačteno) | 2011 → riziko vymizení | S&P indexy; my máme NQ 1m | Ano, denní swing | Číst původní; zatím neověřeno |
| Short-term reversal v krypto, premie předpovídaná VIX/crash risk | J. Banking & Finance 2025 (abstrakt) | Poskytovatelé likvidity v panice | Neznámé | Mimo akcie = jiný trh, nová studie | Binance | Ano | Zajímavé pro BTC; ale BTC intradenně už padlo |
| Short-term momentum/reversal podle obratu (Medhat & Schmeling 2021, RFS) | abstrakt | Nízký obrat = reversal, vysoký = momentum | Přežije náklady (podle abstraktu), akcie | US + mezinárodně | akcie | Ne přímo | Jen filtr: reversal je silnější při nízkém obratu |
| Hedging demand a intradenní momentum (Baltussen 2021, JFE) | abstrakt | Short-gamma hedgeři | Neznámé | Mnoho trhů | futures | Ano | Už pokryto S11, nepřináší nic |
| Anekdotická statistika (E*Trade, LPL přes Money) | web, sekundární | – | Po −4 % dni je 3měsíční výnos kladný jen v 55,5 % případů | většina před 2010 | – | – | Slabý důkaz, jen naznačuje „není to jistota“ |

## 4. Nejlepší kandidát: denní fade extrémního propadu na NQ/ES
- Pravidlo (NAVRŽENO MNOU, ne převzato ze studie; ODHAD parametrů): signál = denní close-to-close ≤ −2σ (σ z 60 dní) a VIX > 25; long na close, výstup po 1/3/5 dnech nebo při návratu nad předchozí den. Stop dle rizika FTMO.
- Předpoklady/slabiny: (a) velmi málo událostí (ODHAD 10–25 za rok jen v krizových letech 2020, 2022, 2025, jinak ~0–3) → statistika slabá; (b) 2020 a 2022 dominují; trend po propadu (2008, 2022) může být delší než 5 dní; (c) FTMO denní limit 5 % a gapy přes noc; (d) Caporale vs. De Nicola už ukázal konflikt momentum × reverze, tj. znaménko záleží na režimu.
- Future work (podle abstraktů): Nagel navrhuje VIX jako časovač; Baltussen/Bysik směr „podmínit stavem trhu“. Rozšíření: podmínit signál na gamma/VIX term structure (kontango→ návrat, backwardation→ pokračování), na zlato/FX nepřenášet bez vlastního důvodu (u nich není hlavní nucený prodejce).
- Rychlá kontrola, co spočítat jako první: průměr hrubého výnosu v bp po signálu (1,3,5 dní) vs. bezpodmíněný průměr, počet nezávislých událostí (shluky v 1 krizi počítat jako 1), bootstrap po epizodách. Práh: ≥ 6 bp/obchod hrubě na NQ (náklady ~2 bp) a pozitivní ve ≥ 3 samostatných epizodách. Pokus počítat do deflated Sharpe.

## 5. Zahozené
- Akciový průřezový reversal (Nagel, Medhat): vyžaduje stovky akcií, shorty, placená data → mimo náš rozsah.
- Intradenní reverzace 1–2 h na NQ: padá na nákladech (S10/S11 poučení).
- Zlato/měny: nenalezen žádný zdroj s nuceným prodejcem; netestovat dřív než NQ.
- Disertace Vaasa 2026 (S&P100 akcie): jen akcie, nečteno.

## 6. Otevřené otázky
- Přečíst celé Nagel 2012 (NBER blokován; zkusit povolit host nebo arXiv/SSRN kopii) a Dunis et al. 2011, hlavně tabulky počtu pozorování.
- Zjistit, zda efekt po velkých propadech nezmizel po 2015 (neověřeno, nemám zdroj).
- Je počet událostí pro FTMO vůbec dostatečný (pravidlo minimálních obchodních dnů)?

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S33|S33]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje:** [[MOZEK|MOZEK]]
<!-- /souvisi -->
