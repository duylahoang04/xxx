# S13 v2 – Žalobce, 2. kolo · 19. 12. 2026
[D] = vlastní rychlý výpočet na ES 1h < 2025-12-01 (přední kontrakt dle objemu, hrubě, bp/hod; ODHAD přesnosti, holdout nečten). Ostatní čísla: docs/test-s13.md, vysledky/s13_souhrn.json, docs/test-s12.md.

## 1. Co uznávám (je to pravda)
- Obhájce přiznal slabiny sám: v1 = 1/7, vše 2010–25 je viděné, WF/PBO „jen vyřadí, nepotvrdí“, hodinový profil bez struktury. Souhlasím.
- Mřížka je lepší než moje „6 pokusů“ v tom, že má PBO a stabilitu volby (kr. 8). Hrubý efekt je kladný v obou obdobích (s13_souhrn: 0,50 / 0,37).
- Test stojí 0 Kč a pár sekund. Proti samotnému spuštění nic nemám; jde o to, co by výsledek znamenal.

## 2. Útoky na design
1. **12 konfigurací není 12 nezávislých pokusů, ale jejich ladění je pořád ladění.** B (podmnožina Cal+den 1) vychází z viděného rozkladu S12 (Cal 0,89 vs. Thr 0,14, docs/test-s12.md) – podmnožina byla vybrána PO pohledu na výnos. Ne předem.
2. **Hodina 9:00 přidaná po NQ.** Okno A vzniklo z nálezu NQ 0,60 (N+1). Na ES samotném [D]: hodina 9 = +0,44 bp, t = 0,87 (neprůkazné); nejlepší z 7 seančních hodin je 11:00 (+0,99, t = 2,2) – typický „nejlepší z 24“ šum. Obhájcovo +0,31 bp/den (Sharpe 0,43) je v rámci SE ~0,26 stejné jako nula.
3. **Filtr režimu C = nový stupeň volnosti na 15 letech.** Režim „po 03/2023 čistě 0,83 vs. 0,13/0,18“ (s13_souhrn) ukazuje, že efekt skáče; filtr vol. mediánu to může jen přilepit na viděnou řadu. Bez předregistrovaného prahu (medián? kvantil? 20 d?) je to další volný parametr.
4. **Rolling WF 60/12 má slabou sílu.** OOS blok = 12 měsíců → SE Sharpe ≈ 1,0 na blok (ODHAD 1/√1), IS 60 měs. SE ≈ 0,45. Výběr nejlepší z 12 podle IS rozdílů o 0,1–0,2 je výběr šumu; kr. 8 (≥ 7 z 11 oken) to jen částečně hlídá, protože sousední konfigurace se překrývají.
5. **DSR s N ≈ 16 je uměle mírné.** Projekt už má N = 127 před S13 (docs/strategie-s12-prereg.md); S12 s tímto N dostala DSR 0,02 (test-s12.md). Laťka „DSR ≥ 0,5“ s N = 16 je ~polovina jistoty při 8× menším N. Poctivě N ≈ 127 + 12 + v1 = **~140** (nebo aspoň 133 jako v mém 1. kole). Efektivní N nižší kvůli korelaci, ale musí se **změřit** (průměrná korelace konfigurací), ne odhadnout.
6. **Náklad 1,6 bp je ODHAD a hlavní páka výsledku.** v1: hrubě 2,0 bp/den, náklad 1,29 → 65 % zisku; 2× náklady −0,13. Změna nákladu o 0,3 bp posune čistý Sharpe víc než celé ladění oken.
7. **Kritérium 1 (WF OOS ≥ 0,5) a kr. 3 spolu nesedí:** čistý 0,5 při hrubém ~0,44 (v1) není dosažitelné; proti tomu hrubý Sharpe ≥ 1,0 by DSR chtěl. Neprojde-li ani nejlepší IS konfigurace hrubě ≥ 0,5, je test mrtvý ještě před WF.
8. **ES vs. NQ „potvrzení“:** NQ je viděné a s ES silně korelované (korelace v seanci ODHAD ~0,9, neměřeno) → nezávislé potvrzení to není. YM/RTY chybí → žádný skutečně nezávislý trh. Zbývá jen holdout (~0,9 r., SE ≈ 1,0): nic nepotvrdí.

## 3. MINIMÁLNÍ podmínky, aby výsledek něco znamenal
a) Před během zamknout (git/hash): přesný práh filtru C, přesné definice A/B, náklad (změřený z FTMO poplatků + spreadu, ne ODHAD), N pro DSR.
b) DSR počítat s N ≥ 133 (poctivé, včetně 12 + v1 + S12 + NQ diagnostiky); práh DSR ≥ 0,95 **nebo** výslovně přiznat, že ≥ 0,5 je „nezamítnuto“, ne „prokázáno“.
c) Změřit efektivní N (korelace 12 konfigurací) a PBO s 16 bloky; PBO ≤ 0,30.
d) Hrubý Sharpe vítěze v IS (2010–19) ≥ 0,5 a čistý ≥ 0,3 při 2× nákladech > 0.
e) Bez konfigurací B a C v hlavním výběru, pokud nemají zdůvodnění zapsané před pohledem na výnos (jinak „explorativní“, mimo kritéria).
f) Obrácený signál < 0, zpoždění > 0, rok se ztrátou > 6 % = konec.

## 4. Kdy soud test rovnou zamítá
- Pokud nejlepší konfigurace má **hrubý IS Sharpe < 0,5** (náklady 1,6 bp ji vždy sní) → S13 uzavřena, WF se nespouští.
- Pokud DSR (N ≥ 133) < 0,5 u nejlepší konfigurace nebo PBO > 0,5.
- Pokud se poprvé „opraví“ prahy (N=16, DSR 0,5, náklad) až po výsledku.
- Jedno neúspěšné v2 = S13 uzavřena, žádné v3, holdout se neotvírá.
Realistické očekávání (ODHAD): šance na smysluplné projití ≤ 10–15 %, ne 25 %; převažuje „uzavřít“.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/S13v2|S13v2]]
- **Témata:** [[Mapa/Pojmy/Deflated Sharpe|Deflated Sharpe]] · [[Mapa/Pojmy/Přeučení|Přeučení]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Stejný soud:** [[runs/S13v2/1-obhajce|S13v2: 1-obhajce]] · [[runs/S13v2/1-zalobce|S13v2: 1-zalobce]] · [[runs/S13v2/2-obhajce|S13v2: 2-obhajce]] · [[runs/S13v2/podklady|S13v2: podklady]] · [[runs/S13v2/verdikt|S13v2: verdikt]]
- **Zmiňuje:** [[docs/test-s13|S13 výsledek (18. 12. 2026): převažování jen během seance na ES –…]] · [[docs/test-s12|S12 výsledek (18. 12. 2026): převažování 60/40 na US500 CFD –…]] · [[docs/strategie-s12-prereg|S12 předregistrace (ZAMČENO po soudu 18. 12. 2026): převažování…]]
<!-- /souvisi -->
