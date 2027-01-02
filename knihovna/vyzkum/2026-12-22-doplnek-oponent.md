# Doplněk k S14f – téma OPONENT (útok + řešení mimo zajeté koleje) – 2026-12-22

## 1. Závěr (3 věty)
1. **Ztráty v klidných dnech jsou tvar výplaty S14f, ne díra, kterou jde zalepit:** stejný obrázek dá i pásmo šumu na čistě náhodné ceně bez jakékoli výhody, a „zrcadlo“, které v klidných dnech vydělává, má nulový Sharpe ještě před náklady.
2. **Nová strategie pro klidné dny: 0 kandidátů.** Klid jde předpovědět slušně, ale S14f v předpovězeném klidu podle všeho neprodělává tak, aby se vyplatilo dny vynechat.
3. **Vsadil bych na S14f beze změny a rozpočet na opakovaný pokus po sobě**; levnější provedení je druhé v pořadí a dá zhruba tolik co nezávislá strategie se Sharpe 0,34–0,39.

## 2. Co jsem prošel
- ~35 dotazů OpenAlex, 17× WebSearch, 9 otevřených stránek, 6 abstraktů z Crossref. Žádný backtest, žádné výnosy z našich dat. Všechny simulace níže jsou na **umělých číslech**.
- **Čteno z větší části:** Zarattini, Aziz, Barbon, *Beat the Market* (verze 2/2025, hlavní text a celý dodatek Q1–Q25; [PDF](https://alexandria.unisg.ch/server/api/core/bitstreams/a99aba00-f967-49b3-aceb-f544dc386e0b/content)). **Části:** Febo 2026 (abstrakt + kap. 11), Dao a kol. 2016 (kap. 2), Vilkov (oprava chyb a tabulka nákladů v repozitáři, ne článek). **Ostatní jen abstrakty.** „(repo)“ = převzato z našich dřívějších rešerší.
- FundingPips: oficiální stránky vracejí 403/429, neobcházel jsem. Jejich pravidla znám jen z výtahů vyhledávače z domén fundingpips.com, **před jakýmkoli rozhodnutím ověřit**.

## 3. Proč je „vydělávej v klidných dnech“ past (nejdůležitější část)
- **Rovnice:** zisk trendového pravidla = λ/2 · [(pohyb od začátku do konce)² − součet čtverců dílčích pohybů] ([Dao a kol., rov. 7](https://arxiv.org/abs/1607.02410)). Malý pohyb open→close tedy znamená ztrátu z definice.
- **Pokus na umělých datech** (náhodná procházka, kolísavá volatilita, pásmo 14 dní, kontrola po 30 min, 1 % denní vol, přepočteno na 1 990 dní):

| | nejklidnějších 77 % dní | největších 9 % dní | Sharpe |
|---|---|---|---|
| Pásmo šumu bez výhody | −446 p. b. | +333 | 0,03 |
| **Zrcadlo (opačné pozice)** | **+448** | záporné | **−0,01**; 60 % ziskových dnů, šikmost −1,1, nejhorší den −7,4 % |
| Pro srovnání S14f (zadání) | −228 | +257 | ~1,0 |

- **Tabulka v zadání třídí dny podle výsledku, který v 16:00 neznáme.** Bod 2 brány („vydělává, když S14f ztrácí“) proto splní i strategie bez výhody. Sám o sobě nic nedokazuje, rozhodovat má bod 3 (lepší společný účet).
- **36 % ztrátových měsíců je normální pro tento Sharpe.** Teorie Φ(−S/√12): Sharpe 1,0 → 38,6 %, 1,23 → 36,1 %, 1,33 → 35,1 %. Autoři studie mají ve vlastní tabulce 2007–2024 73 z 212 měsíců = 34,4 % při Sharpe 1,33.
- **Co by to spravilo:** na 30 % ztrátových měsíců je potřeba společný Sharpe 1,82, tedy druhá nezávislá strategie se Sharpe ~1,3 (lepší než S14f). Strategie se Sharpe 0,5 sníží 36,1 jen na 35,1 %.

## 4. Část A: proč tyto strategie selhávají
| Důvod | Důkaz |
|---|---|
| Hrubý zisk pod náklady | MNQ, 14 rodin signálů: 0,07–1,50 b hrubě proti 2 b nákladů ([Mesfin](https://doi.org/10.2139/ssrn.6709401), repo). Naše S26: hrubě +0,024 R, čistě −0,009 R |
| Zrcadlo S14f | Na stejném trhu a ve stejném čase nemůže vydělávat pokračování i návrat. Návrat musí hledat jiné měřítko (minuty), kde náklady převáží |
| Prémie za likviditu je v **neklidu**, ne v klidu | Zisk z krátkodobých obratů roste s VIX ([Nagel](https://doi.org/10.3386/w17653), abs.) |
| Skoky | Krátký VIX 5. 2. 2018: −99,4 % za den ([Akula](https://doi.org/10.5281/zenodo.23355138), repo). 8/2007: simulovaný tvůrce trhu ztrácel v týdnu, kdy se hromadně zavíraly pozice ([Khandani, Lo](https://doi.org/10.1016/j.finmar.2010.07.005), abs.) |
| Prodej opcí na den po nákladech nic | Vilkov (S&P 0DTE) 8/2026 opravil chybu: spread počítal 100× menší. Po opravě **žádná struktura nemá významně kladný čistý Sharpe** ([KNOWN-ISSUES](https://github.com/vilkovgr/0dte-strategies/blob/main/KNOWN-ISSUES.md)). Abstrakt na SSRN stále tvrdí opak |
| Slábnutí | Po publikaci −58 % ([McLean, Pontiff](https://doi.org/10.1111/jofi.12365)); 215 bankovních strategií: medián −73 % Sharpe naživo ([Suhonen a kol.](https://doi.org/10.3905/jpm.2017.43.2.090)); párové obchody 91 → 38 bp/měs. po nákladech, od 2009 méně příležitostí ([Rad a kol.](https://doi.org/10.1080/14697688.2016.1164337)) (vše abs.) |
| Výběr vítězů | 888 algoritmů: Sharpe z backtestu skoro nepředpovídá budoucnost, R² < 0,025 ([Wiecki a kol.](https://doi.org/10.3905/joi.2016.25.3.069), abs.) |
| Retail a prop | 97 % vytrvalých denních obchodníků v Brazílii prodělalo ([Chague a kol.](http://www.repec.eae.fea.usp.br/documentos/Chague_Losso_Giovannetti_47WP.pdf), abs.); retail na 0DTE ztrácí ([Beckmeyer a kol.](https://doi.org/10.2139/ssrn.4404704), abs.); 29 z 31 prop smluv má pro srovnávacího obchodníka záporné očekávání ([Lim](https://doi.org/10.2139/ssrn.7184138), abs.) |

**Typický falešný vítěz:** úspěšnost 60 %+, hladká křivka, záporná šikmost, plnění limitem „na dotek“, dny vybrané podle toho, jak dopadly.
Učebnicový případ na NQ: návrat do value area vyšel +0,19 ATR, protože vzorek víc vážil dny, kdy se cena vrátila; po opravě **−0,06 ATR** ([Febo](https://doi.org/10.5281/zenodo.23224047), kap. 11.4).

### 10 zabíjecích testů (prahy jsou můj ODHAD, pokud není zdroj)
1. **Náhodná cena:** totéž pravidlo na zamíchaných minutách téhož dne, 1 000×. Skutečný hrubý výsledek nad 95. percentilem.
2. **Náklady:** hrubě ≥ 3× náklady. US100: 0,55 bp + skluz 0,18 bp = 0,73 → **≥ 2,2 bp/obchod**; EURUSD ≥ 1,7 bp; zlato ≥ 3,9 bp.
3. **Limitní příkaz** platí za splněný, jen když cena projde aspoň o 1 spread dál. Ztratí se nejvýš třetina zisku.
4. **Pořadí v minutě a zpoždění:** stop vždy před cílem zůstane v plusu; vstup o 1 minutu později ubere nejvýš 30 % Sharpe.
5. **Umělý krach:** přidat 1 den ročně s pohybem 5σ proti pozici a skluzem přes stop. Rok zůstane kladný, denní ztráta < 3 %.
6. **Skrytý prodej volatility:** denní šikmost ≥ −0,5 a nejhorší den ≤ 4× denní vol. Úspěšnost > 65 % se šikmostí < −1 = zamítnout.
7. **Po zveřejnění:** čistý Sharpe v letech po publikaci ≥ 50 % předchozího; po škrtu hrubého zisku o 58 % je čistý stále > 0.
8. **Odebrání:** v plusu bez 10 nejlepších dnů, bez nejlepšího roku **a bez dnů s VIX > 30** (jinak to není strategie pro klid).
9. **Počet pokusů:** deflated Sharpe ≥ 0,95 při N ≥ 212 + všechny nové varianty. Pozor na sílu: za 7 let je chyba Sharpe ±0,38, takže hodnotu 0,5 od nuly nerozeznáme.
10. **Společný účet:** S14f + kandidát o ≥ 0,05 Sharpe lepší, párový bootstrap p < 0,10, korelace ≤ 0,2, ztrátových měsíců ne víc. Tabulku klidných dnů jako důkaz nepřijímat.

## 5. Část B: nečekaná řešení
| # | Řešení | Kdo platí | Přínos | Hlavní slabina | Známka |
|---|---|---|---|---|---|
| 1 | Předpověď klidného dne | nikdo, jen filtr | asi 0 | předpoví velikost, ne trendovost | D |
| 2 | Levnější provedení | ušetřený spread | +0,045–0,057 Sharpe | důvěryhodnost firmy | B− (náklad), D (firma) |
| 3 | Krátké opce u brokera | kupec pojistky | po nákladech záporný | ocas, nejde na FTMO | E |
| 4a | Opakovaný pokus **po sobě** | firma nese ztrátu nad poplatek | do roka 57 → 72 % (umělá data) | i bez výhody 42 % | **B** |
| 4b | Dva účty s posunem | totéž | 18 měs.: 63 → 76–79 % | dva poplatky, horší než 4a | C |
| 5 | Výnos bez ceny | viz níže | zanedbatelný | chce vlastní kapitál | D |
| 6 | Jiná exekuce | – | 0 až záporný | už zkoušeno | D |

### (1) Jde předpovědět klid? Rozpětí ano, |open→close| jen málo
- Naše NQ 2012–2018: log-HAR vysvětlí 59 % ln RV, ale jen **12,8 %** ln|open→close|, s nocí 14,2 % (`docs/vol-har-kontrola.md`). GEX vysvětlí 10,9 % zítřejšího absolutního pohybu ([Mathurawale](https://doi.org/10.2139/ssrn.7718000), repo).
- **Strop:** i při dokonalé znalosti denní volatility vyjde ~22 %. Šum ln|open→close| má směrodatnou odchylku 1,11, ln rozpětí jen 0,29 (výpočet; důvod, proč se vol měří z rozpětí: [Alizadeh a kol.](https://doi.org/10.1111/1540-6261.00454)). Lepší model tedy moc nepřidá.
- Upravený VIX1D je pro S&P přesnější než HAR ([A New Star Is Born](https://doi.org/10.1002/fut.70023), abs.), pro Nasdaq nedoloženo. Asie + Londýn zvednou R² ranního rozpětí NQ 0,245 → 0,356 ([Sodikov](https://doi.org/10.1016/j.finr.2026.100192), abs.). Dny zpráv nám v S14c nic nepřidaly.
- **Třídění dnů (umělá data):** AUC ~0,69, s dokonalou volatilitou 0,78. V pětině dnů s nejklidnější předpovědí je klidných ~92 % (základ 77 %).
- **Přesto filtr nepomáhá:** v umělém trhu s výhodou velikosti S14f byla tato pětina stále mírně v plusu (+0,04 %/den) a její vynechání snížilo Sharpe **1,23 → 1,13**. Hrubý propočet z tabulky v zadání (stálý zisk v každém pásmu) říká opak: −0,09 %/den. Rozhodla by jen data.
- Skutečné stopy jsou smíšené: autoři mají Sharpe 1,5 ve všech dnech a 3,5 při VIX > 40, ale naše V4 (úzký den) a V5 (živé ráno) na cizích trzích neprošly. Poměr HAR/σ14 zkoušen nebyl; kdyby, tak jen na cizích trzích. Šance ODHAD 10 %.

### (2) Levnější provedení
Sklon z `docs/test-s32.md` a MOZEK §5.2: náklad 0,975 → 0,375 b/stranu = Sharpe 1,23 → 1,35, tedy **0,2 Sharpe na 1 bod/stranu**.
| Kde | Tam i zpět bez skluzu | Sharpe proti FTMO | Poznámka |
|---|---|---|---|
| FTMO US100 | 1,45–1,57 b | 0 | měřeno |
| FundingPips NAS100 | 1,00 b ([propspread](https://www.propspread.com/live), 22. 12.) | +0,045–0,057 | jako nezávislá strategie se Sharpe 0,34–0,39 |
| Topstep MNQ | 1,22 USD = 0,61 b ([Topstep](https://help.topstep.com/en/articles/8284213-commissions-and-fees)) + spread 0,25–0,5 b (ODHAD) | ~+0,05 | 1 NQ ≈ 556 000 USD, na 100k moc velký; s MNQ se **0,375 b/stranu z našich testů nedosáhne** |
| FTMO Futures 100k Growth | poplatek za kontrakt nenalezen | ? | cíl 6 %, ale [klouzavý limit 3 %](https://ftmo.com/en/futures/trading-objectives-and-rules/): šance do roka 47 % proti 57 % u CFD (umělá data, Sharpe 1,0) |

- **Limitní příkazy ne:** u ORB na akciích výhoda zmizela (−0,016 %), plnily se hlavně neúspěšné průrazy ([Elangovan](https://doi.org/10.5281/zenodo.25454711), repo).
- **FundingPips, pravidla (výtahy):** 2-Step cíl [8 % + 5 %](https://fundingpips.com/2-step-standard), pevný limit 10 %, denní 3 nebo 5 %; [jen vlastní robot s dokladem autorství](https://help.fundingpips.com/en/articles/8536000-what-are-the-forbidden-strategies); na výplatním účtu lze odečíst zisk z obchodů ±5 min kolem zpráv; páka na indexy 1:20, na výplatním účtu nad 0,5 lotu 1:5.
- **Důvěryhodnost:** 14. 2. 2024 [ze dne na den zastavili službu](https://www.financemagnates.com/forex/exclusive-havoc-in-prop-trading-sector-as-funding-pips-stops-services/), když je odpojil jediný broker; asi za týden přešli na jinou platformu. Za 2025 sledováno [~97 mil. USD výplat](https://financemagnates.com/forex/prop-firm-match-tracked-about-325-million-in-payouts-to-traders-in-2025). [WikiFX](https://www.wikifx.com/en/newsdetail/202607225914883591.html) je vede jako neregulované, na [Forex Peace Army](https://www.forexpeacearmy.com/community/tags/fundingpips/) jsou stížnosti na zamítnuté výplaty (jednostranné, neověřené). Poslední tři údaje jen z výtahů vyhledávače.
- **Účet:** snazší cíle a spread zvednou šanci do roka 72 → 82 % (umělá data). To smaže už **~12% riziko, že firma nevyplatí**. Moje riziko je 10–25 % (ODHAD) → výhoda nejistá, nedoporučuji.

### (3) Opce mimo prop – jen koncept
- Myšlenka: S14f je jako koupený straddle, krátký condor jako prodaný. Dohromady by zbyla jen prémie za volatilitu.
- Čísla ([tabulka Vilkova](https://github.com/vilkovgr/0dte-strategies/blob/main/output/tables/0dte_implementable_pnl.tex), 953 dní, S&P, 10:00 → konec dne): prodaný straddle hrubě +0,59 bp, náklady 1,56 bp = **−0,97 bp/den**. Condor/butterfly stojí ~3 bp na čtyřech nohách a prodělává v obou směrech (−3,7 / −2,3 bp).
- FTMO opce nemá. Navíc [zakazuje opačné pozice i přes účty u jiných firem](https://ftmo.com/en/forbidden-trading-practices/), pokud jde o manipulaci. Zajištění u brokera by chtělo předem písemné potvrzení.

### (4) Víc účtů a pokusů v čase (umělá data, FTMO, 1,25/1,00 % vol, Sharpe 1,0)
- Jeden pokus: 57 % do 12 měsíců, 63 % do 18. S opakováním po sobě: **72 % / 88 %**, průměrně 1,5 poplatku.
- Dva účty naráz: 63 % (stejná strategie = stejný osud). Posun o 3 / 6 měsíců: 76 / 79 %, ale vždy 2 poplatky.
- Skutečná čísla projektu jsou nižší (43 → 57 % do roka, `docs/politika-challenge-s30.md`), platí jen rozdíly. FTMO uvádí mezi zakázanými i „account rolling“, takže nekupovat hromadně.
- **Projití není důkaz výhody:** bez výhody vyšlo s opakováním 42 % do roka.

### (5) Výnos, který nesouvisí s cenou
- **FTMO:** poplatek se vrací s první výplatou, výplata od 14. dne po prvním obchodu, podíl 80 → 90 % ([FTMO](https://ftmo.com/en/faq/how-do-i-withdraw-my-profits/)). Už je v plánu; ztráta je omezená na poplatek.
- **Krypto cash-and-carry:** platí ho drobní investoři, kteří chtějí páku ([BIS 1087](https://www.bis.org/publ/work1087.htm), abs.). Chce vlastní kapitál a riziko burzy, vysoká prémie předpovídá pády. Pro prop účet nepoužitelné.
- Úroky z rezervy a provize za doporučení: legální, ale nic z toho neřeší výsledek účtu.

### (6) Méně obchodů v klidu přes exekuci
- **Širší pásmo (×1,5):** u autorů Sharpe 1,55 proti 1,35, jenže vybráno zpětně. U nás 28 dní/1,25 pomohlo 2013–18, od 2019 bylo horší (S14g).
- **Stop jen na VWAP:** obchodů 7 964 → 6 728, ale Sharpe **1,35 → 1,17**. Méně obchodů tedy neznamená lepší výsledek.
- **Kontrola po 15 / 60 minutách:** V7 a V8 neprošly (S32).
- **Vstup stop příkazem:** ORB na NQ po přehrání na minutách 0,149 → 0,071 R (Klinger, repo).
- **Delgado** ([SSRN 7323419](https://doi.org/10.2139/ssrn.7323419), abs.): ze 129 pokusů (filtry, stropy počtu obchodů, zámky zisku) přežila jen malá část, PBO 38–41 % (repo). **Paz:** po 5/2024 Sharpe 0,39. Klidné dny samostatně nerozebírá ani jeden abstrakt.

## 6. Kandidáti a zahozené
**Kandidát na strategii: žádný.** Doporučení k procesu: test 1 a 10 přidat do brány pro všechna témata; bod 2 brány brát jen jako popis.
- Fade / range trading NQ v čekaném klidu: zrcadlo S14f, navíc obsazeno druhým vláknem.
- Filtr klidných dnů: v umělém trhu Sharpe snížil. Krátká volatilita a condor: náklady a ocas.
- FundingPips: úspora menší než riziko firmy. FTMO Futures: klouzavý limit 3 %. Dva účty naráz: stejný osud.

## 7. Kdybych sázel vlastní peníze
**S14f beze změny na FTMO, rozpočet na 2 pokusy po sobě, začít až po paperu.** Důvod: opakování přidá ~14 p. b. šance do roka, víc než cokoli jiného tady, a nepotřebuje novou výhodu.
- Aspoň jedno projití do 12 měsíců: **~50 % (ODHAD)**. Projekt počítá 57 %, srážka je za slabý poslední rok (9/2025–8/2026 Sharpe 0,15).
- Že kterákoli strategie „pro klidné dny“ projde zamčeným testem: **~5 % (ODHAD)**. Nezávislá strategie na jiném trhu: ~10–15 % (ODHAD).
- Co by mě přesvědčilo o opaku: kandidát, který projde testy 1, 2 a 10 na trhu, který jsme neviděli.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]]
- **Zmiňuje:** [[docs/vol-har-kontrola|Předpověď volatility seance NQ (9:30–16:00 NY), jen data do 31. 12.…]] · [[docs/test-s32|Test S32: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)]] · [[docs/politika-challenge-s30|Politika velikosti sázky pro challenge: závěr (22. 12. 2026)]]
<!-- /souvisi -->
