---
name: 4-harlf
description: HARLF (Coriat & Benhamou, arXiv 2507.18560, IJCAI 2025 FinLLM workshop) – hierarchie RL agentů + sentiment zpráv z FinBERT pro měsíční alokaci 14 indexů/komodit. Hlásí 26 %/rok, Sharpe 1,2 (2018–2024) BEZ nákladů. Pro FTMO přímo nepoužitelné; užitečná metodika a nápad sentimentu jako filtru.
---
Zdroj: /mnt/project-files/studie/2026-12-20/txt/4-harlf.txt (přečteno celé, 533 řádků). Čísla níže = „autoři tvrdí“, nic jsme neověřili.

## 1) O čem to je (jednoduše)
- Počítač se učí (zpětnovazební učení, RL) každý měsíc rozdělit peníze mezi 14 trhů (akciové indexy + zlato, stříbro, ropa). Kromě cen dostává i „náladu zpráv“ spočítanou modelem FinBERT. (Abstrakt, sekce 1, 4)
- Tři patra: základní agenti → meta-agenti → super-agent. Super-agent nakonec smíchá „názor z cen“ a „názor ze zpráv“. (Sekce 3.1, 6, 7)
- Pravidla pokusu: jen long, bez páky, měsíční rebalancing, start 1/14 na každý trh. (Sekce 4.3)

## 2) Architektura a vzorce
- Sentiment (Alg. 1, sekce 3.2): Google News s datovým filtrem pro každý měsíc 2003–2024, „prvních 10 článků“ na hledaný výraz, FinBERT dá P(pozitivní), P(negativní); skóre měsíce S_t = Σ(P_poz − P_neg) / N.
- Vstup NLP agentů: vektor volatility + vektor sentimentu (měsíční). Vstup cenových agentů: Sharpe, Sortino, Calmar, max. drawdown, volatilita za měsíc + korelační matice denních výnosů (3.2, 3.3).
- Základní agenti: PPO, SAC, DDPG, TD3 (Stable Baselines 3), spojitá akce = váhy ≥ 0, součet 1 (5.1, 5.3).
- Odměna (5.2): Reward = α1·ROI − α2·MDD − α3·σ, α mezi 0,5 a 2 („tvrdě trestá MDD“).
- Meta-agent a super-agent (rovnice 1, Alg. 2): neuronka 3 vrstvy, f(X)=Softmax(W3·ReLU(W2·ReLU(W1·X+b1)+b2)+b3); učí se napodobit „nejlepší akci“ vybranou zpětně: z návrhů základních agentů se vybere ten, který měl nejlepší součet výnosů za H kroků dopředu (Alg. 2, řádek 7–8).
- Super-agent dostává jen váhy od dvou meta-agentů (cenový „analytik“, zpravodajský „přesvědčovatel“) (sekce 7).

## 3) Čísla (testovací období 2018–2024, trénink 2003–2017; abstrakt uvádí 2000–2017 – nesrovnalost)
| | Roční výnos | Sharpe | Volatilita | Zdroj |
|---|---|---|---|---|
| Stejné váhy | 7,5 % | 0,57 | 13,3 % | Tab. 2 |
| S&P 500 | 13,2 % | 0,63 | 19,7 % | Tab. 2 |
| Meta (ceny) | 14,7 % | 0,8 | 16,0 % | Tab. 2 |
| Meta (zprávy) | 20,5 % | 1,2 | 16,0 % | Tab. 2 |
| Super-agent | **26,0 %** | **1,2** | 20,0 % | Tab. 2, abstrakt |
- Základní agenti = medián z 5 seedů (Tab. 3): např. PPO-NLP 14,8 % / Sharpe 1,0; TD3-NLP 17,5 % / 0,8; SAC-NLP 9,1 % / 0,9.
- Kontrola: 26/20 = 1,3, ne 1,2 (lze vysvětlit bezrizikovou sazbou, autoři to nevysvětlují – ODHAD).
- Sama studie přiznává: transakční náklady vynechány, žádný stres test (sekce 4.3, 9).

## 4) KRITICKY
- **Náklady: nulové.** „Excluded for simplicity“ (4.3), v závěru přiznáno (9). Měsíční rebalancing 14 trhů s vahami z neuronky = reálně velký obrat; zisk 26 % nelze brát jako čistý. Žádný swap, spread ani slippage.
- **Počet pokusů: neuvedeno.** 4 algoritmy × seedy × „různé layouty“, α ladily mezi 0,5–2 (5.2), „fixed consecutive seeds“ (5.5). Báze = medián z 5 seedů, ale super-agent je jedna hodnota – nevíme, kolik variant se zkusilo a zda je to nejlepší. Žádný deflated Sharpe ani p-hodnota. Vzorek testu = ~84 měsíců (ODHAD z 7 let × 12) – Sharpe 1,2 má při tomto vzorku velkou nejistotu.
- **Look-ahead u sentimentu: nevyloučen.** Zprávy se stahují zpětně přes Google News filtr (3.2): řazení výsledků, dostupnost a výběr „prvních 10“ dnes nejsou stejné jako tehdy; není ověřeno, že článek byl dostupný před rozhodnutím. FinBERT (2019) byl natrénován až po začátku testu 2018 – paper to neřeší. Nevíme, zda skóre měsíce m je použito pro váhy měsíce m (stejný měsíc = únik) nebo m+1; text to nespecifikuje.
- **Únik v učení super-agenta:** cílem je „akce s nejlepším výnosem za H kroků dopředu“ (Alg. 2) – v tréninku OK, ale meta-agenti se učí na výstupech základních agentů, kteří už v tréninkovém období přeučení mají (jejich výstup in-sample je „příliš dobrý“). ODHAD rizika, paper to netestuje.
- **Survivorship / výběr aktiv:** indexy (ne jednotlivé akcie), takže klasický survivorship je malý. Ale 14 aktiv vybráno zpětně („liquidity, historical availability“, 4.1) a období 2018–2024 = silný býčí trh akcií + zlato; stejné váhy 7,5 % ukazuje, že část je jen beta.
- **OOS:** jediné rozdělení 2003–2017 / 2018–2024, žádné walk-forward, žádný druhý nezávislý vzorek. Testují i na tréninku (5.4).
- **Srovnání v Tab. 4 jsou nesrovnatelná:** jiné práce (Espiga-Fernández 2024, Jiang 2017) mají jiná období a aktiva; tvrzení „překonali state of the art“ je nepodložené. Navíc Jiang a spol. jsou krypto 30minutové burzy, ne měsíční indexy (z paperu to nevyplývá; ODHAD z mé znalosti).
- **Kdo platí:** autor Benhamou je z firmy Ai for Alpha (afiliace v hlavičce), druhý autor z CentraleSupélec. Firma prodává AI investiční služby – zájem ukázat dobrý výsledek (ODHAD, studie finanční zájem nedeklaruje). Workshop, ne recenzovaný časopis.
- **Drobnosti kvality:** v citacích je Lefort 2024 s arXiv „2405.12345“ (vypadá jako zástupné číslo); Moody & Saffell připsáni Deng 2016; kód jen v Colab notebooku (3.4), 8 h Colab Pro na plný běh.

## 5) UŽITEČNÉ PRO NÁS
1. **Sentiment jako filtr, ne jako signál.** Nápad 20,5 % vs 14,7 % (Tab. 2) naznačuje, že zprávy pomáhají – ale jen v jejich testu bez nákladů. Pro nás: zpravodajský bot už máme; spočítat denní/týdenní skóre (P_poz − P_neg)/N (Alg. 1) a použít jen jako **zákaz/povolení** existující strategie (např. nehandlovat při extrémně negativní náladě nebo před událostí), ne jako vstup do složitého RL. Test: stejná strategie s filtrem × bez filtru, na datech, kde se filtr neladil, s náklady.
2. **Vyžadovat časové razítko zprávy.** Ze studie si bereme chybu, ne metodu: sentiment smí použít jen zprávu publikovanou před rozhodnutím (bar t−1). U našeho bota ukládat čas příjmu, ne čas článku. Pak nehrozí look-ahead.
3. **Agregace přes hlasování agentů.** Myšlenka „cenový analytik + zpravodajský přesvědčovatel“ (sekce 7) = dva nezávislé názory a vstup jen když souhlasí. Jednoduchá, neučená verze: obchod jen při shodě signálu z cen a znaménka sentimentu; žádná neuronka, žádné další ladění → méně přeučení.
4. **Odměna s trestem za drawdown** (5.2) je blízká našemu cíli FTMO. Pro ladění/hodnocení strategie použít skóre = výnos − a·max. DD − b·σ místo čistého výnosu; ať je limit denní ztráty 3 % a celkové 10 % součástí hodnocení (trest za překročení).
5. **Medián přes více seedů** (Tab. 3) jako pravidlo: u každé strategie s náhodou (RL, bootstrap) hlásit medián a rozptyl z ≥5 běhů, ne nejlepší běh. Zdarma, nízká spotřeba tokenů.
6. **Metodika měsíčního vektoru stavu** (3.3): Sharpe/Sortino/Calmar/DD/vol + korelace jako popis „režimu trhu“ – použitelné jako filtr režimu (např. vypnout strategii při vysoké volatilitě), bez RL.
7. **Lehký model místo velkého LLM:** FinBERT běží lokálně zdarma (2.3, odkaz na Lefort 2024); žádné placené API → vyhovuje pravidlu 0 Kč. Pozor: FinBERT je anglický; české zprávy nepokryje (ODHAD).
8. **Čemu se vyhnout:** RL s 4 algoritmy × seedy × α = obrovský počet pokusů a 84 měsíčních bodů; nesedí na 100k účet s limity 3 %/10 %. Měsíční long-only indexy nelze převést na FTMO swing bez nového testu (spready, swapy).

## 6) Míra přečtení
Přečteno 100 % textu (řádky 1–533 včetně všech tabulek 1–4, algoritmů 1–2 a citací). Chybí: přílohy zmiňované v 5.3 („see appendix“) – v textovém souboru nejsou; obrázky 1–3 jen jako popisky; 3 Colab notebooky nestaženy ani nespuštěny. Žádné číslo jsme sami nereprodukovali.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Zprávy a události|Zprávy a události]] · [[Mapa/Pojmy/Paper trading|Paper trading]]
<!-- /souvisi -->
