# Risk management projektu (21. 12. 2026, návrh v1)

Duy 21. 12. 1:17: „vůbec nemáme při analýze risk management, to je brutálně důležité pro škálování portfolia“.
Co máme dosud: velikost podle volatility (páka min(4, 2 %/σ), Moreira & Muir 2017), FTMO Monte Carlo s denním limitem 3 % a max. ztrátou 10 %.
Co chybí: pevné pojistky během dne, pravidla při propadu, rozpočet rizika mezi strategiemi, pravidla škálování a vypínač při odchylce od backtestu.
Hodnoty jsou sladěné s rešerší quant researchera (`knihovna/risk-management/0-souhrn.md`, PR 17, větev claude/project-thread-vd2ih0) – jedna sada, ne dvě.
Hodnoty níže jsou **ODHAD k ověření testem** (každá změna velikosti = pokus do N, viz `docs/jak-backtest-lze.md`).

## 5 úrovní
| Úroveň | Pravidlo | Proč / zdroj |
|---|---|---|
| 1. Obchod | Expozice max. 4× (NQ notional / účet), max. ztráta obchodu ~nejhorší historický obchod (S14 OOS −511 bp na NQ × expozice) | Strop páky ze studie Zarattini 2024; nejhorší obchod z `vysledky/s14d_vysledky.json` |
| 2. Den | **Vlastní denní stop −1,5 %** účtu (včetně otevřené ztráty, stop u brokera): zavřít vše, do konce dne nic | Rešerše C (pod-fondy) + simulace B; FTMO limit 3 %; nejhorší den A2 −2,87 % je jen 0,13 % od limitu |
| 3. Propad účtu | Od −3 % od maxima riziko na ½; při −5 % od startu pauza a rozbor | Grossman & Zhou 1993 (riziko úměrné vzdálenosti od podlahy), rešerše C; FTMO max. ztráta 10 % |
| 4. Portfolio | Cílové riziko účtu 6–8 % ročně (≈ ⅒–⅛ Kelly); riziko na obchod 0,25–0,5 %; NQ + ES = jedno riziko (korelace 0,92 v S14b); zákaz přikupovat ke ztrátě | MacLean, Thorp, Ziemba 2010/11 (zlomek Kelly); rešerše A, C |
| 5. Model | Vypínač odchylky: po ≥ 100 živých/paper obchodech, když průměr čistě bp/obchod < backtest − 2 SE, strategie se zastaví a jde k soudu | Srovnání v `paper/s14_papir.py`; backtest 4,4 bp/obchod |

## Škálování (víc peněz / víc účtů)
1. Paper trading ≥ 100 obchodů (S14 ~1 obchod denně → ~5 měsíců) bez spuštění vypínače odchylky.
2. FTMO Free Trial s pravidly 1–3, změřený spread US100.
3. Jeden challenge. Další účet až po projití a 3 měsících bez porušení úrovně 2–3.
4. Velikost nikdy podle plného Kelly: Kelly je horní mez, při bariéře prop účtu menší sázka (MOZEK §5.5b, kap. 10). U S14 velikost určuje FTMO MC (cíl denní vol 0,40 %).
5. Víc účtů u stejné firmy se stejnou strategií = **stejné riziko vícekrát** (korelace 1). Škálovat přes nekorelované strategie, ne přes kopie.

## Výsledek testu S14e (21. 12.)
R1 + R2 doporučeno (IS ztráta financovaného účtu 8,9 → 0,5 %, výnos stejný); R3 jen pro financovaný účet, v challenge ne. `docs/test-s14e.md`.

## Další krok
Předregistrace: max. 3 volné parametry (denní stop, práh snížení, práh pauzy), přepočet blokovým bootstrapem na denních výnosech S14 bez holdoutu.
Pravidla 2 a 3 přidat do paper tradingu (stínově) a jednou je otestovat jako překryv na S14/A2 s předregistrací (předpověď: nižší FTMO
pravděpodobnost projití za rok, ale méně porušení; rozhoduje počet porušení limitu 3 % a max. propad).

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Paper trading|Paper trading]] · [[Mapa/Pojmy/Velikost pozice|Velikost pozice]]
- **Zmiňuje:** [[knihovna/risk-management/0-souhrn|Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)]] · [[docs/jak-backtest-lze|Jak backtest lže: kontrolní seznam před každým testem]] · [[docs/test-s14e|Test S14e: risk pravidla jako pojistka na S14 (21. 12. 2026)]]
- **Zmiňuje ji:** [[docs/pravidla-rizika-s30|Pravidla rizika pro FTMO 2-Step Swing 100k (návrh, 22. 12. 2026)]] · [[docs/slepa-mista|Registr slepých míst]] · [[docs/strategie-s14e-prereg|S14e předregistrace: risk pravidla (překryv) na S14 (21. 12. 2026)]] · [[runs/S14e-soud/podklady|S14e-soud: podklady]]
<!-- /souvisi -->
