---
name: no-transaction-band-network
description: Imaki a kol. (arXiv 2103.01775, 2021) – neuronová síť, která se nepohybuje, dokud pozice leží v „pásmu bez obchodování“; zajišťování opcí s transakčními náklady na SIMULOVANÝCH datech. Pro nás hlavně poznatek o řízení nákladů, ne strategie.
---
# No-Transaction Band Network (Imaki, Imajo, Ito, Minami, Nakagawa; arXiv 2103.01775v1, 2. 3. 2021)

## 1) O čem to je (jednoduše)
Obchodník s opcemi se zajišťuje nákupem/prodejem podkladu a každý obchod stojí poplatek. Studie ukazuje, že optimum je **neobchodovat, dokud se pozice nedostane mimo pásmo** [bl, bu]; až pak se dorovná jen na okraj pásma (Sekce 1, 4.1). Navrhují síť, která umí jen vypočítat pásmo, a „ořez“ (clamp) udělá zbytek. Učí se rychleji a dává lepší výsledek než běžná síť (Sekce 5). Je to o **zajištění opcí, ne o hledání zisku z predikce cen**.

## 2) Klíčové myšlenky a vzorce
- Náklad obchodu: $\Delta C_{t_i}=c\,S_{t_i}|\Delta\delta_{t_i}|$ (rov. 2) – poplatek úměrný objemu.
- Pravidlo: $(b_l,b_u)=NN(I_{t_i})$, $\delta_{t_i+1}=\mathrm{clamp}(\delta_{t_i},b_l,b_u)$ (rov. 12–13). Uvnitř pásma se neobchoduje.
- Síť nedostává aktuální pozici jako vstup → odpadá „závislost na akci“, hlavní potíž učení (Sekce 3, 4.1).
- Důkaz optimality pásma pro obecnější užitek a exotické opce (Tvrzení 4.1, Sekce 4.2) – s předpoklady: hladký payoff, dvakrát diferencovatelný užitek, konvexní ztráta, **malé c** (důkaz říká, že monotonie platí „pro malé c“).
- Šířka pásma pro malé náklady (rov. 20, Whalley–Wilmott 1997): $\Delta-b_l=b_u-\Delta=\left(\frac{3cS\Gamma^2}{2\lambda}\right)^{1/3}$. Pásmo roste s **třetí odmocninou nákladů**; příplatek k ceně roste jako $c^{2/3}$ (Sekce 5.1).
- Tipy: malý sklon v ořezaných oblastech pro gradient; při bl>bu použít střed (Sekce 4.1).

## 3) Čísla z výsledků (vše simulace, ne reálná data)
- Nastavení (Sekce 5): geometrický Brownův pohyb, σ=20 %, S0=1, splatnost 30 dní, denní krok, 50 000 cest, exponenciální užitek λ=1, 22 úrovní nákladů c=0 a e^−10…e^−5 (≈0,00005–0,0067), 1000 iterací, sít 4×32.
- Tab. B1 (užitek, evropská call): pro c≥0,0015 je síť s pásmem konstantně −1,022934 – tj. **naučila se nezajišťovat vůbec**; běžná síť klesá na −1,024159 a asymptotické řešení na −1,025171 při c=0,006738.
- Tab. B2 (cena): při c=0,006738 cena NTB 0,022675 vs. běžná síť 0,023872 vs. asymptotika 0,024859; při c=0 je 0,022101. Při malém c (0,000045) rozdíl mezi metodami je zanedbatelný (0,022160 / 0,022174 / 0,022162).
- Rychlost: NTB dosáhne optima za <100 simulací, běžná síť nezkonverguje ani za 1000 (Obr. 4, Sekce 5.1; i pro lr 0,01–0,0001, Příloha A, Obr. A1).
- Lookback opce: NTB nejlepší užitek, ale **velké chybové tyčinky** (Tab. B4: 0,019124 ± 0,001427 při c=0,006738, kdežto běžná 0,021625 ± 0,000334).
- **Pozor, chyba v textu:** Tab. B3 (užitek lookback) má číslo po čísle stejné hodnoty jako B1 (evropská), přitom Obr. 5a ukazuje jiné hodnoty (~−1,018 až −1,022). Tab. B3 je zřejmě zkopírovaná špatně; nevěřit jí.

## 4) Předpoklady a slabiny
- **Žádná reálná data** (autoři to sami uvádějí jako budoucí práci, Sekce 6) → žádný out-of-sample test na trhu, jen simulace stejného modelu, na kterém se trénuje.
- Náklady jen proporcionální, bez spreadu zvlášť, bez dopadu na trh, bez nákladu na likvidaci na konci (Sekce 2.1, 2.3). Konstantní σ, nulový drift, nulová úroková míra.
- Rozdíly mezi metodami při malých nákladech jsou v řádu 1e-5 (v rámci chyb) → praktický přínos je až při vysokých nákladech, kdy se nejlépe vyplatí „nezajišťovat“.
- Důkaz je formální („formally write down“ HJB), s předpokladem monotonie pro malé c; sami píší „we believe“ pro obecný případ (Sekce 4.1).
- Studie je pro dealera opcí (kdo platí: dealer prodává OTC opci a nese náklady zajištění). Nejde o směrovou strategii, nemá edge, jen minimalizuje náklady dané pozice.
- Autoři z Preferred Networks / Nomura AM (průmysl), preprint; peer review neověřeno (ODHAD: nepublikováno v době tohoto textu, nezjišťoval jsem).

## 5) UŽITEČNÉ PRO NÁS
Strategii z ní opisovat nelze (nemáme opce k zajištění). Použitelné je **pravidlo řízení nákladů**:
1. **Pásmo bez obchodování pro velikost pozice.** Strategie vydá cílovou pozici (např. −1…+1); obchoduje se jen když se odchylka od aktuální pozice dostane za pásmo (clamp). Ušetří poplatky z drobných změn signálu. Testovatelné rychle na NQ 1m i denních 30 futures (nahrazuje „vždy dorovnat na cíl“).
2. **Šířka pásma ~ (náklad × variabilita)^(1/3)** (rov. 20): zdvojnásobení nákladů zvětší pásmo jen o ~26 %. Jako výchozí hrubý kandidát na ladění (ODHAD, převod na naše futures není ve studii); šířku pásma ladit jen na trénovacích datech a ověřit na neviděných.
3. **Při příliš vysokých nákladech je nejlepší neobchodovat vůbec** (Tab. B1 plateau, Obr. 3b) – obecná zásada: když náklady > hrubý zisk, pásmo se rozšíří na nekonečno. To přesně odpovídá našemu hlavnímu zabijáku (náklady vs. malý hrubý zisk).
4. Měřit **obrat (turnover) a náklady odděleně** od hrubého zisku; ukazatel „kolik obchodů zrušilo pásmo“ jako diagnostika.
5. Metodika: srovnání s jednoduchým analytickým benchmarkem (rov. 20) a opakování s více seedy/chybovými tyčinkami; „inductive bias“ (zabudovat známou strukturu místo učení z nuly) snižuje riziko přeučení – ODHAD přenosu na naše strategie. Pozor na chybu v Tab. B3 – ukázka, že i publikované tabulky je nutno křížově kontrolovat.
6. Nehodí se: neuronová síť/deep hedging (zbytečná složitost a riziko přeučení při malých datech); FTMO denní limit 3 % a zákaz držení přes noc se studie netýká.

## 6) Míra přečtení
Přečteno celé: 1020 řádků textu (Sekce 1–6, důkaz 4.1, Příloha A, tabulky B1–B4, seznam literatury přelétnut). Obrázky 2–6 mám jen jako extrahovaný text (osy, popisky), ne vizuálně; hodnoty jsem bral z tabulek. Zdrojový kód (GitHub pfnet-research) neověřován.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Opce|Opce]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]]
<!-- /souvisi -->
