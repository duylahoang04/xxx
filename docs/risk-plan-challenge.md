# Jak zmenšit riziko propadu a zvednout šanci na FTMO (23. 12. 2026)
Zadání Duy 23. 12. 2026 12:04. Mění se jen velikost sázky, signály S14f zůstávají a počet pokusů N se nemění (383).
Skript `scripts/risk_challenge.py` (pravidlo výběru commitnuté před výpočtem: 9ce6d50), čísla `vysledky/risk_challenge.json` a `vysledky/risk_dodatek.json`.
„Vol“ = plánovaná denní volatilita v % účtu. „Směs“ = vážený průměr přes Sharpe 0 / 0,5 / 0,86 / 1,1 / 1,3 (15 / 25 / 30 / 20 / 10 %, ODHAD z `docs/pravidla-rizika-s30.md`).

## Závěr
**Rozhodnuto: Duy 23. 12. 2026 16:16 vybral „Střed“**, tedy bod 2 níže: 0,75 % vol v obou fázích, stop obchodu i dne −1,5 % (1 500 USD). Platí i pro režim challenge v paperu.
1. Hlavní páka na propad je **menší sázka**. FTMO 2-Step nemá časový limit, takže se platí hlavně čekáním a rizikem, že výhoda mezitím zeslábne.
2. **Návrh po kontrole risk manažerem: 0,75 % vol v obou fázích, stop obchodu i dne −1,5 %**, týdenní stop −4 %, pauza a kontrola na −6 %, polovina velikosti ≤ 2 % před cílem, nejvýš 2 pokusy.
   Má nejvyšší šanci prvního pokusu v horizontu 3 let. Stop 1,5 % je nad dosavadním pravidlem 1 % na obchod. Duy ho mění sám v `ai-obchodni-tym/config/pravidla.yaml` (`riziko_na_obchod_pct` a `max_otevrene_riziko_pct` na 1.5).
3. **Varianta podle dnešních pravidel: 0,50 % vol, stop −1 %.** Bez časového limitu nejvyšší šance, ale medián asi 2 roky.
4. **Financovaný účet 0,50 % místo 0,75 % vol**: zavření účtu do roka 3,2 → 0,2 % (Sharpe 0,86), 18 → 2,6 % (bez výhody); průměrný výsledek 8,7 → 6,4 % ročně.
5. Brzdy po propadu (polovina pod −4 %, velikost podle vzdálenosti k podlaze) v žebříčku 192 nastavení nepřidaly nic nad stálou velikost.
6. Druhá nezávislá strategie pomůže, když má po nákladech Sharpe asi 0,5 a víc. S43 má v backtestu ~1,0, ale teprve běží nanečisto.

## Tři volby (S14f, Sharpe 0,86, brzda před cílem)
První číslo = tvar dnů 2010–19, druhé = 2020–26.
| Fáze 1 / 2, stop | První pokus do 3 let | První pokus bez limitu | Medián měsíců | Dva pokusy do 3 let | První pokus, slabší výhoda 0,5 | Bez výhody (štěstí) | Skutečné starty 2020–24 (59): prošlo / padlo | Skutečné starty 2010–19 (115) |
|---|---|---|---|---|---|---|---|---|
| 1,25 / 1,00, −2 % (dosud) | 56 / 63 % | stejné | 6 / 8 | 81 / 86 % | 44 / 43 % | 27 / 19 % | 50 / 9 | 60 / 55 |
| **0,75 / 0,75, −1,5 %** | **67 / 74 %** | 68 / 78 % | 11 / 15 | 85 / 86 % | 50 / 49 % | 28 / 16 % | 59 / 0 | 81 / 25 |
| 0,50 / 0,50, −1 % | 65 / 63 % | 81 / 91 % | 22 / 28 (bez limitu) | 71 / 64 % | 45 / 34 % | 20 / 7 % | 39 / 0 | 59 / 4 |

Zbytek do počtu startů nestihl skončit do 2 let. Starty se překrývají, nejsou to nezávislé pokusy, a S14f se v letech 2010–26 už mnohokrát prohlížela.
Velikosti 0,625 až 0,875 % vycházejí podobně, výběr proto nestojí na jednom přesném čísle.

## Jak se k návrhu došlo
1. Pravidlo zapsané předem (nejvyšší šance do 24 měsíců se 2 pokusy, výběr na 2010–19) vybralo 1,00 / 1,00 % se stopem −1,5 %. Na 2020–26 dalo 60,7 % proti 72,6 % u dosavadního plánu: **ověřením neprošlo**. Stop 1,5násobku velikosti zavíral dny, které se pak vrátily.
2. První návrh 1,00 / 1,00 % se stopem −2 % **risk manažer vetoval**: riziko na obchod 2 % proti limitu 1 %, chyběl týdenní stop, propad v testu nad 6 %. Čísla nezávisle přepočítal a seděla (odchylka do 2 startů a 1,5 p. b.).
3. Měřítko „do 24 měsíců“ trestalo malou sázku, i když FTMO limit nemá. Proto druhé měřítko: první pokus do 3 let, stop vždy 2× velikost. Tady vyšlo nejlíp 0,625–0,75 % na obou tvarech dnů.
4. Volba 0,75 % je tedy **úsudek po výpočtu**, ne předem zamčený výsledek.

## Druhá strategie: nejlepší scénář
S14f 0,86, korelace 0,19, stejné riziko, 0,75 % vol, stop −1,5 %, první pokus do 3 let (2010–19 / 2020–26):
| Sharpe druhé strategie | Šance |
|---|---|
| 0 | 51 / 59 % (horší než S14f sama) |
| 0,5 | 66 / 78 % (skoro jako S14f sama) |
| 1,0 | 80 / 92 % |

## Propad
- Největší propad od vrcholu při stálé 1 % vol: S14f −25,8 % (2010–19) a −18,9 % (2020–26); S14f + S43 −17,2 a −14,7 %. Limit FTMO −10 % se počítá od startu, ne od vrcholu.
- Účet na −6 % (dosavadní plán, Sharpe 0,86, 2020–26): šance klesne z 64 na 36 %. Třetina úspěšných pokusů byla někdy pod −6 %. Proto pauza a kontrola, ne konec.
- Na −6 % narazí při 0,75 % vol 44–52 % pokusů, při 0,50 % vol 24–37 %.

## Co je v rozporu s `ai-obchodni-tym/config/pravidla.yaml` (mění jen Duy)
- `denni_stop_pct: 3.0` počítá s limitem FTMO 5 %. Duyův účet má 3 %, takže rezerva je nula. Doporučení 1,5 (nebo 1,0 u opatrné varianty).
- `riziko_na_obchod_pct: 1.0`: volba 0,75 % potřebuje 1,5; volba 0,50 % pravidlo splní.
- `max_drawdown_pct: 6.0`: S14f ho nesplní při žádné použitelné velikosti, když se propad měří od vrcholu (při 0,50 % vol 14,3 % v 2010–19 a 8,4 % v 2020–26). Je potřeba říct, zda se měří od vrcholu, nebo od startu jako u FTMO. Do té doby platí veto risk manažera.

## Meze
- Sharpe 0,86 je ODHAD po zveřejnění studie a nákladech. Bez výhody žádné nastavení nepomůže.
- Stop se počítá na celý den, S14f mívá 1,45 obchodu na aktivní den; pauza −6 % a týdenní stop v těchto číslech nejsou (týdenní −4 % při 1,00 % vol šanci neubral, přepočet risk manažera).
- „Bez limitu“ předpokládá, že výhoda vydrží roky.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S14f|S14f]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje:** [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]]
- **Zmiňuje ji:** [[agenti/nastaveni/Riziko|Riziko]] · [[agenti/strategie/S14f QQQ|S14f na QQQ]] · [[agenti/strategie/S14f|S14f (pásmo šumu, Nasdaq)]] · [[docs/challenge-do-roka|Jak projít FTMO 2-Step do roka s > 50 % (21. 12. 2026) – ODHAD,…]] · [[docs/plan-challenge|Plán FTMO challenge se S14f (23. 12. 2026)]]
<!-- /souvisi -->
