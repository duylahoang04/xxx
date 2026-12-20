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
