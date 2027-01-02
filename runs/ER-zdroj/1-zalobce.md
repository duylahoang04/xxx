# 1. kolo – Žalobce: ER + logistická regrese jako filtr režimu (NQ)
(Zapsáno hlavní relací z výstupu agenta žalobce, který nemá nástroj pro zápis.)

**1. Největší riziko:** Nápad stojí na videu bez kódu, dat a popisu strategie. Naše vlastní měření ukazuje, že model ER skoro nepředpoví (OOS AUC 0,529), a na celém období přidal Sharpe jen +0,01.

## 2. Útoky (tvrzení | číslo | zdroj)
| # | Tvrzení | Číslo | Zdroj |
|---|---|---|---|
| 1 | Model nepředpovídá, co má | OOS AUC 0,529 (0,5 = náhoda), IS 0,564. Autokorelace ER lag 1 = −0,07, lag 5 = 0,00. | podklady.md ř. 16–17 |
| 2 | Jediný použitelný signál je volatilita, ne trend vs chop | Horní vs dolní třetina predikce: ER zítra 0,136 vs 0,126 (skoro stejné), \|pohyb\| 107 vs 77 bp. | ř. 18 |
| 3 | Na celém období nic | Sharpe 1,42 → 1,43 (+0,01), 829 obchodů, 2020–2026. PF 1,379 → 1,481 je v rámci šumu. | ř. 6, 19 |
| 4 | Celé "zlepšení" je z krátkého úseku | OOS 384 seancí (~1,5 roku): Sharpe 0,87 → 1,24. SE Sharpe ≈ 0,8, takže rozdíl 0,37 je asi 0,5 směrodatné chyby. | ř. 7, 19 |
| 5 | Nezkontrolovatelné | Strategie nepopsaná. Náklady, slippage a velikost kontraktů neuvedeny. Žádný kód, data ani studie. | ř. 6, 8 |
| 6 | Vnitřní nesrovnalost | Práh "horní čtvrtina" 0,077, ale příklad ER 0,22 se do ní nevejde. Vzorec nebo práh nesedí. | ř. 4 |
| 7 | Přeučení | 15 vstupů + 2 prahy (0,457 / 0,560) + 3 třídy. Prahy mohly být vybrány na datech, kde se "OOS" hodnotí. ODHAD: přes 17 stupňů volnosti na ~3 500 seancí s ER téměř bez paměti. | ř. 5 |
| 8 | Překryv s naším holdoutem | Jejich OOS 2025–26 se kryje s naším zamčeným holdoutem 12/2025+. Nesmíme ho číst, takže nemáme čím ověřit. | ř. 20 |
| 9 | Počet pokusů projektu | N = 141. Naše S14 (nejlepší výsledek) přesto neprošla DSR (0,73, laťka náhody Sharpe 0,99). Další filtr by laťku zvýšil. | test-s14.md ř. 27; podklady ř. 20 |
| 10 | Režim | S14 má IS 2010–18 čistý Sharpe 0,25 a výhodu hlavně v 2020–24. Filtr "trend vs chop" by přibyl na strategii, která už je závislá na režimu. | test-s14.md ř. 16, 36 |
| 11 | Kdo vydělává | Zdroj je video (ODHAD: prodej kurzu nebo kanálu). Autor nemá výhodu, pokud model nepředpovídá. Peníze vydělává ten, kdo prodává. | původ |
| 12 | Pravidlo Duy 20. 12. | Kdo je na druhé straně a proč prodělává? Zdroj to neříká. Typ výhody by byl "chyba lidí" (lidé vnímají trend), tedy slábnutí po zveřejnění (McLean & Pontiff −58 %). | CLAUDE.md |

## 3. Co uznávám
- ER je Kaufmanova veřejná míra a variance ratio je z Lo & MacKinlay (1988), takže vzorce nejsou vymyšlené. Původ ER je ale jen z paměti.
- Naše kontrola je poctivá (holdout nečten, dny s rolováním vynechány). Efekt na volatilitu existuje, ale ten umíme získat jednodušeji bez 15 parametrů.
- Žádný z útoků nepoužívá holdout.

## 4. Co by mě přesvědčilo (požadavek na test)
1. Předregistrace PŘED během: jedna definice ER, max. 3 vstupy a 1 práh, bez ladění.
2. OOS AUC ≥ 0,55 s intervalem spolehlivosti nad 0,5 (bootstrap po blocích) na 2020–11/2025.
3. Přidaná hodnota na S14 po nákladech (1,5 ticku/stranu, 2× náklady): rozdíl Sharpe ≥ +0,3 a obě poloviny OOS kladné. Porovnat s jednoduchým filtrem podle včerejší realizované volatility; pokud je výsledek stejný, ER nepřidává nic.
4. DSR s N = 141+ ≥ 0,95. Holdout otevřít jen při splnění všeho výše.
5. Odpověď na otázku "kdo je na druhé straně" s typem výhody.

## Kdy soud rovnou zamítne
- OOS AUC nepřeskočí 0,55 nebo jednoduchý filtr podle volatility dá stejný výsledek.
- Ověření by vyžadovalo placená data, kód nebo kurz (pravidlo 0 Kč).
- Test na holdoutu nebo datech překrývajících se s ním.

Doporučení Žalobce: zamítnout jako filtr strategie. Zachovat jen poznatek "ER je skoro nepředvídatelný a slabě se vrací; předpověditelná je hlavně volatilita".

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Holdout|Holdout]] · [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Stejný soud:** [[runs/ER-zdroj/1-obhajce|ER-zdroj: 1-obhajce]] · [[runs/ER-zdroj/verdikt|ER-zdroj: verdikt]]
- **Zmiňuje:** [[runs/ER-zdroj/podklady|ER-zdroj: podklady]] · [[docs/test-s14|Test S14: intradenní momentum „pásmo šumu“ na NQ – NEPROŠLA (6 z…]]
<!-- /souvisi -->
