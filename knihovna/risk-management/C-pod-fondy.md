---
titul: Risk management multi-manager "pod" fondů a přenos do FTMO
datum: 2026-12-21
stav: rešerše z volných webových zdrojů (max ~7 načtení); žádný primární dokument fondu s čísly nenalezen
overenost_legenda: "A = oficiální/primární dokument; B = tisk (WSJ/Bloomberg) přebíraný volně; C = blog/Substack/LinkedIn/fórum (neověřeno)"
---

# Pod fondy: pravidla pro tradery a použití ve FTMO

**Hlavní zjištění:** přesná čísla (5 % / 7,5 %) pocházejí z druhé ruky (údajně WSJ), ne z dokumentu fondu.
Fondy je veřejně nepotvrzují. Berme je jako ODHAD „typického“ nastavení, ne jako fakt.

## Fondy

### Millennium (Izzy Englander)
- **Pravidla (ověřenost B/C):** ztráta ~5 % přiděleného kapitálu → kapitál PM se typicky půlí; ~7,5 % (někdy až 10 %)
  → pod se zavírá a PM končí; výjimky existují. Zdroje: [Hedgeweek](https://hedgeweek.com), [eFinancialCareers](https://www.efinancialcareers.com),
  [Substack](https://youngandcalculated.substack.com/p/risk-management-inside-a-pod-how) – všechny odkazují na WSJ; primární potvrzení **nenalezeno**.
- **Reálně přísněji (C):** citovaný senior PM v eFinancialCareers/AlphaMaven: kapitál se často stahuje už při −2,5 až −3 %,
  formální limit je ~5 %. Fórum WSO: měří se od počátečního kapitálu vs. od vrcholu (high-water mark) – zdroje se rozcházejí.
- **Proč:** firma nechce, aby jediný PM ohrozil celek; ztráty se omezí mechanicky dřív, než zasáhne emoce; kapitál je levný
  na přesun a PM je snadno nahraditelný.

### Citadel (Ken Griffin)
- **Pravidla (C, částečně B):** limity jsou prý volnější a závisí na podu/strategii; nenalezeno žádné potvrzené číslo.
  eFinancialCareers (2025): Citadel „nemá striktní limity“ a při březnovém výprodeji nikoho nepropustil kvůli výkonnosti.
- **Centrální limity (B – profil Risk.net):** koncentrace, zátěžové testy financování, citlivosti napříč třídami aktiv, likvidita.
  Citadel-hostovaný dokument ([PDF](https://www.citadel.com/wp-content/uploads/2025/06/131411.pdf)) popisuje model: každý tým je samostatný,
  ale v rámci limitů nastavených centrálně (ověřenost A pro princip, ne pro čísla).
- **Proč:** centrální riziko hlídá firemní koncentraci a páku; kapitál se přidává vítězům (Griffin „play offense“, C/B).

### Point72 (Steve Cohen)
- **Pravidla (A pro princip):** MiFIDPRU zveřejnění ([PDF](https://point72.com/wp-content/uploads/2023/09/MIFIDPRU-Public-Disclosure.pdf)):
  automatické sledování rizika, **tvrdé limity** – při překročení se pozice musí okamžitě snížit pod limit. Čísla drawdownu neuvádí.
- **Proč:** limit není doporučení, ale automatický zásah systému.

### Balyasny a ExodusPoint
- **Pravidla:** **nenalezena žádná ověřená čísla.** Blog uvádí „podobné prahy“ (C). ExodusPoint tam vůbec není.
  Jediný tvrdý údaj: březen 2026 drawdown fondů ~4,3 % (Balyasny) a ~4,5 % (ExodusPoint) – HedgeCo (C/B), tedy fondové, ne podové.
- **Proč:** stejná logika jako u ostatních (omezit škodu, přesunout kapitál).

## Společné prvky (typické, ověřenost C – Substack bez zdrojů, ber jako ODHAD)
- Faktorová neutralita: zajistit beta, sektor, momentum, velikost, kvalitu; ponechat jen specifický zisk.
- Koncentrace: 1–3 % hrubé expozice na titul; 5–15 % na odvětví; 5–10 % denního objemu; čistá expozice ±10 %.
- Centrální alokátor přesouvá kapitál k podům s vysokým Sharpe a nízkou korelací (C, bez čísel).
- Výzkum: Cassar & Gerakos ([PDF](https://www.ou.edu/content/dam/price/Finance/Oklahoma_conference/2011/CassarGerakos_PortfolioRisk.pdf)) –
  hedge fondy s risk officery/limity pozic omezují ztráty (A, akademické, ne specifické pro pody). Schachter (Yale slajdy, B/C):
  těsné mezilimity vytvářejí efekt „přitahování k limitu“ a pody mají korelované riziko. Canoe (C): multi-manažeři měli nejmenší propady.
  **Recenzovaná studie přímo o pod fondech nenalezena.**
- Zásadní rozdíl: FTMO je jen *jeden* pod, bez diverzifikace přes 100 podů. Fondy to řeší počtem podů; ty to musíš řešit menším rizikem.

## Taktika → jak použít v FTMO (100k; limity z `config/ftmo.yaml` – ověř, zda denní limit je 3 % nebo 5 %)
| Taktika fondů | Použití v FTMO (návrh, ODHAD hodnot – nutno ověřit simulací) |
|---|---|
| Interní stop PŘED vnějším limitem (reálně −2,5 až −3 % místo formálních 5 %) | Interní denní stop **1,5 %** (polovina denního limitu FTMO 3 %); po jeho dosažení žádné nové obchody do dalšího dne |
| Půlení kapitálu při −5 % | Při kumulativním drawdownu **−3 %** od vrcholu equity: riziko na obchod ×0,5 |
| Zavření podu při −7,5 % | Interní celkový stop **5 %** (polovina max. ztráty 10 %): konec challenge pokusu, rozbor, nový pokus jen s opravou |
| Tvrdý, automatický limit (Point72) | Limity nastav v kódu/platformě (max. ztráta, max. lot), ne „v hlavě“; porušení = zákaz obchodování |
| Měřit od vrcholu vs. od počátku (nejednotné) | Použít přísnější: drawdown od vrcholu equity i od počátečních 100k |
| Koncentrace 1–3 % na titul | Riziko na obchod 0,25–0,5 % účtu; souběžně otevřené riziko max. ~1,5 % |
| Faktorová neutralita / limit korelace | Nepouštět dva korelované signály (např. NQ + ES long) jako dva plné obchody; počítat jako jedno riziko |
| Alokace kapitálu vítězům | Zvyšovat riziko až po dosažení +x % zisku a jen na polovinu zisku (nárůst z „peněz trhu“); po ztrátě zpět |
| Likvidita 5–10 % objemu | Pro FTMO nepodstatné (malé pozice); důležitější je spread/slippage v době zpráv |
| Efekt „přitahování k limitu“ (Schachter) | Neměnit chování těsně u stopu (žádné „odvetné“ obchody); pevná pauza po stopu |
| Hodnocení pod PM po období | Kontrola po 20 obchodech: pokud výsledky pod očekáváním backtestu (OOS), riziko ×0,5 |

## Doporučení pro Stratéga
1. Interní stopy (1,5 % den / 3 % půlení / 5 % konec) otestovat v Simulátoru prop firmy: změří se, jak sníží pravděpodobnost projití.
   Přísné stopy snižují riziko krachu, ale prodlužují dobu – kompromis nezbytně spočítat, nepředpokládat.
2. Čísla fondů necitovat jako fakt; vždy „údajně, WSJ přes sekundární zdroje, neověřeno“.
3. Dále ověřit: primární WSJ/Bloomberg články (paywall – neobcházeno), přednášky/rozhovory PM, SSRN „multi-strategy hedge fund“.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Stop-loss|Stop-loss]] · [[Mapa/Pojmy/Propad účtu|Propad účtu]]
- **Zmiňuje ji:** [[knihovna/risk-management/0-souhrn|Risk management: souhrn a návrh pravidel pro FTMO (21. 12. 2026)]]
<!-- /souvisi -->
