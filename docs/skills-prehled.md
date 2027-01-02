# Skills v repozitáři (18. 12. 2026)

Duy poslal 7 repozitářů se skills. Všechny jsou pod svobodnou licencí (MIT, Anthropic Apache 2.0),
kopírovat je smíme, licence je u každého skillu (`LICENSE`).

**Proč nejsou nainstalované všechny (~240 skills):** popis každého aktivního skillu se načítá do každé session,
takže stovky nepotřebných skills (fúze firem, Excel modely, poradenství klientům, compliance USA) by stály tokeny
a mátly výběr. Aktivní je 15 skills, které se hodí k cíli (backtesty, riziko, prop firma). Ostatní jsou níže v
katalogu s odkazem, přidat jdou kdykoli.

Aktivní skills jsou v `.claude/skills/`, Claude Code je v tomto repu najde sám.

## Kontrola bezpečnosti
- Přečteny všechny přidané `SKILL.md` a prohledány skripty (síťová volání, `os.system`, skryté instrukce).
  Nic podezřelého. Skripty z cizích repozitářů jsem nespouštěl.
- `quantdesk` (knihovna vzorců) je čistý numpy/scipy bez sítě; zkopírován do `vendor/quant-formulas-trading/`.
  Jeho testy jsem zatím nespustil (cizí kód, čeká na první použití).
- `watch` posílá video Googlu jen pokud se zvolí engine Gemini s vlastním klíčem. Bez klíče běží lokálně.
- `yfinance-data` při načtení spouští krátký příkaz, který jen zjistí, zda je nainstalovaný yfinance.
- V cloudovém prostředí projektu nejsou povolené Yahoo Finance ani Hyperliquid, takže skills na yfinance
  fungují jen na Duyově počítači nebo po povolení hostu.

## Aktivní skills a přínos pro cíl

| Skill | Odkud | Co dělá | Přínos |
|---|---|---|---|
| quant-formulas-trading | DipperPol | 49 otestovaných vzorců: Sharpe, deflated Sharpe, VaR, Kelly, GARCH, opce, pair trading | **Vysoký** |
| historical-risk | JoelLewis | drawdown, délka propadu, historické VaR, volatilita | **Vysoký** |
| performance-metrics | JoelLewis | Sharpe, Sortino, Calmar, Omega správně a s výkladem | **Vysoký** |
| bet-sizing | JoelLewis | velikost pozice, Kelly, frakční Kelly, risk budget | **Vysoký** |
| forward-risk | JoelLewis | VaR/ES, Monte Carlo, zátěžové scénáře | **Vysoký** |
| statistics-fundamentals | JoelLewis | testy hypotéz, bootstrap, regrese (je výsledek náhoda?) | Střední až vysoký |
| volatility-modeling | JoelLewis | EWMA, GARCH, implikovaná volatilita, VIX | Střední |
| watch | bradautomates | „sleduje“ video: přepis + snímky (YouTube o order flow/GEX) | Střední |
| digital-assets | JoelLewis | základy kryptoměn, DeFi, on-chain metriky | Střední (BTC) |
| finance-psychology | JoelLewis | kognitivní zkreslení, panika, FOMO | Střední (deník chyb) |
| stock-correlation | himself65 | korelace a beta mezi trhy (yfinance) | Střední (S9 mnoho trhů) |
| options-payoff | himself65 | graf výplaty opční pozice | Malý |
| yfinance-data | himself65 | data z Yahoo Finance | Malý (máme Databento/Binance) |
| reverse-api-engineer | kalil0321 | z webu bez API udělá klienta (potřebuje prohlížeč a CLI) | Malý |
| find-skills | vercel-labs | hledá a instaluje další skills (`npx skills`) | Malý |

## Katalog (nenainstalováno, přidat na požádání)
- **anthropics/financial-services** (112 skills, Apache 2.0): investiční bankovnictví, private equity, DCF/LBO
  modely v Excelu, pitch decky, účetní uzávěrky, KYC. Partnerské skills LSEG (opční volatilita, FX carry)
  vyžadují placená data LSEG. Pro náš cíl **malý přínos**.
- **JoelLewis/finance_skills**, zbytek (~83): správa majetku, daně, důchody, compliance USA, provoz brokera
  (FIX, margin, vypořádání), `trade-execution` (best execution, VWAP/TWAP algoritmy), `commodities`,
  `currencies-and-fx`, `market-data`, `data-quality`. Kandidáti na později: commodities a currencies-and-fx
  (až S9 přidá ropu, zlato a forex), data-quality.
- **himself65/finance-skills**, zbytek: hyperliquid-reader (funding, order book; vyžaduje opencli),
  telegram-reader (zprávy z Telegramu; instalace přes `sudo`), twitter-reader, tradingview-reader/mcp,
  finance-sentiment (Adanos API), stock-liquidity, earnings a valuace akcií.
- **vercel-labs/skills**: kromě find-skills jen interní automatizace jejich repa.

Zdroje: https://github.com/kalil0321/reverse-api-engineer, https://github.com/anthropics/financial-services,
https://github.com/himself65/finance-skills, https://github.com/JoelLewis/finance_skills,
https://github.com/DipperPol/quant-formulas-trading, https://github.com/bradautomates/claude-video,
https://github.com/vercel-labs/skills (staženo 18. 12. 2026).

Verze (commit při stažení):
- DipperPol/quant-formulas-trading: 1c143fb
- JoelLewis/finance_skills: 90a62e2
- anthropics/financial-services: 18162e3
- bradautomates/claude-video: 03ceb42
- himself65/finance-skills: a085078
- kalil0321/reverse-api-engineer: 3e14ceb
- vercel-labs/skills: 97dc068

# Druhá várka: 7 repozitářů (23. 12. 2026)
Hlavní otázka Duye: co ušetří tokeny a limit, zrychlí práci a pomůže projektu. Rozsah čtení: u všech README a seznam skills, celé texty jen
u kandidátů. Hledání nebezpečných příkazů ve složkách se skills nenašlo nic podezřelého. Licence MIT nebo Apache 2.0.

| Repozitář | Verdikt | Proč |
|---|---|---|
| DietrichGebert/ponytail (`c018488`) | **Přidáno** (hlavní skill) | Nejmenší změna kódu, která úkol vyřeší. Autorův benchmark (39 úloh, stejný typ modelu): −45 % výstupních tokenů, −26 % ceny, −41 % času. U nás neměřeno. Ostatních 6 skills a lišta vynechány. |
| tradermonty/claude-trading-skills (`5517195`) | **Přidán 1 z 87** (`residual-edge-analyzer`) | Měří, zda strategie vydělává víc než držení trhu. Většina ostatních hledá americké akcie, část chce placené API (FMP). `backtest-expert`, `trading-strategy-auditor` a `strategy-research-journal` kryje náš soud, nezávislý audit a strážce dat. |
| iamneilroberts/claude-skills (`f8896df`) | **Převzata pravidla**, skills ne | `llm-tools`: velké čtení dát levnému modelu → pravidlo v CLAUDE.md (u nás Haiku, bez cizí služby). Předávání mezi sessions už řeší MOZEK.md. |
| headroomlabs-ai/headroom (`28b0393`) | **Nepřidáno** | Změřeno na našich souborech (viz níže). V cloudu navíc nejde vložit mezi Claude a server. |
| NVIDIA/SkillEvaluator (`54511aa`) | **Jednorázově použito** | Bodová kontrola skills bez klíče: ponytail 88,5, residual-edge-analyzer 84,5, soud 82,2, quant 78,2 (hranice 70). Hodnotí formu, ne užitek. Spouštět jen při psaní nového skillu. |
| shiyu-coder/Kronos (`67b630e`) | **Odloženo jako nápad** | Model předpovídající svíčky, není to skill. Váhy jdou z cloudu stáhnout. Test jen s předregistrací a na datech po natrénování modelu. Smysl by měl hlavně pro předpověď volatility. |
| ChrisCompton/omniroute (`515674b`) | **Zamítnuto** | Přesměruje Claude na jiné modely přes cizí účty, maskuje klienta kvůli „account flagging“. Riziko zablokování účtu a úniku dat, slabší modely. |

**Headroom 0.46.0, tokeny před → po** (`compress()`, tokenizér gpt-4o): MOZEK.md 12 243 → 12 243, skript 3 358 → 3 358, výpis hledání
9 386 → 8 270, registr pokusů jako JSON pole 9 320 → 5 822, CSV kalendář 5 431 → 61 (to už jsou zahozené řádky, pro čísla nebezpečné).
S názvem modelu Claude nezkrátil z našich souborů nic.

**Úspora hned v tomto repu:** čtyři málo používané skills (`options-payoff`, `yfinance-data`, `reverse-api-engineer`, `find-skills`) mají
`disable-model-invocation: true`, takže se jejich popis nenačítá. Popisy dvou nových skills jsou zkrácené a česky.

**Největší úspora (udělá jen Duy v nastavení projektu):** odpojit `ai-obchodni-tym` a `ecc`. Jejich pravidla a popisy agentů (~14 tisíc znaků,
ODHAD 4 tisíce tokenů) se načítají do každého vlákna, i když je nepoužíváme.

**První použití `residual-edge-analyzer` na S14f** (2019–11/2026, 1 907 dní, čisté výnosy `vysledky/s14f_dny_2010_2026.csv` s nízkým modelem
nákladů, už viděná data, žádná nová varianta, N se nemění): beta −0,01, alfa 11,4 % ročně, HAC t 4,5, R² 0,002. Stejný závěr jako nezávislý
audit (beta −0,04, t 3,1): zisk není jen růst Nasdaqu. Není to důkaz do budoucna.

## Doplnění 23. 12. 2026: Duy chce uložit i zbytek
Verdikty výše zůstávají jako doporučení, ale Duy rozhodl stáhnout vše. Skills jsou ve `sklad/` (rejstřík `sklad/INDEX.md`, nenačítají se do vláken),
úplné kopie všech 7 repozitářů a modely Kronos v souborech projektu `/mnt/project-files/sklad/`. Omniroute je jen uložený, nespouští se a žádné účty
se k němu nepřipojují. Kronos: běží v cloudu na procesoru, první test předpovědi volatility viz `docs/kronos-volatilita-prereg.md`.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/Velikost pozice|Velikost pozice]] · [[Mapa/Pojmy/AI agenti|AI agenti]]
- **Zmiňuje:** [[MOZEK|MOZEK]] · [[docs/kronos-volatilita-prereg|Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR?…]]
<!-- /souvisi -->
