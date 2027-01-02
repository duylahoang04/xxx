---
name: 6-tradingagents
description: TradingAgents (Xiao et al., arXiv 2412.20138v7) – tým LLM agentů (analytici, Býk/Medvěd, 3 risk agenti, fund manager). Zajímavá architektura, ale důkaz o zisku je slabý (3 měsíce, 3 akcie, bez nákladů); nezávislá kontrola ACM 2026 výhodu nepotvrdila. Použít jako inspiraci pro strukturu týmu, ne jako strategii.
---
# TradingAgents (UCLA/MIT/Tauric Research) – přečteno 2026-12-20
Zdroj: `/mnt/project-files/studie/2026-12-20/txt/6-tradingagents.txt`, arXiv 2412.20138v7 (3. 6. 2025), 38 stran. Odkazy „§“ = oddíl studie.

## 1) O čem to je (jednoduše)
Simulovaná obchodní firma z LLM agentů: analytici sbírají data, Býk a Medvěd se hádají, trader rozhodne (buy/sell/hold), tři risk agenti ho „přetlačí“ a fund manager schválí (Obr. 1, §1, §3). Test na denních datech akcií vs. 5 jednoduchých pravidel (§5.1). Studie tvrdí vyšší výnos i Sharpe (§6.1). **Žádné prompty v příloze nejsou** – jen ukázkový log jednoho dne (AAPL, 19. 11. 2024, příloha S1.4, s. 22–38), takže nejde přesně zopakovat.

## 2) Role a průběh debaty
- **Analytici (4):** fundamentální, sentiment (Reddit/X), zprávy, technický (60 indikátorů; §3.1, §5.2). Každý píše strukturovanou zprávu (§4.2).
- **Researchers:** Býk a Medvěd, n kol debaty v přirozeném jazyce; „facilitator“ rozhodne, kdo převládl, a zapíše to strukturovaně (§4.2 III). Počet kol n není uveden.
- **Trader:** čte zprávy a debatu, dá signál + zdůvodnění (§3.3, §4.2 II).
- **Risk tým:** Risky / Neutral / Safe, n kol, facilitátor (§3.4, §4.2 IV; Obr. 5; ukázka s. 35–38).
- **Fund manager:** upraví rozhodnutí podle risk debaty (§4.2 V). V ukázce potvrdí „Buy“ a stop-lossy zmiňuje jen slovně (s. 38).
- **Komunikace:** strukturované reporty v „globálním stavu“, dialog jen v debatách; proti „telefonnímu efektu“ (§4.1).
- **Modely:** rychlé (gpt-4o-mini, gpt-4o) na data, hluboké (o1-preview) na analýzu a rozhodnutí (§4.3). 11 LLM volání + 20 a více volání nástrojů na jednu predikci (pozn. pod čarou s. 12).
- „Reflektivní agent“ se zmiňuje (§6.2, §7), ale **nikde není popsán** – paměť/reflexi z textu převzít nelze.

## 3) Čísla (Tab. 1, §6.1; test 1. 1.–29. 3. 2024)
| Akcie | Výnos CR | Roční AR | Sharpe | MDD | Buy&Hold CR |
|---|---|---|---|---|---|
| AAPL | 26,62 % | 30,5 % | 8,21 | 0,91 % | −5,23 % |
| GOOGL | 24,36 % | 27,58 % | 6,39 | 1,69 % | 7,78 % |
| AMZN | 23,21 % | 24,90 % | 5,60 | 2,11 % | 17,1 % |
Pravidlové strategie (MACD, KDJ+RSI, ZMR, SMA) mají CR −3,2 až +11 %. Autoři sami píšou, že Sharpe 8,21 je „nad očekávaným rozsahem“ a vysvětlují to málo poklesů (pozn. s. 12).

## 4) KRITICKY
- **Délka testu:** ~3 měsíce (§5.1, pozn. s. 12) – jedna tržní situace, žádný bear/chop. Autoři přiznávají: kvůli ceně LLM volání.
- **Počet akcií:** v Tab. 1 jen 3 (AAPL, GOOGL, AMZN); text §5.1 slibuje 5 (AAPL, NVDA, MSFT, META, GOOGL) – nesedí. Výsledky NVDA/MSFT/META chybí (mohly být horší – ODHAD, nelze ověřit).
- **Náklady:** poplatky, spready, slippage ve studii **nejsou zmíněny** (§5, S1.2). „BuySell (True, 0.015)“ v obrázcích je jen popisek grafu, nepovažuji za doklad nákladů. Pro nás zásadní: bez nákladů nic neplatí.
- **Statistika:** žádné opakování, intervaly, test významnosti, žádná druhá doba/OOS. Žádné ladění není popsáno ani vyloučeno. Jeden běh = výnos z náhody nelze odlišit.
- **Vnitřní chyby:** text tvrdí MDD „nepřesahuje 2“ (§6.1.3), ale AMZN má 2,11; v Tab. 1 má ZMR/GOOGL CR −0,58 a přitom Sharpe +2,12 (shodné s SMA); MACD/AMZN chybí. Zvyšuje to nedůvěru k tabulce.
- **Look-ahead LLM:** studie říká „jen data do daného dne“ (§5.1), ale **neřeší, zda model znal test z tréninku**. Použité modely (gpt-4o, o1-preview) mají podle mé znalosti cutoff kolem října 2023 (ODHAD, ve studii není) → leden–březen 2024 by byl mimo trénink. Ale model zná „příběh“ akcií a technologických lídrů (vítězů), výběr AAPL/GOOGL/AMZN je navíc výběr *po faktu* (survivorship). Rizika nelze vyloučit.
- **Výběr výhodných dat:** B&H pro AAPL byl záporný, takže „bít B&H“ je snadné; u AMZN byl B&H 17,1 % a TA je jen o 6 b. b. lepší na jedné akcii.
- **Reprodukovatelnost – nezávislá kontrola** (OpenAlex W7160207772, doi 10.1145/3800973.3801029, ACM 2026; dl.acm.org jsem neotevíral; **jen abstrakt z OpenAlex**): TradingAgents s GPT-4o a Qwen3:30B, Google, 3 měsíce (květen–červenec 2025). Výnos Qwen3 18,1 % ± 2,8 %, GPT-4o 15,8 % ± 4,2 % vs. buy&hold GOOGL 19,1 %, QQQ 17,4 %, dokonalá předvídavost 97 %. **Obě konfigurace pasivní benchmark nepřekonaly**; závěr: LLM obchodní agenti „nezdůvodňují svou složitost“ oproti buy&hold. Výsledek se mezi běhy liší (±3–4 b. b.) = náhodnost samotného systému. Pozn.: kontrola je také jen 3 měsíce a 1 akcie.
- Souvisí: scoping review „Execution Realism and Reproducibility in LLM-Based Trading Systems“ (arXiv 2606.08285, abstrakt z OpenAlex) – říká, že realismus exekuce a nákladů je v oboru slabě standardizovaný.

## 5) UŽITEČNÉ PRO NÁS
**Co zlepšit (konkrétně):**
1. **Strukturované reporty místo dlouhého textu** mezi agenty (§4.1–4.2): každý agent vrací pevnou kartu (nápad, náklady, počet obchodů, verdikt). Šetří tokeny a brání „telefonnímu efektu“.
2. **Facilitátor debaty s pevným počtem kol** a strukturovaným výstupem – u nás to dělá Soudce; zapsat počet kol a vždy zaznamenat, kdo „vyhrál“ a proč.
3. **Tři risk postoje (agresivní/neutrální/konzervativní)** jen jako *vstup pro Risk manažera*, ne místo jeho veta. Hodí se na velikost pozice a stop-loss u FTMO limitů; **veto zůstává tvrdé pravidlo v kódu**, ne názor LLM (fund manager ve studii risk jen „odsouhlasil“, s. 38).
4. **Rychlý vs. hluboký model:** levný model na sběr/formátování, drahý jen na rozhodovací body (§4.3) – sedí na naše „kód = motor, Claude = mozek“.
5. **Opakovat běh vícekrát** (jako ACM kontrola): u každého rozhodnutí LLM zaznamenat rozptyl mezi běhy; kdo nesouhlasí sám se sebou, nemá edge.
6. Ukázkový log (S1.4) jako vzor **auditní stopy** pro deník.
**Co NE:**
- Neprohlašovat výsledky (Sharpe 8) za důkaz; nic z Tab. 1 nekopírovat do očekávání.
- Nezavádět sentiment z Redditu/X a insider data jako zdroj signálu – bez ověření edge, často placené API, pro FX/indexy FTMO nerelevantní.
- Nespoléhat se na LLM jako generátor obchodních signálů (ACM kontrola ho neprokázala); LLM nechat na **kritiku testů** (náklady, přeučení, náhoda – naši 3 zabijáci), ne na predikci.
- Žádná „reflexe/paměť“ z této studie – není popsaná; nevymýšlet si.
- Neplatit za intenzivní LLM volání (11+ volání na rozhodnutí) – u nás 0 Kč.

## 6) Míra přečtení
Přečteno **celé** (všech 2606 řádků / 38 stran: text, Tab. 1, příloha S1 včetně metrik, ukázkových zpráv a debat). Grafy (Obr. 6–7, S1–S4) jen jako textový extrakt – hodnoty z obrázků neověřeny. Prompty ve studii nejsou. ACM článek: jen abstrakt (OpenAlex), plný text nečten.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]]
<!-- /souvisi -->
