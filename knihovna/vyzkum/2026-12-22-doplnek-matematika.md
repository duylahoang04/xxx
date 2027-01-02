# Doplněk k S14f: co musí umět a jak ho spravedlivě testovat (matematika), 22. 12. 2026
Žádná skutečná druhá strategie se netestovala, N se nemění. Doplněk je umělý (zadaný Sharpe, korelace, tvar). Ze S14f se bral jen tvar dnů, její Sharpe je zadaný: 1,0 / 0,8 / 0,5.
Skript `scripts/doplnek_matematika.py`, všechna čísla `vysledky/doplnek_matematika.json`.

## 1. Závěr
1. Doplněk se Sharpe 0,5 po nákladech a nulovou korelací zvedne šanci projít do roka asi **o 4 p. b.** (47 → 52 % při S14f 0,8), Sharpe 0,8 o 9–10 p. b. Pod Sharpe ~0,2–0,3 nepomáhá vůbec. Ztrátové měsíce skoro neubudou (41 → 40 %).
2. Laťka „DSR ≥ 0,95 s N = 213“ je pro předem zamčený doplněk fakticky zákaz: i strategie s pravým Sharpe 1,0 jí po 10 letech projde jen v 6 % případů. Lepší je test přírůstku k S14f, ale ani ten Sharpe 0,5 za 10 let spolehlivě nepozná (síla 48 %).
3. Větší a jistější páky už máme: menší velikost bez termínu (55 → 64–84 % celkem) a opakovaný pokus. Nižší náklady (+0,12 Sharpe) dají totéž co doplněk se Sharpe 0,5.

## 2. Jak se počítalo
- 20 000 cest po 6 letech, bloky 20 dní ze S14f 12/2010–11/2026, pevné semínko, všude stejné cesty. Dělba rizika se vybírala na 6 000 cestách a hodnotila na zbylých 14 000. Chyba čísla ~0,4 p. b.; rozdíly pod ~1 p. b. neber vážně.
- Účet podle `docs/pravidla-rizika-s30.md`: 1,25 % / 1,00 % denní vol, půlka na posledních 2 %, denní stop −2 %, limity −3 % a −10 %, cíle 10 % + 6 %. Výplata: funded 0,75 %, od +2 %, nejdřív 10. obchodní den. **Jeden pokus**, pokud není řečeno jinak.
- Kontrola: samotná S14f sedí na `politika_s30.py` do ~1 p. b. (47,7 proti 46,9). Bez výhody: simulace 28,7 %, vzorec 28,5 %. Doplněk má zadaný Sharpe, šikmost i korelaci na ±0,02 (šikmost ±0,1).
- Dvě chyby první verze, opravené: (a) záporně korelovaný doplněk běžel celý před S14f, (b) stop zadarmo uřízl ztráty šikmých strategií. Šikmé strategie proto ztrácejí skokem, stop je nezachytí.

**S14f samotná**
| Sharpe | projde bez limitu | do 12 měs. | medián | ztrátové měsíce | první výplata |
|---|---|---|---|---|---|
| 1,0 | 63 % | 55 % | 6,6 měs. | 39 % | 60 % |
| 0,8 | 55 % | 47 % | 6,8 | 41 % | 51 % |
| 0,5 | 43 % | 36 % | 6,9 | 46 % | 37 % |

## 3. Mřížka doplňku (S14f 0,8, nejlepší dělba, změna proti samotné S14f při stejné celkové vol)
Symetrický doplněk, 120 dní ročně. V závorce podíl rizika doplňku.
| Korelace | Sharpe 0,3 | 0,5 | 0,8 | 1,0 | 0,5: projde / výplata / ztr. měsíce |
|---|---|---|---|---|---|
| −0,3 | +5 (30 %) | +9 (40 %) | +16 (50 %) | +21 (50 %) | +7 / +9 / −3 |
| 0 | +1 (20 %) | **+4 (40 %)** | +10 (40 %) | +13 (40 %) | +2 / +3 / −2 |
| +0,2 | −1 (10 %) | +1 (30 %) | +6 (40 %) | +10 (40 %) | 0 / +1 / −1 |

- **Počet dní skoro nerozhoduje.** Při korelaci 0 a Sharpe 0,5: 50 dní +3, 120 dní +4, 250 dní +4. Při 50 dnech je ale den s obchodem 2,2× větší.
- **Dělba 2/3 S14f + 1/3 doplněk** je do ~1 p. b. od nejlepší, pokud Sharpe doplňku nepřesáhne 0,5 a korelace je kolem nuly. Půl na půl při Sharpe 0,5 dá jen +2 a při 0,3 už −3.
- **Krátká volatilita (velká ztráta skokem) účet zabíjí.** Korelace 0, Sharpe 0,5, 120 dní, změna do 12 měsíců:

| Tvar | podíl 10–20 % (nejlepší) | podíl 1/3 | podíl 1/2 |
|---|---|---|---|
| symetrický | +4 (při 40 %) | +4 | +2 |
| šikmost −2 | +2 | **−5** | **−21** |
| šikmost −4 | +2 | **−10** | **−23** |

Ani Sharpe 1,0 to při třetině rizika nespraví (+2 a −5). Důvod je limit −3 % za den.

## 4. Minimální Sharpe doplňku (podíl 1/3, symetrický, do 12 měsíců)
| Korelace | S14f 1,0: pomáhá od / +5 p. b. od | S14f 0,8 | S14f 0,5 |
|---|---|---|---|
| −0,3 | 0,0 / 0,30 | 0,0 / 0,28 | 0,0 / 0,26 |
| −0,1 | 0,19 / 0,51 | 0,15 / 0,46 | 0,05 / 0,37 |
| 0 | **0,29 / 0,62** | **0,22 / 0,54** | 0,10 / 0,42 |
| +0,2 | 0,48 / 0,84 | 0,39 / 0,73 | 0,22 / 0,58 |
| +0,4 | 0,71 / 1,08 | 0,60 / 0,95 | 0,40 / 0,77 |

Teorie: při nekonečně malém podílu stačí Sharpe > korelace × Sharpe S14f. Při půl na půl je potřeba víc (korelace 0, S14f 0,8: 0,38).

**„Vydělává právě tehdy, když S14f ztrácí“ skoro nic nepřidá** (S14f 0,8, doplněk 0,5, podíl 1/3, do 12 měsíců):
| nezávislý | celý zisk ve ztrátových dnech S14f | celý zisk ve ztrátových měsících | korelace −0,15 | korelace −0,3 |
|---|---|---|---|---|
| 51,9 % | 52,1 % | 52,4 % | 53,9 % | 56,3 % |

- Sharpe 0,5 je jen 0,03 denní volatility na den. I když celý zisk padne do ztrátových dnů S14f, vznikne korelace jen −0,02. Pomáhají až **opačné výkyvy**, tedy korelace −0,2 a níž.
- Korelace se za 10 let změří na ±0,02, Sharpe jen na ±0,32. Bránu č. 2 proto měř korelací, ne tabulkou „zisk v klidných dnech“.
- Pozor na pořadí: když doplněk s korelací −0,3 doběhne celý dřív než S14f, společný stop −2 % vypne S14f v jejích nejlepších dnech a šance klesne na **43 %** (pod samotnou S14f).

## 5. Síla testu
Kolik let dat dá 80% šanci poznat výhodu (jednostranně 5 %):
| Pravý Sharpe | t-test, korelace 0 | přírůstek, korelace −0,3 | přírůstek, +0,2 | jedno pravidlo na 5 trzích (vzájemně 0,3) | DSR N 213 |
|---|---|---|---|---|---|
| 0,5 | **25 let** | 10 | 51 | 11 | nikdy |
| 0,8 | **10 let** | 5 | 15 | 4 | nikdy |
| 1,0 | **6 let** | 4 | 8 | 3 | ~5 000 let |

DSR N 213 chce naměřený Sharpe 1,98 (5 let), 1,49 (10 let), 1,39 (15 let). Laťka náhody sama je od 8 let dat 0,96, protože `strazce_dat.py` má spodní mez rozptylu.

Kritéria na 10 letech, korelace 0 (kolik % projde):
| Kritérium | pravý 0 (falešně) | 0,3 | 0,5 | 0,8 | 1,0 |
|---|---|---|---|---|---|
| DSR ≥ 0,95, N 213 | 0 | 0 | 0,1 | 2 | 6 |
| DSR ≥ 0,95, N 13 | 0 | 1 | 3 | 16 | 37 |
| rozdíl Sharpe (2/3+1/3) − S14f, p ≤ 5 % | 1 | 9 | 24 | 60 | 81 |
| **přírůstek k S14f, p ≤ 5 %** | **5** | 24 | **48** | **82** | 94 |
| přírůstek, p ≤ 10 % | 10 | 37 | 62 | 90 | 97 |
| t-test součtu portfolia | **76** | 88 | 93 | 97 | 99 |

- **t-test součtu nepoužívat:** projde i s doplňkem bez výhody, protože ho nese S14f.
- Nejlepší práh podle užitku pro challenge: p ≤ 3 % při přísném předpokladu (15 % kandidátů opravdu pomáhá, ODHAD), p ≤ 10 % při středním (30 %, ODHAD). **p ≤ 5 % je blízko optima v obou.** Z přijatých pak bude špatných 28 %, resp. 13 %.
- **Skrytý ocas:** strategie bez výhody se šikmostí −10 a 50 obchody ročně projde prostým t-testem za 3 roky v 18 % místo 5 %. Se započtenou šikmostí (PSR) v 8 %.

### Je N = 213 pro doplněk zbytečně přísné?
Ano, když je pravidlo opsané ze studie, zamčené a otevřené jednou na neviděných datech. N opravuje výběr nejlepšího z 213 pokusů a takový kandidát tím výběrem neprošel. Ne, když se cokoli vybíralo na našich datech.
Cena mírnější laťky je skutečná: při 5 zamčených kandidátech s p ≤ 5 % projde aspoň jeden falešný ve 23 %, při 13 ve 49 % (s p ≤ 1 % v 5 % a 12 %). Změnu laťky musí schválit Duy a musí platit od příštího kandidáta, ne zpětně.

### Návrh kritéria pro DOPLNĚK
1. Pravidlo zamčené předem, neviděný trh nebo období, jedno otevření. Víc trhů = jeden společný test koše. Varianty viděné při návrhu → DSR s jejich počtem.
2. **t = (Sharpe doplňku − max(korelace; 0) × 0,8) × √let / √(1 − korelace²).** Zápornou korelaci počítej jako 0 (nemusí vydržet), za S14f dosaď 0,8, ne historii. Použij chybu se šikmostí (PSR).
3. **t ≥ 2,33 (p ≤ 1 %) = PROŠEL. t 1,65 až 2,33 = KANDIDÁT:** jen stín v paperu, nejvýš 1/3 rizika. Pod 1,65 konec. Na 10 letech to je Sharpe 0,74 a 0,52.
4. Pojistka proti ocasu: nejhorší den × 2 při podílu 1/3 nesmí stát víc než 1,5 % účtu (ODHAD), a 2× náklady > 0.
5. U každého výsledku uvádět počet už otevřených zamčených doplňků K a šanci falešného průchodu 1 − 0,95^K.

## 6. Bez druhého modelu (S14f 0,8, jeden pokus; dnes 55 % bez limitu, 47 % do 12 měsíců)
| Možnost | projde bez limitu | do 12 měs. | medián | poznámka |
|---|---|---|---|---|
| Náklady 0,975 → 0,375 b/stranu | 60 % | 52 % | 6,7 | +0,12 Sharpe z `docs/test-s32.md`; reálné na futures, na CFD FTMO nedoložené |
| Velikost 1,00 / 0,75 | **64 %** | 40 % | 10 | výplata 60 místo 51 % |
| Velikost 0,75 / 0,75 | **69 %** | 30 % | 13 | |
| Velikost 0,50 / 0,50 | **84 %** | 7 % | 25 | jen pro trpělivé |
| Velikost 2,00 / 1,50 | 37 % | 37 % | 3,5 | rychlejší, horší |
| Opakovat po neúspěchu (1,25 / 1,00) | 91 % do 24 měs. | 61 % | – | průměrně 1,5–1,7 pokusu; bez výhody do roka taky 33 % |
| Druhý účet, stejná strategie, start o 3 měsíce později | – | aspoň jeden 62 % | – | dvojí poplatek; stejný start = stejný výsledek |

- **Čekání na paper výhodu nedokáže:** za 6 měsíců je chyba Sharpe ±1,4, za rok ±1,0. Paper ověří jen provedení a náklady.
- **S doplňkem raději dvakrát totéž spojení než každý model na svém účtu:** Sharpe 0,5 → v průměru 1,04 proti 0,84 projitého účtu ze dvou. Aspoň jeden účet ale projde častěji při rozdělení (67 %).

## 7. Úplně nový model bez S14f
Projít do roka v ≥ 70 % na **jeden pokus** chce čistý Sharpe **~1,6–1,7** (symetrický, obchod denně), ~1,8–1,9 při 50 obchodních dnech, ~1,5 s tvarem S14f. S **opakovanými pokusy** stačí ~0,85–1,15 (denně), resp. ~1,45–1,6 (50 dní). Se šikmostí −2 a horší to nejde ani se Sharpe 3.

## 8. Slabiny
- Umělý doplněk má stálý Sharpe a korelaci. Skutečná výhoda slábne a korelace v krizi roste, takže skutečný přínos bude spíš menší.
- Šikmé tvary jsou přísný případ (celá ztráta naráz). Kdyby stop část zachytil, škoda je menší.
- Předpoklady o podílu dobrých kandidátů jsou ODHAD. Průběh dne u doplňku je Brownův most, ne skutečná data.
- Základ metody: DSR Bailey & López de Prado (vzorec v `scripts/strazce_dat.py`); test přírůstku = test alfy ke stávajícímu portfoliu, [Gibbons, Ross, Shanken 1989](https://doi.org/10.2307/1913625) (ověřen název a časopis, text nečten).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Holdout|Holdout]]
- **Zmiňuje:** [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[docs/test-s32|Test S32: S14f s velikostí podle síly dne a směru noci (22. 12. 2026)]]
<!-- /souvisi -->
