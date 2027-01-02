# T3: Velikost pozice podle volatility a ochrana před propadem (prop challenge)
Datum 18. 12. 2026. Role: Quant researcher. Nic jsem netestoval na datech.

## 1. Závěr pro Duye
Velikost pozice **nevytvoří výhodu, jen mění pravděpodobnost projití u strategie, která výhodu už má**. Volatility-managed
portfolia (Moreira–Muir) po kritice (Cederburg, Barroso–Detzel) nejsou spolehlivý zdroj Sharpe, ale Harvey et al. 2018
ukazují, že cílení volatility spolehlivě **ořezává extrémní ztráty** u všech tříd aktiv, a to je přesně to, co FTMO limity chtějí.
Nejlepší kandidát: **ochranná vrstva (cíl volatility + žebřík drawdownu + stop denního limitu)** jako pravidlo pro S6 v2 / další
signály. Doporučuji ji ne jako strategii, ale jako povinný modul s analytickým výpočtem „šance projít vs. riziko na obchod“ jako první krok.

## 2. Co jsem hledal
- Dotazy (OpenAlex, 4 + 1 arXiv): „volatility managed portfolios“, „impact of volatility targeting“, „optimal portfolio drawdown
  constraint Grossman Zhou“, „prop trading challenge funded account probability optimal risk“, „prop firm evaluation challenge pass probability drawdown“.
- Nalezeno ~40 záznamů, přečteno **jen abstrakty** (ze skriptu `hledej_studie.py`, primární metadata z OpenAlex). Žádné PDF celé.
  Cederburg 2020 (JFE) a Grossman–Zhou 1993 mají v OpenAlexu prázdný abstrakt nebo jen odkaz: jejich obsah z hlavy = **[Z PAMĚTI – ověřit]**.
- Prop-challenge práce (SSRN 7178078 „Price of a Funded Account“, SSRN 7579458 „Hedged Prop Firm Evaluation Accounts…“,
  Zenodo „Headline Evaluation Fees vs. Simulated Expected Cost“) mají 2026, 0 až 3 citace, bez abstraktu nebo marketingové: **neověřená kvalita**, neřadím je jako zdroj čísel.

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt |
|---|---|---|---|---|---|---|---|
| Volatility-managed faktory | Moreira & Muir 2017, J. Finance, doi 10.1111/jofi.12513 | Investoři, kteří drží riziko v klidu a nemění expozici; rizikový odhad je lepší než očekávaný výnos | Zisk = alfa v akciových faktorech, měsíční rebalancování, nízké náklady; na futures nezměřeno | **Slabé**: Cederburg et al. 2020 JFE (doi neověřeno) tvrdí, že mimo vzorek selhává; Barroso–Detzel (zmíněno v abstraktu Multifactor, J. Finance 2024, doi 10.1111/jofi.13395) tvrdí, že nepřežije náklady | akcie/faktory, my máme NQ, BTC | Ano jako škálování | **Jako zdroj alfy zahodit; jako řízení rizika ponechat** |
| Cílení volatility na futures | Harvey, Hoyle et al. 2018, JPM, doi 10.2139/ssrn.3175538 | Leverage effect: ztráty přicházejí s růstem volatility | Sharpe zvedá jen u akcií a úvěrů; u dluhopisů, měn, komodit zanedbatelně. **Ořezává tail** u všech | Vícenásobné třídy aktiv, dlouhý vzorek (detail neověřen) | NQ 1m 2010–2026, BTC | Ano | **Zachovat jako ochranu** (NQ ano, krypto neověřeno) |
| Kontrola propadu / žebřík | Grossman–Zhou 1993 (Math. Finance) [Z PAMĚTI – ověřit]; Cvitanić–Karatzas 1995 (OpenAlex: IMA vol., bez abstraktu); Chekhlov et al. (SSRN 1999, drawdown-controlled, abstrakt přečten) | Nikdo: je to pojištění | Nevytváří zisk, snižuje Kelly sázku; cena pojištění = ořezaný růst | Teorie, ne empirie | Jen matematika | Přímo odpovídá max. ztrátě | **Použít jako pravidlo** |
| Žebřík −2/−4/−6 % (Talyxion) | MOZEK 5.1, kartička v knihovně | – | Neověřeno námi | Ne | – | Sedí | Vyzkoušet přes simulaci až po signálu |
| Matematika challenge (aktuárská) | SSRN 7178078, 7579458; Zenodo 25295630 | Trader platí poplatek, firma má pravděpodobnost nepodařit | Ne o zisku | Žádné | – | Přímo | **Jen k přečtení, nespoléhat** (abstrakty prázdné) |

## 4. Nejlepší: ochranná vrstva + matematika challenge
**Pravidlo podle Harveyho (cílení volatility):** expozice_t = cílová_vol / odhad_vol_t, kde odhad vol je klouzavý (např. EWMA/20 dní, parametr zdroj neurčuje;
ODHAD, ladit ne). Strop páky. Podle Harveyho abstraktu jde o redukci ocasu, ne o zvýšení Sharpe mimo akcie.

**Matematika (vlastní odvození, standardní „gambler's ruin“ pro Brownův pohyb, ne ze studie; ODHAD přiblížení):**
P(dosáhnout +a před −b) = (1 − e^(−2μa/σ²)) / (1 − e^(−2μ(a+b)/σ²)), při μ = 0 je b/(a+b).
- Bez výhody (μ=0): Krok 1 (cíl 10 %, ztráta 10 %) = 50 %; Krok 2 (5 % vs 10 %) = 67 %; celkem ~33 % **bez nákladů a bez denního limitu**.
  S náklady (μ<0) a denním limitem je to méně. Tedy „náhodná“ šance je vysoká jen proto, že FTMO nemá krátký časový limit [ověřit v oficiálních pravidlech; `config/ftmo.yaml` v tomto repozitáři neexistuje].
- Klíčový závěr: pravděpodobnost závisí na **μ/σ²**. Při stejném Sharpe vychází **nižší riziko na obchod = vyšší šance** (blíží se 1 při nekonečném čase), ale prodlužuje dobu. Trvalé omezení je tedy čas a poplatek 969 USD, ne ztráta účtu.
- Denní limit (5 %, někde 3 %) funguje jako druhá bariéra: dobře nastavená velikost = riziko na obchod 0,25–0,5 % a stop denní ztráty ~2 % (**ODHAD, ověřit simulací**).
- Kelly je horní mez; u bariéry se sází zlomek (kapitola 10 knihovny).

**Slabiny:** (1) Cederburg: vol-managing se v reálném čase ne vždy vyplatí. (2) Harvey: u měn/komodit nic navíc. (3) Gapy přes noc a víkend ztráty
ořezané volatilitou nezachrání (swing účet = držení přes noc). (4) Odhad vol zaostává při skocích (březen 2020). (5) Žebřík drawdownu po výprodeji uzamkne ztrátu a zpomalí návrat.
**Future work autorů / rozšíření:** Multifactor (J. Finance 2024) navrhuje podmíněné škálování více faktory (lepší než samotná vol). Pro nás: škálovat podle realizované vol NQ, ale s vlastním testem proti variantě „konstantní riziko“.
**První výpočet (pro hlavní relaci):** (a) simulace pass-rate dvou kroků pro zadané μ, σ, riziko/obchod a denní limit; (b) porovnat konstantní riziko vs. cílení vol vs. žebřík na NQ 1m denních výnosech buy-and-hold jako kontrola „bez výhody“, ne jako strategii; (c) spočítat cenu 969 USD vs. očekávaný počet pokusů. Žádný nový signál není potřeba.

## 5. Zahozeno
- Vol-managed jako zdroj alfy (Moreira–Muir): Cederburg/Barroso–Detzel tvrdí mimo vzorek a po nákladech nepřežije.
- Downside vol-managed (JPM 2020, JBF 2021): abstrakt neověřuje OOS, stejné slabiny; jen jemnější škálování.
- Celé aktuárské SSRN/Zenodo prop práce: žádný abstrakt nebo marketing (reklamní Zenodo záznam „FundingSticks“ je spam).
- Rebalancování institucí (NBER w33554, −17 bp po přebalancování akcií): jiné téma (síla toků), poznamenáno pro T-flows.

## 6. Otevřené otázky
- Aktuální pravidla FTMO (denní 5 % vs. 3 %, časový limit, min. dny, swing víkendy): z oficiální stránky s datem; v repu chybí `config/ftmo.yaml`, `docs/prop-firmy.md` popisuje HyroTrader a jiné.
- Stáhnout a přečíst celé: Harvey 2018 (SSRN 3175538) a Cederburg 2020 (PDF repository.arizona.edu v OpenAlexu) pro čísla (Sharpe, tail).
- Má cílení vol smysl u BTC (leverage effect nepotvrzen v Harveym, krypto není ve vzorku)?
- Zapsat výsledek do `docs/POSTUP.md` a `knihovna/SEZNAM.md` (hlavní relace).

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]] · [[Mapa/Pojmy/Prop firmy|Prop firmy]]
- **Zmiňuje:** [[docs/prop-firmy|Prop firmy pro náš projekt (ověřeno 2026-12-15)]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]] · [[knihovna/SEZNAM|Seznam studií (cíl: 100 přečtených celých)]]
<!-- /souvisi -->
