# Quant playbook: jak postavit úspěšnou strategii (a návrh S7)

*Pohled: quant PM na trading floor, který má malý kapitál, žádnou rychlost a prop účet s pevnými limity.*
*Datum 17. 12. 2026. Opírá se o `knihovna/kvant/01–13`, karty `knihovna/karticky/` a naše vlastní testy. ODHAD = neověřené číslo.*

---

## Část A: Jak to dělá profesionální desk (proces v 8 krocích)

### 1. Začni otázkou „kdo platí?“, ne indikátorem
Edge je vždy něčí ztráta nebo něčí pojistné. Desk si nejdřív pojmenuje **protistranu a důvod, proč platí**:
| Typ edge | Kdo platí | Pro nás? |
|---|---|---|
| Rychlost / latence | pomalejší kotující (daň z latence ~0,42 bp, Aquilina 2022, kap. 08) | **ne** – závod nevyhrajeme |
| Spread / market making | netrpěliví takeři (kap. 04) | **ne** – prop platforma, žádné rebaty, adverse selection |
| Informace | neinformovaní (Kyle, GM, kap. 03) | **ne** – nemáme lepší informace než trh |
| **Riziková prémie / držení rizika** | kdo nechce nebo nesmí držet riziko dlouho (zscored zásada „risk they can't sit through“) | **ano** |
| **Nucený tok** | likvidace, funding, rebalanc, expirace (zásada 2) | **ano**, jako druhý zdroj |

### 2. Hypotéza musí mít mechanismus, ne jen korelaci
Formulace: „Signál X vydělává, protože skupina Y je nucena / ochotna platit Z.“ Bez mechanismu je výsledek backtestu
s ~9 250 pokusy za sebou statisticky bezcenný (kap. 09: laťka Sharpe z náhody ~1,7 na 5 letech).

### 3. Šíře před hloubkou (Grinoldův zákon IR ≈ IC·√N)
Jeden graf = málo nezávislých sázek. Desk dává **stejné pravidlo na mnoho trhů** a **více nekorelovaných signálů**
s malými vahami, místo ladění jednoho signálu do dokonalosti.

### 4. Pozice se dimenzuje podle rizika, ne podle přesvědčení
- Velikost pozice ∝ signál / odhad volatility (EWMA). Volatilita se shlukuje a sama posiluje (Hawkes, n ≈ 0,7–1, kap. 06).
- Celek se škáluje na **cílovou volatilitu portfolia**.
- Kelly je jen horní mez; při absorbující bariéře (prop limit) menší podíl (kap. 10).

### 5. Náklady se modelují dřív, než se podíváš na výnos
Náklad = poplatek + polovina spreadu + skluz (ve stresu větší, spread ≈ 1,2–1,6 × volatilita na obchod, Wyart, kap. 01)
+ funding. Náš objem ~10⁻⁶ denního objemu → tržní dopad zanedbatelný (kap. 05). Kde to jde, maker příkaz,
ale ne proti silné nerovnováze knihy (Lipton 2013, karta v2B).

### 6. Validace, která tě zkusí zabít
1. **Předregistrace** pravidel a parametrů před pohledem na data.
2. Mimo vzorek (čas) **a** mimo trh (jiná aktiva).
3. **Deflated Sharpe** s **efektivním** počtem pokusů celého projektu; PBO (CSCV) při výběru z variant (kap. 09).
4. **Permutační test** a srovnání se **strategií bez výhody** se stejnými pravidly prop firmy.
5. Kontrola Monte Carla **analytickým vzorcem** pravděpodobnosti dotyku bariéry (kap. 11).
6. Stres dny (12. 3. 2020, 5/2021, 11/2022, 10. 10. 2025) a skluz stopek 5/20/50 bp.

### 7. Nasazení po krocích
Paper trading → Free Trial → challenge s nejmenším účtem. Předem dané **kill-switche** (např. DD > 2× očekávaného,
Sharpe za 60 obchodů pod hranicí z MC 5 %).

### 8. Počítej s rozpadem edge
Každý zveřejněný edge slábne (funding arbitráž BTC: odchylka 0,69 → 0,17 ročně po 2022, He a kol., karta).
Desk sleduje výkon proti očekávání a strategii vypne, ne „vylepšuje“ po každé ztrátě.

---

## Část B: Návrh S7 – „Trend + carry portfolio s cílovou volatilitou“ (BTC, ETH)

**Status: HYPOTÉZA. Nic netestováno.** Rozšiřuje S6 (dosud nejlepší: Sharpe ~0,67 na BTC i ETH po nákladech, DD < 6 %).

### Proč právě tohle (důkazy, které máme)
| Složka | Mechanismus (kdo platí) | Důkaz |
|---|---|---|
| Denní trend (time-series momentum) | pomalé rozsekávání metapříkazů → dlouhá paměť toku (γ ≈ 0,5, kap. 01–02); investoři, kteří nechtějí držet volatilní riziko | náš S6: kladný po nákladech na BTC i ETH; Han–Kang–Ryu: 28denní momentum Sharpe 1,51 s náklady 15 bp (karta v2O, autoři přiznávají look-ahead) |
| Funding jako filtr / carry | pákoví longové platí funding za držení páky | He a kol. (karta): odchylka perp–spot reálná, ale **nepředpovídá směr ceny** → jen filtr nebo malá carry složka, ne signál směru |
| Velikost podle volatility | volatilita se shlukuje (Hawkes, GARCH) | kap. 06, 11; teorie, ne náš test |

### Pravidla (předregistrovat, nic neladit)
1. **Trh:** BTCUSDT a ETHUSDT perp (později stejný kód na indexy = šíře).
2. **Signál trendu:** průměr znamének výnosu za 3 předem pevně dané horizonty (20, 60, 120 dní) → hodnota v {−1, −⅓, ⅓, 1}.
   Tři horizonty místo jednoho = méně závislosti na jednom parametru. Počítá se jako **1 pokus** (pevně dané předem).
3. **Filtr fundingu:** když funding proti směru pozice > 2× dlouhodobý průměr (drahé držet), pozice ×0,5.
4. **Velikost:** pozice_i = signál_i × (cílová volatilita na trh / EWMA volatilita_i), EWMA s poločasem 20 dní.
   Cílová denní volatilita portfolia = úroveň z rizikové karty (1 / 1,5 / 2 %) ÷ 2,33 (aby 99% denní ztráta ≈ zvolená úroveň; ODHAD při normalitě, ve skutečnosti tlusté chvosty → ověřit v MC), **max 2× páka** (pravidlo Hyro).
5. **Ochrana prop účtu:**
   - tvrdý strop denní ztráty 2,5 % (polovina limitu 5 %) → zavřít vše do konce dne,
   - žebříček drawdownu (Talyxion: −20 % expozice při −2 %, −40 % při −4 %, flat při −6 %),
   - velikost tak, aby nejhorší historická hodina nepřekročila denní limit.
6. **Pravidlo 30 dní (Hyro):** pozice se uzavře a znovu otevře každých 25 dní.
7. **Exekuce:** jednou denně v pevný čas, limitní příkaz na best s fallbackem na taker po 5 min; žádné obchody 5 min kolem 00:00 UTC (funding a reset limitu).

### Validace (kritéria splněno / nesplněno – předem)
- IS 2021–2023, OOS 2024–11/2026; ETH jako samostatný holdout.
- Kritéria: OOS Sharpe ≥ 0,7 na obou; DD ≤ 8 %; **DSR ≥ 0,9 s efektivním N** (ODHAD 100–9 250, změřit korelací pokusů);
  permutační p < 0,05; pravděpodobnost projití 2-Step ≥ 40 % a **o ≥ 15 p. b. nad strategií bez výhody**; žádný stres den > 4 %.
- Kontrola: analytická pravděpodobnost bariéry vs. MC (rozdíl < 5 p. b.).

### Co realisticky čekat (ODHAD)
Trend v kryptu dává po nákladech Sharpe kolem 0,5–1. Cíl 10 % na challenge proto potrvá měsíce, ne týdny.
Hyro nemá časový limit, což nám hraje do karet; hlavní riziko je pravidlo 30 dní a denní limit při skoku ceny.

---

## Část C: Co dál
1. Duy: vybrat riziko v kartě a napsat „testuj“.
2. Test S7 = S6 v2 + šíře + velikost podle volatility, ve vlákně s daty („Najít nejlepší kombinace nástrojů“).
3. Pokud projde: 4–8 týdnů paper trading, pak Free Trial.
4. Pokud neprojde: nevylepšovat parametry. Další hypotéza s jiným mechanismem (nucený tok: likvidační kaskády, expirace).

---
## Rozhodnutí Duye 17. 12. 2026 21:30: laťka Sharpe = „portfolio cesta k 2“
- Každá složka musí mít OOS Sharpe ≥ 0,7 po nákladech (plus DSR s efektivním N, permutace, holdout trh).
- Cíl portfolia Sharpe 1,5–2 se hledá **skládáním nekorelovaných složek**, ne laděním jedné: $SR_p \approx SR\sqrt{N/(1+(N-1)\rho)}$.
- Pořadí složek k testu: (1) S7 trend+carry BTC, ETH; (2) stejné pravidlo na SOL a další likvidní perp; (3) indexy (Nasdaq, S&P 500) po vyřešení dat; (4) druhý typ edge: nucený tok (likvidační kaskády, expirace).
- Korelace mezi složkami se měří na OOS datech a do vzorce se dosazuje průměrná párová korelace.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S7|S7]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Funding a perpetuals|Funding a perpetuals]] · [[Mapa/Pojmy/Permutační test|Permutační test]]
- **Zmiňuje ji:** [[docs/strategie-s7-prereg|S7 předregistrace: trend + carry s cílovou volatilitou, robustní…]]
<!-- /souvisi -->
