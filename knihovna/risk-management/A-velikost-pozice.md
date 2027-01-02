---
name: A-velikost-pozice
description: Studie o velikosti pozice a řízení rizika (vol targeting, Kelly, risk parity, 1/N) a pravidla pro FTMO s výpočtem. Ověřeno přes OpenAlex 21. 12. 2026.
---
# Velikost pozice a řízení rizika portfolia – studie a použití pro FTMO

Ověření: název, rok, časopis a DOI potvrzeny přes OpenAlex API (21. 12. 2026). Čísla označená
**[Z PAMĚTI]** jsem neověřil v textu studie (SSRN dává 403, plné texty nestaženy) – před použitím ověřit.
Čísla v abstraktu (ověřená) jsou bez značky.

## Tabulka studií
| Autor, rok | Zdroj (DOI) | Hlavní zjištění | Platí mimo vzorek / po nákladech? |
|---|---|---|---|
| Moreira & Muir 2017 | J. Finance, 10.1111/jofi.12513 | Portfolio, které při vysoké volatilitě snižuje expozici, dává vyšší Sharpe a „alfu“ u trhu, value, momentum, carry aj.; volatilita se mění, ale očekávaný výnos ne úměrně. Odhad zlepšení Sharpe trhu cca +0,1–0,2 [Z PAMĚTI] | Spor: výsledek využívá informaci z celého vzorku (viz Cederburg). Náklady v původní práci malé/neuvažované |
| Cederburg, O'Doherty, Wang 2020 | J. Financial Econ., 10.1016/j.jfineco.2020.04.015 | Kritika: ve 103 strategiích realizovatelná (v čase odhadnutá) verze většinou nepřekonává prostý buy-and-hold; zisk zmizí po nákladech a bez „budoucí“ znalosti [Z PAMĚTI – abstrakt nenačten] | Ano, výslovně testováno mimo vzorek: výhoda je slabá |
| DeMiguel, Martín-Utrera, Uppal 2024 | J. Finance, 10.1111/jofi.13395 | Pohled přes více faktorů: vol-managed zisk vyžaduje kombinaci faktorů; samotné škálování jednoho faktoru nestačí (závěr dle názvu/DOI, abstrakt nenačten) [Z PAMĚTI] | Po transakčních nákladech menší; ověřit v plném textu |
| Barroso & Santa-Clara 2015 | J. Financial Econ., 10.1016/j.jfineco.2014.11.010 | Momentum má extrémní „záseky“; škálování podle jeho realizované volatility zhruba zdvojnásobí Sharpe (≈0,53→0,97 [Z PAMĚTI]) a odstraní krachy | Konkrétně momentum, ne obecně; po nákladech zisk klesá |
| Harvey, Hoyle, Korgaonkar, Rattray, Sargaison, Van Hemert 2018 | J. Portfolio Mgmt 45(1), 10.3905/jpm.2018.45.1.014 | Vol targeting zvyšuje Sharpe jen u rizikových aktiv (akcie, úvěry – „leverage effect“); u dluhopisů, měn, komodit je vliv zanedbatelný. **Ale u všech tříd snižuje pravděpodobnost extrémních výnosů a levé ocasy** (extrémní dny nastávají při vysoké volatilitě, kdy je expozice malá) | Data více tříd aktiv, desítky let [Z PAMĚTI: od 1926 u akcií]. Hlavní přínos = kontrola ocasu, ne Sharpe |
| Kelly 1956 | Bell Syst. Tech. J., 10.1002/j.1538-7305.1956.tb03809.x | Frakce kapitálu maximalizující dlouhodobý exponenciální růst; růst = informační rychlost. Pro spojitý případ f* = μ/σ² | Teorie; předpokládá přesně známé μ a σ |
| MacLean, Thorp, Ziemba 2010/11 | Quant. Finance, 10.1080/14697688.2010.506108 | Plný Kelly: nejvyšší růst, ale velmi hluboké propady a velký rozptyl; **frakční Kelly** (½, ¼) obětuje málo růstu za výrazně menší propady. Plný Kelly při chybě v odhadu μ vede k přestřelení a ztrátě | Dlouhé simulace i reálná data (Thorp); hlavní závěr: odhady jsou vždy zašuměné → zlomek |
| Asness, Frazzini, Pedersen 2012 | Financial Analysts J. 68(1), 10.2469/faj.v68.n1.1 | Kvůli averzi k páce mají méně rizikové aktiva vyšší výnos na jednotku rizika; risk parity (stejné riziko na třídu) toho využívá | Dlouhé vzorky (1926–2010 [Z PAMĚTI]); výsledek závisí na období klesajících sazeb dluhopisů; kritika: Anderson, Bianchi, Goldberg 2012 (FAJ 68(6), 10.2469/faj.v68.n6.7) – výkon silně závisí na volbě vzorku |
| DeMiguel, Garlappi, Uppal 2009 | Rev. Financial Studies, 10.1093/rfs/hhm075 | Z 14 modelů na 7 datasetech žádný konzistentně nepřekonává 1/N (Sharpe, užitek, obrat). Odhadové okno pro převahu nad 1/N: ~3000 měsíců (25 aktiv), ~6000 (50 aktiv) | Ano, celé je to test mimo vzorek. Platí pro odhad očekávaných výnosů; minimální variance si vede lépe |

## Co z toho plyne (shrnutí)
1. **Vol targeting je nástroj na ocas, ne zdroj výnosu** (Harvey 2018). Pro FTMO je ocas přesně to, co zabíjí účet.
2. Zisk ze škálování se v realizovatelné verzi smrskne (Cederburg). Nepočítat s +Sharpe; počítat s menšími propady.
3. Kelly: nejistota v Sharpe je hlavní problém. Standardní chyba Sharpe ≈ √((1+S²/2)/roky) → při 7 letech OOS a S=1,2 je ±~0,55 (ODHAD, Lo 2002 vzorec [Z PAMĚTI]). Proto zlomek Kelly, ne plný.
4. Optimalizace vah je křehká (DeMiguel 2009): při více instrumentech použít 1/N nebo rovné riziko, ne optimalizátor.

## Jak to použít pro FTMO (vše ODHAD, vlastní výpočet)
Předpoklady: S14 čistý Sharpe ~1,2 OOS je optimistické; počítám i s haircutem na 0,6.
Simulace: 20 000 běhů × 252 dní, denní výnosy t-rozdělení (4 st. volnosti = tlusté ocasy), konstantní vol, FTMO 100k,
pravidla: denní −3 %, statické −10 %, cíl +10 % do 252 dní. Neobsahuje shlukování volatility ani mezery cen přes noc,
takže reálné riziko je vyšší.

| Roční vol (cíl) | P(den < −3 %) na den | P(aspoň jeden den < −3 %) za rok | P(statický −10 %) S=1,2 / S=0,6 | P(projít +10 %) S=1,2 / S=0,6 |
|---|---|---|---|---|
| 5 % | 0,009 % | 2 % | 0,3 % / 1,0 % | 28 % / 12 % |
| 8 % | 0,06 % | 12 % | 2,9 % / 8,3 % | 58 % / 36 % |
| 10 % | 0,13 % | 25 % | 5,8 % / 14 % | 65 % / 46 % |
| 12 % | 0,27 % | 44 % | 9,6 % / 20 % | 64 % / 49 % |
| 15 % | 0,6 % | 72 % | 15 % / 29 % | 59 % / 46 % |

Čtení: nad ~10 % vol už nezvyšuje šanci projít (roste ztráta), ale rychle roste šance, že narazíme na denní limit.
Bez ocasů (normální rozdělení) by se denní limit nikdy nedotkl; v tlustých ocasech ano → vyberte nízkou vol **a** tvrdou pojistku.

### Konkrétní pravidla (navrhované, ke schválení Duyem)
1. **Cíl vol 6–8 % ročně** na účet (≈ 0,38–0,50 % denní směrodatná odchylka). Při S=0,6 je to ≈ ⅒–⅛ plného Kelly
   (plný Kelly = vol ≈ S = 60 % ročně; ¼ Kelly = 15 % – pro challenge příliš moc).
2. **Strop páky/expozice:** pozice tak, aby 1 směrodatná odchylka dne (podle EWMA vol, λ=0,94) ≤ 0,5 % účtu.
3. **Riziko na obchod ≤ 0,25–0,5 % účtu** (stop-loss), souběžně otevřené riziko ≤ 1,5 %.
4. **Interní denní pojistka −1,5 % (vč. otevřeného obchodu, od půlnoční bilance)** → zavřít vše a ten den nehandlovat.
   Je to polovina limitu FTMO; při 8 % vol je −1,5 % ≈ 3σ, limit −3 % ≈ 6σ. Pojistka musí být tvrdá (stop-loss na
   brokerovi), jinak ji přeskočí mezera ceny.
5. **Interní celková pojistka −5 %** od vrcholu → snížit riziko na polovinu; −7 % → stop a revize (pozor: FTMO měří statické −10 % z počátku).
6. **Škálování vol:** velikost = cílová vol / odhad vol, ale s omezením 0,25×–1,5× základní velikosti; po ztrátové sérii nezvyšovat
   (Kelly s nejistým Sharpe).
7. **U Futures (EOD trailing DD, bez přenocování):** trailing DD se zvedá s ziskem → počítat limit jako vzdálenost od aktuálního EOD maxima,
   ne od startu; riziko na den snížit, jakmile se zisk blíží zámku trailing úrovně (ODHAD – pravidla ověřit na oficiálních stránkách FTMO).
8. **Více instrumentů:** rovné riziko (1/N podle vol), žádný optimalizátor (DeMiguel 2009); korelace v krizi → 1, takže součet rizik počítat konzervativně.

### Co to NEŘEŠÍ
- Bez prokázané výhody (Sharpe > 0 po nákladech OOS) žádná velikost pozice challenge nezachrání: při S=0 projde jen 4–33 % běhů, hlavně náhodou.
- Při S=0,6 je nejlepší zachytitelná šance ~46–49 % za rok; vyšší vol tuto šanci už nezlepší.
- Simulace předpokládá konstantní vol a nezávislé dny; skutečné shluky a víkendové mezery (Swing) riziko zvyšují.

## Otevřené kroky (aby byla tabulka bez [Z PAMĚTI])
- Stáhnout abstrakty/plné texty z arXiv/NBER/AQR: Moreira–Muir (NBER w22208), Cederburg et al. (SSRN 403 – zkusit autorovu stránku), Asness–Frazzini–Pedersen (AQR).
- Přepočítat simulaci na skutečných denních výnosech S14 (bootstrap bloků) místo t-rozdělení.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Volatilita|Volatilita]]
- **Zmiňuje ji:** [[knihovna/risk-management/0-souhrn|Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)]]
<!-- /souvisi -->
