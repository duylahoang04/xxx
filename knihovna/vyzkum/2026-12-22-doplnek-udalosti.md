# Doplněk k S14f – téma UDÁLOSTI (Fed, makrodata, ECB, aukce, výsledky, svátky) – 2026-12-22

## 1. Závěr
1. **Nula kandidátů k testu.** Žádná plánovaná událost nemá po zveřejnění výnos, který by byl průkazný a zároveň přežil náklady a swap FTMO.
2. Nejtvrdší důkaz (Knox a kol. 2025): ze 45 amerických zpráv (10/1996–2024) nemá po opravě na počet pokusů průkaznou prémii **ani jedna**. Bez opravy vycházejí NFP, Fed a ISM přes +15 bp,
   ale v letech 2010–2024, tedy po vzorku původní studie, zbylo u Fedu a NFP jen +5 až +7 bp, neprůkazně.
3. „Kalendářní portfolio“ bez expirací by bylo v trhu asi 60 dní ročně, se Sharpe **0,2–0,5 (ODHAD)**. Většinou je to jen převlečený long akcií, takže S14f by zvedlo nanejvýš z 1,0 na ~1,1.

Expirace opcí je zpracovaná v `2026-12-22-doplnek-volatilita.md` (K1, K2). Tady jsou k ní jen tři doplňky v kap. 6.

## 2. Co jsem prošel
- Asi 22 dotazů přes `hledej_studie.py`, 25 přímých dohledání v OpenAlex, 29 webových hledání. Repo: MOZEK §5.2, kalendářní a „rok 2026“ rešerše.
- **Skoro celé (bez tabulek):** Kurov, Wolfe, Gilbert 2020. **Části (kapitoly a tabulky):** Knox & Vissing-Jorgensen (FEDS 2026-023), Knox a kol. 2025, Hu-Pan-Wang-Zhu 2021 (dále HPWZ),
  Lou-Yan-Zhang (WP 2011), audit Flores Rangel, Ernst a kol. 2021 (úvod), Arif-Da-Lin 2025 (úvod). Asi 15 prací jsem otevřel aspoň zčásti.
- **Jen abstrakt (abs.) nebo web:** vše takto označené. SSRN vrací 403, použil jsem kopie autorů a konferencí.
- Žádný backtest a žádný pohled na výnosy v našich datech. Kap. 5 je jen aritmetika z publikovaných čísel.

## 3. Pravidla FTMO kolem zpráv (ftmo.com, ověřeno 22. 12. 2026)
- Omezení ±2 min kolem zpráv neplatí pro Swing ani pro Challenge/Verification ([FAQ zprávy](https://ftmo.com/en/faq/can-i-trade-news/)).
- **Pozor, oprava našeho zadání.** Zakázaný „gap trading“ má dvě podmínky spojené slovem **„or“**, ne „a zároveň“ ([zakázané praktiky](https://ftmo.com/en/forbidden-trading-practices/)):
  otevírat obchody (1) „when major global news, macroeconomic events, or corporate reports or earnings are scheduled“ a mohou trh ovlivnit, **nebo** (2) dvě hodiny a méně před zavřením trhu na aspoň dvě hodiny.
- Swing sice zprávy dovoluje, ale jen „provided you avoid Forbidden Trading Practices“ ([FAQ Swing](https://ftmo.com/en/faq/ftmo-swing-account-type/)).
- Můj výklad: strategie, která vstupuje *právě kvůli* Fedu nebo NFP, je v šedé zóně. Před jakýmkoli nasazením by to musela písemně potvrdit podpora FTMO.

## 4. Tabulka kandidátů
Náklad „přes noc“ = spread ~0,8 bp (ODHAD) + swap US500 ~2,6 bp = **~3,4 bp**. Klidné dny: žádné z pravidel není na klid vázané.

| Pravidlo | Zdroj | Kdo platí | Hrubě vs. náklady | Po zveřejnění | Ročně | Skrytý ocas | Data | Známka |
|---|---|---|---|---|---|---|---|---|
| Long US500 den před Fedem | [Lucca & Moench](https://libertystreeteconomics.newyorkfed.org/2018/11/the-pre-fomc-announcement-drift-more-recent-evidence.html), [FEDS 2026-023](https://www.federalreserve.gov/econres/feds/files/2026023pap.pdf) | nejasné; spíš série dobrých zpráv než odměna za riziko (opce naceňují jen 1–2 bp) | 49 bp (1994–2011) vs. 3,4 | ~20 bp v noci před (4/2011–2023); za 24 h proti běžnému dni +16 bp, **t 1,5** (tab. 4); [Kurov a kol.](https://doi.org/10.1016/j.frl.2020.101781): po 2015 v podstatě pryč; HPWZ 2012–18: 4 bp (t 0,7) | 8 | noční mezera | ES 1m (viděné) | D |
| Long US500 noc před NFP, ISM a HDP, výstup 5 min před zprávou | [HPWZ, JFE 2021](https://en.saif.sjtu.edu.cn/junpan/PreAnn_20210728.pdf) | odměna za nejistotu před zprávou | NFP 10,1 / ISM 9,1 / HDP 7,5 bp vs. 3,4 | 2012–18: 7,0 bp (t 2,3); [audit 2022–24](https://zenodo.org/records/25365799): **4,1 bp (t 0,6; n=72)** | 36 | nejhorší noc −287 bp (24. 2. 2022) | ES 1m (viděné) | D |
| Long index v den makrodat (CPI, NFP, Fed) | Savor & Wilson; [Knox a kol. 2025](https://www.aeaweb.org/conference/2026/program/paper/Nny5ieGN) | odměna za riziko | navíc proti běžnému dni | 2010–24: Fed +6,9 bp (t 0,7), NFP +5,2 (t 0,6), **CPI/PPI −10,4 (t −1,2)** | ~44 | plné riziko dne | ES 1m | E |
| Long DAX/EU50 den před ECB | [Quantpedia](https://quantpedia.com/uncovering-the-pre-ecb-drift-and-its-trading-strategy-applications/) (vlastní výzkum, bez t-stat. a bez testu mimo vzorek) | neví se | 3,63 %/rok ≈ 45 bp na obchod vs. ~2,5 | jiná studie v naší knihovně: po 2018 mizí; Brusa a kol. (abs.): prémie jen u Fedu | 8 | plné riziko dne | DAX 1m (viděné) | D |
| Long S&P 5 dní po aukci 2letých dluhopisů | [Lou, Yan, Zhang, WP 2011](https://www.fmg.ac.uk/sites/default/files/publications/DP684.pdf) | tlak emise na dealery (nucený) | po − před aukcí: +41 bp (t 2,5; 1980–2008) vs. ~13 bp swapu jen za pět nocí po aukci | replikaci na akciích po 2008 jsem nenašel | 12 | týden bez krytí | ES denně | D |
| Long sudé týdny cyklu Fedu | Cieslak, Morse, Vissing-Jorgensen 2019 | neformální komunikace Fedu | +11,5 bp/den (t 3,8; 1994–2016) | **2017–21 obrácené: −12 bp/den** (t −1,8; FEDS 2026-023, tab. 5) | ~120 dní | long akcií | – | E |

## 5. „Kalendářní portfolio“ (vše ODHAD, jen aritmetika z publikovaných čísel)
Předpoklady: čistý zisk = hrubý po slábnutí − náklady; události nezávislé; každá se stejným nominálem.

| Složka | Hrubě bp (dolní / střed / horní) | Kolísání na událost | Ročně | Sharpe (dolní / střed / horní) |
|---|---|---|---|---|
| Noc před Fedem | 4 / 10 / 20 | 63 bp | 8 | 0,0 / 0,3 / 0,75 |
| Noc před NFP, ISM, HDP | 4,1 / 5,4 / 7 | 57 bp | 36 | 0,1 / 0,2 / 0,4 |
| Den před ECB | 9 / 19 / 45 | 182 bp | 8 | 0,1 / 0,3 / 0,7 |
| Den před svátkem | 0 / 7 / 10 | 80 bp | 9 | −0,1 / 0,1 / 0,25 |
| **Celek** | | | **~61 dní** | **0,1 / 0,4 / 1,0** |

- Horní sloupec znamená, že nic nezesláblo, a to odporuje kap. 4. Střed 0,4 navíc nepočítá s výběrem vítězů ani s tím, že všechny složky jsou long akcií. Realisticky **0,2–0,5**.
- Výnos ve středu je ~2,9 % ročně při nominálu 1× účtu. S14f (1,0) + portfolio 0,4, kdyby byly nezávislé: 1,08.
- **Neověřitelné v rozumném čase:** při Sharpe 0,4 je na t = 2 potřeba asi 25 let dat, při 0,5 asi 16. Zamčený test na 3–5 letech by nic nerozhodl.
- Cizí pokus o totéž: Quantpedia (přelom měsíce + Fed + expirace + výplaty, 1993–2019) 9,06 %/rok, propad **24 %** ([popis](https://quantpedia.com/quantpedias-composite-seasonalcalendar-strategy-case-study/)); komunitní verze na QuantConnect má Sharpe 0,49.
- **Mnohonásobné testování:** spojení publikovaných událostí „vysvětlí“ 149 % celé akciové prémie, tedy víc, než existuje. To je výběr vítězů ([Ernst, Gilbert, Hrdlicka 2021](https://aeaweb.org/conference/2022/preliminary/paper/ktNibY2Y)).
  Ghaderi & Seo (Management Science 2026, abs., https://doi.org/10.1287/mnsc.2024.06960): prémie za ohlášení je malá a z velké části štěstí malého vzorku. Klasické kalendářní anomálie od začátku 90. let většinou mizí (NAJEF 2026, abs., https://doi.org/10.1016/j.najef.2026.102653).
  Sullivan, Timmermann, White 2001 (https://doi.org/10.1016/s0304-4076(01)00077-x): text jsem nesehnal, závěr (po opravě na počet pravidel kalendářní efekty neprůkazné) uvádím jen z paměti.

## 6. Doplňky k expiraci (K1 v souboru o volatilitě)
- Novější verze téže studie (2026, jen web autora, https://julianterstegge.com/) uvádí špičku už jen **~10 bp** (dřív ~14) a přesun ≥ 1,5 mld. USD (dřív 3,5–4). Období vzorku jsem nezjistil. Pro K1 je to varování, že efekt slábne.
- Podle obrázku tamtéž běží růst hlavně **od 6:00 Prahy** do 15:30. Vstup ráno místo ve čtvrtek ve 22:00 by ušetřil swap (~2,6 bp z ~5,3 bp nákladů). Je to další varianta, takže +1 pokus.
- Nezávislá podpora krátké nohy: v den kvartální expirace S&P −0,24 % (57 % dnů dolů, t 2,3; 2000–2021, bez nákladů; [Caporale & Plastun](https://www.ifo.de/DocDL/cesifo1_wp9360.pdf)).

## 7. Nejlepší kandidáti
**Žádný.** Nejblíž byla noc před NFP, ISM a HDP: jediná má dost obchodů (36 ročně), recenzovanou studii a průkazný výsledek i v posledním období studie (7 bp, 2012–18).
Po zveřejnění ale zbylo 4,1 bp (t 0,6), po nákladech ~0,7 bp. Navíc nese riziko noční mezery, je v šedé zóně FTMO a ES i NQ už máme prohlédnuté. Test by stál pokus do N a nemohl by dopadnout průkazně.

## 8. Zahozené a proč
- **Obrat po tiskovce Fedu:** návrat trvá ~2 týdny, 8× ročně, R² 6,9 % (Boguth a kol., abs., https://osf.io/zurfk). Arif, Da, Lin 2025: horizont až 2 roky, ne pravidlo.
- **Drift po překvapení (CPI, NFP, Fed):** audit 2022–24 na futures EUR a JPY, držení 60 min: +1,5 bp (t 0,45). HPWZ: hodina po zprávě neprůkazná. Studii na indexech 2020–25 jsem nenašel.
- **Pohyb těsně před zprávou:** asi 40 % reakce proběhne před zveřejněním (Kurov a kol., JFQA 2019, abs.). Je to náskok lepší informace, ne pravidlo.
- **ECB, BoE, BoJ a dalších 8 bank:** žádná prémie 1998–2016 (Brusa, Savor, Wilson 2020, abs.).
- **Aukce → měny a zlato:** studii s pravidlem jsem nenašel. Tlak je v dluhopisech a ty FTMO nemá.
- **Vol-control a CTA toky:** žádná studie s předvídatelným výnosem indexu, jen páková ETF a převažování (uzavřené).
- **Expirace VIX:** FTMO VIX nemá, pravidlo pro S&P jsem nenašel.
- **Výsledková sezóna:** nejlepší pravidlo Quantpedie má Sharpe 0,58, prosté držení SPY 0,77 ([zdroj](https://quantpedia.com/earnings-calendar-seasonality-in-spy-which-month-of-the-quarter-to-own/)). Měsíc držení stojí swap ~9 %/rok. Megafirmy už pokrývá S23.
- **Den před svátkem, dlouhé víkendy:** „decline and reversal“ už v názvu studie (Chong a kol. 2005, abs.); QuantConnect na SPY od 2000 ~1,5 %/rok, Sharpe ~0,27 (web).
- **Volby:** jednou za 2–4 roky, nejde otestovat.
- **VIX +3 body → další den +43 bp (HPWZ, t 2,5):** patří druhému vláknu (nákup po výprodeji).

## 9. Co zůstává otevřené
- Spready US500, US30, JP225, AUS200, EU50 a UK100 na FTMO jsem veřejně nenašel; 0,8 bp u US500 je ODHAD.
- Úplná verze studie o třetím pátku z roku 2026 (SSRN 403): jestli obsahuje roky 2022+, rozhodla by o K1 zadarmo a bez pokusu na našich datech.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]]
- **Zmiňuje:** [[knihovna/vyzkum/2026-12-22-doplnek-volatilita|Doplněk k S14f – téma VOLATILITA (krátká gamma, expirace, VRP) –…]]
<!-- /souvisi -->
