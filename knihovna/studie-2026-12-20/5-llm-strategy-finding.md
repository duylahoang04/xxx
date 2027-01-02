---
name: 5-llm-strategy-finding
description: Kou et al. (Findings EMNLP 2025) – LLM generuje alfa faktory z článků, 2 agenti je hodnotí, MLP váhy. Kritický rozbor + co si vzít pro náš tým agentů (filtr faktorů, vyvážení kategorií, ablace po režimech).
---
# Automate Strategy Finding with LLM in Quant Investment (Kou et al., Findings EMNLP 2025, s. 18517–18533)
Zdroj: `/mnt/project-files/studie/2026-12-20/txt/5-llm-strategy-finding.txt`. Odkazy = oddíl/tabulka studie. ODHAD = můj výpočet, ne údaj autorů.

## 1) O čem to je (jednoduše)
GPT-4o přečte 11 výzkumných dokumentů a vyrobí 100 „semínkových alf" (vzorců typu `CLOSE - DELAY(CLOSE,14)`) ve 9 kategoriích (§3.2, A.2–A.3). Dva LLM agenti pak vyberou pro daný „stav trhu" nejlepší vzorec z každé kategorie. Malá neuronka je nakonec smíchá do jednoho signálu. Test: čínské akcie SSE50 (+CSI300, SP500), long-only výběr top-13 z 50 akcií. Autoři tvrdí +53,17 % za rok 2023 proti indexu −13,22 % (Tab. 4).

## 2) Třístupňový rámec a vzorce
1. **Generování faktorů (§2.1, §3.2):** alfa = w_cs·f_cs(X_t) + w_ts·f_ts(X_t…X_{t−n}) (rov. 2–4). Prompt: „shrň dokument pro Seed Alpha Factory podle tradičních kategorií, každá kategorie nezávislá" (A.2). Kategorie: momentum, mean reversion, volatilita, fundament, likvidita, kvalita, růst, technické, makro (A.3).
2. **Multi-agentní hodnocení (§2.2, §3.3, A.5–A.6):** θ = E[IC(α | M_t)] (confidence agent), ρ = f_risk(α, M_t) (risk-preference agent); skóre = wc·θ + wr·ρ; faktor projde, pokud skóre > práh τ; z každé kategorie se bere **jeden** nejlepší (rov. 5–7, Alg. 1–2). IC = korelace signálu s budoucím výnosem (rov. 1; jako Pearson, ne pořadová – §2).
3. **Dynamické váhy (§3.4):** MLP {vstup, 10 ReLU, 1 výstup} mapuje denní hodnoty alf na budoucí výnos; α_t = Σ w_j·α_j (rov. 8). Výběr portfolia „top-k/drop-n", k=13, n=5, rovné váhy, obrat ≈38 %/den (A.8).

## 3) Čísla (s odkazem a obdobím)
- Test SSE50 **leden 2023–leden 2024**; trénink 1/2021–6/2022, validace 7–12/2022 (§4.4). Výnos 53,17 %, Sharpe 0,287, vol 0,762 %, Sortino 0,208, Calmar 1,052; index −13,22 %; FinCon 22,47 %; SEP 17,89 %; XGBoost 9,53 % (Tab. 4). V textu je index −11,73 % (§4.4) – rozpor s tabulkou.
- Průměrné IC: celá zásoba 0,009–0,018 → vybrané 0,019–0,026 (Tab. 2, období neuvedeno). Jednotlivá IC ve vítězné kombinaci jen ±0,02 (Tab. 3).
- CSI300 / SP500, tři 6měsíční testy 2021–2023 (Tab. 5–6): roční výnos 29,7 / 12,8 / 192,3 % a 93,6 / 2,8 / 118,2 %.
- Ablace (SSE50 „2010–2022", Tab. 7): OOS IC plný model 0,047; bez confidence agenta 0,032; bez risk agenta 0,039. Režimy (Tab. 8): bez confidence agenta v medvědím trhu IC 0,021 vs 0,042.
- Citlivost: váha confidence/risk 0,6/0,4 → Sharpe 11,39; sousední váhy dávají −2,7 až −8,0 (Tab. 9); neuronka 10 uzlů dává 13,33, změna regularizace dává −1,88 / −6,91 (Tab. 10).

## 4) KRITICKY
- **Data snooping:** LLM vyrobil 100 faktorů (§3.2), do promptu šlo 37 (A.7), v kombinaci je 12 (Tab. 3). Žádná oprava na mnohonásobné testování, žádné DSR/PBO, žádný počet zkoušek. Navíc: k=13/n=5 „podle rozsáhlého backtestu" (A.8), 7 vah a 9 konfigurací neuronky (Tab. 9–10) – ladění viditelně na stejných datech. Jedna cesta, jeden rok, jeden index.
- **Look-ahead:** do výběru faktorů pro rok 2023 jde „firemní hlášení a oznámení Jan–Dec 2023" (Obr. 2, A.7), tedy data z celého testovacího roku. GPT-4o má navíc z tréninku znalost trhu 2021–2023; autoři to vůbec nezmiňují. Zda byl výběr jen jednou, nebo se v čase přepočítával, neřeknou.
- **Náklady:** A.8 mluví o „modelování transakčních nákladů", ale žádné číslo (poplatek, kolkovné, slippage) není a obrat 38 %/den je vysoký. Výsledky tedy nelze brát jako čisté po nákladech. Cena LLM volání neuvedena.
- **OOS slabé a nekonzistentní:** testy jen 6 měsíců (Tab. 5); 192 % ročně za půl roku (Tab. 6) je podezřelé. Tab. 7 Sharpe 1,94 vs text 1,73; „−22,5 %" z textu odpovídá jiné konfiguraci než „bez confidence agenta". Plný model má Sharpe 1,94 (Tab. 7) vs 11,39 (Tab. 9) vs 13,33 (Tab. 10). Sharpe 0,287 s vol 0,762 % vypadá jako denní, neročně; ODHAD: ročně ≈4,5, ale Calmar 1,05 by znamenal propad ≈50 % – obojí zároveň nesedí.
- **„Downside protection" nepodložena:** max. propad strategie je ve 4 z 6 oken Tab. 6 horší než index (např. −19,4 vs −10,9 %); lepší jen v H1 2022 (obě trhy).
- **Kvalita faktorů:** #4 a #5 v Tab. 3 jsou stejný vzorec (MA vs SMA 20) – „nezávislé kategorie" neplatí; váhy −3,2 až +3,6 jsou neomezené a nestabilní; kombinované IC −0,0587 prezentováno jako „vysoké". Výběr „jeden z kategorie" (Alg. 1) nesedí s 12 faktory v 9 kategoriích. Baseline FinCon/SEP jsou jiný typ úlohy (srovnání nesrovnatelného). Limity autorů (§7): kvalita vstupních dokumentů, faktory bez ekonomické logiky, předpoklad stálých vztahů, jen akcie. Kód na GitHubu jsem nečetl.

## 5) UŽITEČNÉ PRO NÁS
**Převzít:**
- **Evidence = všechny nápady od LLM:** každý vygenerovaný kandidát (ne jen vybraný) se přičte k N pro DSR (u nich 100 → u nás N=141 + počet kandidátů). Studie ukazuje, co se stane bez toho.
- **Levný filtr před backtestem:** průměrné IC (korelace signálu s další svíčkou) + práh; zahodit |IC| ≈ 0,01–0,02 před drahým testem. Počítat ale na trénovací části a práh si předem zapsat do předregistrace.
- **Vyvážení kategorií:** fronta nápadů po rodinách (trend, návrat k průměru, volatilita, sezónnost/čas, makro) a z každé nejvýš 1–2 do soudu; brání tomu, abychom 16× zkoušeli stejnou věc. Duplicity (jako #4/#5) vyřadit korelací signálů.
- **Dva hodnotitelé s odlišným úhlem** (spolehlivost vs riziko) se shoduje s naším Býk/Ďábel; přidat výslovné skóre rizika podle režimu.
- **Formát ablace a report po režimech** (býčí/medvědí/boční, Tab. 8): u každé strategie uvést OOS zvlášť po režimech a co se stane po odebrání každé části pravidla.
- **Ochrana před znalostí LLM:** hodnotit jen na datech po datu, které agent nezná, nebo s anonymizovanými daty; agentům nedávat výsledky z testovacího období (A.7 to dělá špatně).
**Nepřevzít:** MLP s neomezenými váhami (nestabilní, Tab. 3); ladění vah wc/wr a hyperparametrů podle Sharpe (Tab. 9–10 = šum, zlatá cesta k přeučení); „bez lidského zásahu" (§1); akciový průřez 50 titulů (u FTMO CFD máme pár instrumentů, průřezové IC nedává smysl); multimodální audio/video (A.4, drahé, bez důkazu přínosu); jejich čísla jako důkaz, že LLM-alfa funguje.

## 6) Míra přečtení
Celý text (1143 řádků) včetně příloh A.1–A.8, algoritmů, promptů a tabulek 1–11. Obrázky (Obr. 1–4, křivka výnosu) jen v textové extrakci – nevidím je. Odkazy v seznamu literatury a GitHub kód nečteny.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Režim trhu|Režim trhu]] · [[Mapa/Pojmy/Strojové učení|Strojové učení]]
<!-- /souvisi -->
