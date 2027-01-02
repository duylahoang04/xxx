# S13 v2 – Obhájce, 2. kolo · 19. 12. 2026
Čísla jen ze souborů repa (docs/test-s13.md, vysledky/s13_souhrn.json, docs/test-s12.md) a z mého 1. kola [D]. Nic nového nepočítáno.

## 1. Odpovědi na Žalobce (bod po bodu)
1. Malý vzorek (SE 0,26): UZNÁVÁM. v1 0,16 je 0,6 SE od nuly. Proto kritérium 0,4 nestačí → viz laťky níže.
2. Počet pokusů N=127→128+: UZNÁVÁM. Můj zdůvodnění „efektivní N je menší“ je ODHAD bez měření; počítám plné N=133.
3. Ladění na viděných datech: UZNÁVÁM. Všechna ES data 2010–11/2025 jsou viděná; WF/PBO mohou jen vyřadit, ne potvrdit. Potvrzení musí přijít z nezávislého trhu a z holdoutu.
4. NQ 0,60 vs. ES 0,16 = výběr nejlepšího: UZNÁVÁM jako hlavní vysvětlení. NQ neberu jako důkaz, jen jako nezávislou kontrolu stejného znaménka.
5. Náklad 65 % hrubého zisku, 1,6 bp je ODHAD: UZNÁVÁM. Náklad se musí změřit (MT5 Free Trial / poplatky FTMO) před testem, ne po něm.
6. Skoky mezi obdobími (0,18 / 0,13 / 0,83 od 03/2023): UZNÁVÁM. „Od 2023“ nepoužívám jako argument ani kritérium.
7. Zveřejnění studie: UZNÁVÁM jako ODHAD poklesu; studie sama má 1961–97 nulu (kartička NBER, tab. 4).
8. Rozklad už viděné řady: UZNÁVÁM; „seance je speciální“ už nehájím (hodinový profil [D] je bez struktury).
9. FTMO Futures (+2,7 p. b. vs. potřeba +10): UZNÁVÁM; v v2 je to tvrdé kritérium, ne bonus.
10. Šance ~15–20 %: nesporuji. Moje ~25 % šance z 1. kola je ODHAD; beru Žalobcovu spodní hranici.
Co NEUZNÁVÁM: že je to „nulový signál“. Hrubý Sharpe je kladný ve všech obdobích (2010–19 0,50, 2020+ 0,37 – připouští i Žalobce) a v1 prošla kritériem 3 (obrácený signál −0,73). Neprošel čistý zisk po nákladech, ne směr. Proto levná kontrola dává smysl, hledání ne.

## 2. Co z mého 1. kola STAHUJI
- Podmnožiny signálu (B) a filtr režimu (C): jsou to ladění signálu po pohledu na výnosy. Pryč. Signál = plný S12 z w33554 beze změny.
- Mřížku 12 konfigurací a „vítěz podle IS Sharpe“ v 11 oknech: zbytečná složitost při 6 pokusech. Pryč.

## 3. KONEČNÝ design (předregistrovat před během, 0 Kč)
- **Pokusy: přesně 6** = 3 okna × 2 trhy. Okna (z mikrostruktury, před pohledem na výnos): 10:00–16:00 (jako v1), 9:30–16:00, 10:00–15:30 ET. Trhy: ES (hlavní), NQ (NQ 1m máme). ES 1h data neumí 9:30 ani 15:30 → u ES jen přibližně (svíčka 9:00; ODHAD, označit) nebo okno vynechat a pokus nenahrazovat jiným. Do tabulky N se zapíše 127 → 133 (DSR s N=133, ne zmenšeným).
- **Neladí se:** váhy, prahy 1,5 %, kalendář, δ, 60/40, vol cíl 10 %, strop 3×, výstup. Žádný nový filtr.
- **Výběr okna:** jen z IS 2010–2016 (čistý Sharpe), pak jedno okno zmrazit. OOS = 2017–2019 a 2020–11/2025, bez změny parametrů (kotvený walk-forward, jak chce Žalobce).
- **PBO (CSCV, 16 bloků, 6 variant):** ≤ 0,30.
- **Náklad:** změřit před během (spread/poplatky MES, limitní vstup); ODHAD 1,6 bp jen jako záloha a výsledek se tak označí.
- **Laťky (všechny):** (1) čistý OOS Sharpe ≥ 0,5 celkem a ≥ 0,3 v obou obdobích; (2) PBO ≤ 0,30; (3) DSR(N=133) ≥ 0,5 [= čistý Sharpe zhruba ≥ 0,66 podle Žalobcova čísla laťky; přísnější než kritérium 1, nepřeháním na 0,95, které by vyžadovalo hrubý Sharpe ~1,0 a byl by to skrytý zákaz]; (4) alfa nad long-only t ≥ 2; (5) obrácený < 0, posun 5 dní < ½, zpoždění > 0; (6) 2× náklady ≥ 0,3, bez nejlepšího měsíce ≥ 0,4, žádný rok se ztrátou > 6 %; (7) FTMO MC ≥ nula + 10 p. b. (v1: 16,4 % vs. 13,7 %); (8) potvrzení na druhém trhu bez ladění: stejné znaménko a Sharpe ≥ 0,3 (ES vybírá, NQ potvrzuje; YM/RTY nemáme a nekupujeme).
- **Holdout 12/2025–11/2026:** jednou, jen jedna zmrazená konfigurace, jen při splnění 1–8. Neotvírám a nečtu ho před tím.

## 4. Stop pravidlo
- Selže libovolné kritérium 1–8 → S13 **uzavřena**, žádné v3, žádné „ještě jedno okno“. Zapsat do journal/chyby.md a docs/POSTUP.md.
- Cena: skript pár sekund, 0 Kč. Před během zapsat očekávání: ~15–25 % šance (ODHAD), takže výchozí závěr je „převažování uzavřeno“.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/SP500|SP500]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Přeučení|Přeučení]]
- **Stejný soud:** [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]] · [[runs/S13v2/2-zalobce|S13v2: 2-zalobce]] · [[runs/S13v2/podklady|S13v2: podklady]] · [[runs/S13v2/verdikt|S13v2: verdikt]]
- **Zmiňuje:** [[docs/test-s13|S13 výsledek (18. 12. 2026): převažování jen během seance na ES –…]] · [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]] · [[journal/chyby|Deník chyb]] · [[docs/POSTUP|Postup: co jsme udělali a jak jsme k tomu došli]]
<!-- /souvisi -->
