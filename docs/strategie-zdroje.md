# Order flow a option flow: co říká výzkum (ověřeno 2026-12-15)

Pravidlo projektu: nic si nevymýšlíme. Každý prvek strategie má zdroj. Co je naše úprava,
je označeno **NAŠE ÚPRAVA** a musí projít testem.

## 1. Order flow (tok příkazů)

| Studie | Data | Co zjistila | Predikuje budoucnost? | Poplatky |
|---|---|---|---|---|
| Cont, Kukanov, Stoikov (2014), J. Financial Econometrics 12(1) – [arXiv 1011.6402](https://arxiv.org/abs/1011.6402) | 50 akcií NYSE | Krátkodobé změny ceny řídí hlavně nerovnováha nabídky a poptávky na nejlepší ceně (OFI). Vztah je lineární, sklon ~ 1/hloubka trhu. | **Ne**, vysvětluje souběžný pohyb | neřeší |
| Silantyev (2019), Digital Finance 1 – [DOI](https://link.springer.com/doi/10.1007/s42521-019-00007-w) | BitMEX XBTUSD | Na BTC vysvětluje cenu lépe **nerovnováha obchodů** (agresivní nákupy − prodeje) než nerovnováha knihy. | **Ne**, souběžně | neřeší |
| Albers, Cucuringu, Howison, Shestopaloff (2021) – [arXiv 2108.09750](https://arxiv.org/pdf/2108.09750) | 14 BTC trhů, 50 ms | Nerovnováha obchodů předpovídá výnos za **0,5 s** (R² ~ 10 %, max. ~26 %). | **Ano, ale jen 0,5–1 s** | Před poplatky zisk, **po poplatcích ztráta** i u VIP poplatků |
| Wang (2025) – [arXiv 2506.05764](https://arxiv.org/pdf/2506.05764v2) | Bybit BTCUSDT, 1 den | Nerovnováha 1. úrovně knihy: přesnost směru 52–73 % na 0,1–1 s. | Ano, 0,1–1 s | neřeší, jen 1 den dat |
| Bieganowski, Ślepaczuk (2026), preprint – [arXiv 2602.00776](https://arxiv.org/html/2602.00776v1) | Binance Futures BTC aj., 2022–2025 | ML na order flow, cíl 3 s. BTC jako taker slabé (IR 0,25). | Ano, 3 s | jen u takera, latence neřešena |

**Závěr:** order flow na BTC předpovídá cenu jen na **zlomky sekundy až 3 sekundy** a po poplatcích
to nevychází. Navíc prop firmy zakazují HFT a využívání latence a Claude rozhoduje v sekundách.
→ **Čistý order flow scalping pro nás NENÍ reálný.**
→ Order flow na škále **minut** nikdo z přečtených studií jako prediktor netestoval (jen souběžně).
   To je otevřená hypotéza, kterou můžeme otestovat my.

## 2. Option flow (gamma opčních dealerů)

| Zdroj | Typ | Co zjistil | Testováno na BTC? |
|---|---|---|---|
| Baltussen, Da, Lammers, Martens (2021), J. Financial Economics 142 – [PDF](https://www3.nd.edu/~zda/intramom.pdf) | recenzovaná studie | Když mají dealeři **zápornou gammu**, je výrazně silnější vnitrodenní momentum: výnos dne do T−30 min předpovídá posledních 30 min (koef. 6,63, t = 4,78). Při kladné gammě efekt není (0,82, t = 1,03). | **Ne** (S&P 500 a 60+ futures) |
| Glassnode (2025) – [Taker-flow GEX](https://research.glassnode.com/gamma-exposure/) | výzkum prodejce dat | Kladná GEX tlumí volatilitu a „přišpendlí" cenu, záporná posiluje pohyb. | Jen ilustrace na BTC, žádný test |
| Glassnode (2026) – [GEX heatmapa](https://research.glassnode.com/gamma-exposure-heatmap/) | výzkum prodejce dat | Kladné „gamma zdi" = mean reversion funguje, záporné zóny = varování před růstem volatility. | Jen případová studie |

**Závěr:** jediný tvrdý důkaz (Baltussen) je z akciových indexů. Na BTC to **nikdo statisticky
neotestoval**. Přesně to může být náš důkaz, že AI trading není slop.

## 3. Hypotézy k testu (verze 0, zatím NIC neladit)

- **H1 – Gamma režim** (Baltussen; Glassnode): každý den spočítat gamma expozici dealerů z opcí
  Deribit. Záporná → den pro momentum. Kladná → den pro návrat k průměru.
- **H2 – Vnitrodenní momentum BTC** (Shen, Urquhart, Wang 2022, Financial Review – **doloženo přímo na BTC**):
  výnos od včerejších 17:00 EST do 30 min po otevření (~9:30 EST) předpovídá směr posledních 30 min
  před 17:00 EST; předposlední půlhodina působí opačně. Funguje jen ve dnech s **vysokým objemem
  a volatilitou**. Break-even jen 3–10 bps → **vstup i výstup limitními příkazy** (maker 2 bps).
  **NAŠE ÚPRAVA:** podmínka záporné gammy z Baltussen (2021) jako zesilovač – to nikdo netestoval.
- **H3 – Potvrzení order flow** (Silantyev; Albers): vstup jen když nerovnováha agresivních obchodů
  za posledních N minut souhlasí se směrem. **NAŠE ÚPRAVA:** škála minut není ze studií ověřená.
- **H4 – Gamma zdi** (Glassnode, jen kvalitativně): při kladné gammě obchodovat odraz od strike
  s největší kladnou gammou.

- **H5 – Odchylka perp–spot** (He a kol.): order flow má 3× větší dopad, když je perp daleko od spotu → filtr pro H3.

**Varování (Wu & Pinsky 2026):** BTC pravidla vybraná z mnoha kombinací v holdoutu selhala → málo parametrů, pre-registrace.

## 4. Jak budeme testovat, aby to nebyl slop
1. Pravidla a parametry zapíšeme **před** pohledem na výsledky (pre-registrace).
2. Ladění jen na 2023–2024, ověření na 2025–2026, na které se nesáhne.
3. Poplatky HyroTrader/Bybit 0,055 % taker, 0,02 % maker + slippage.
4. Pravidla prop firmy (denní ztráta, max. ztráta) v simulaci.
5. Srovnání s náhodou: stejný počet náhodných obchodů. Když nevyhrajeme nad náhodou, hypotéza padá.

## 5. Data zdarma (dostupnost v prostředí zatím nepovolena)
- BTC obchody (order flow): Binance `data.binance.vision`, Bybit `public.bybit.com`.
- Opce BTC (option flow): Deribit `history.deribit.com` (veřejné API).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Gamma a dealeři|Gamma a dealeři]] · [[Mapa/Pojmy/Order flow|Order flow]]
- **Zmiňuje ji:** [[knihovna/README|Knihovna znalostí (mozek projektu)]] · [[mozek/prepis-chatu|Přepis chatu Duy ↔ Claude (projekt mf-millionaire-trading)]]
<!-- /souvisi -->
