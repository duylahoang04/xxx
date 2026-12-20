# Zpravodajský bot: rešerše a návrh (16. 12. 2026)

**Shrnutí pro Duye:** Zprávy z prvního zdroje (Fed, BLS, SEC, burzy) jdou mít **zdarma** se zpožděním
sekund. Rychlejší než banky a HFT nebudeme nikdy (mají mikrosekundy a kolokaci), ale pro obchody držené
hodiny to nevadí. Hlavní zjištění: **pravidlo „30 min před a po zprávě“ v S5 v1 nezablokuje v roce 2027 ani
jeden vstup**, protože CPI (8:30 NY) i FOMC (14:00 NY) leží mimo vstupní okna. Riziko je jinde: obchod
otevřený v Londýně drží přes CPI a obchod z New Yorku drží přes FOMC. Navrhuji pravidlo v2 (níže).

## 1. Kdo dostane zprávu jako první (realita)
| Úroveň | Kdo | Jak rychle | Zdroj |
|---|---|---|---|
| Před zveřejněním | někteří obchodníci | cena se hýbe ~30 min před zprávou; tento „předběžný pohyb“ tvoří v průměru ~40 % celkové reakce | Kurov, Sancetta, Strasser, Wolfe, *JFQA* 2019, 54(1):449–479 ([PDF](https://www.skidmore.edu/economics/documents/KSSW2017-PriceDriftBeforeUSMacroeconomicNews.pdf)) |
| FOMC (Fed) | agentury v uzavřené místnosti (Reuters aj.) | titulek „během mikrosekund“ po 14:00 ET | [Reuters přes Zawya](https://www.zawya.com/en/markets/the-fate-of-trillions-of-dollars-rests-on-30-minutes-with-the-fed-ikldhtlb); incident 2013 (Chicago reagovalo o milisekundy dřív): [UPI](https://www.upi.com/Business_News/2013/09/25/Fed-looking-into-possible-media-leak-of-info-to-investors/UPI-54981380159189/) |
| FOMC trh | HFT firmy | objem HFT klesá o >60 % minutu před 14:00, prudce roste v první minutě | [Fed FEDS Notes 31. 12. 2020](https://www.federalreserve.gov/econres/notes/feds-notes/how-do-principal-trading-firms-and-dealers-trade-around-fomc-statement-releases-20201231.htm) |
| CPI, NFP (BLS) | **všichni stejně**: od 2020 bez uzavřené místnosti pro média, data jdou ve 8:30 ET na web BLS | BLS zrušil „lockup“ kvůli obavě, že média prodávala rychlé datové linky obchodníkům | [BLS 2020](https://www.bls.gov/blog/2020/ensuring-security-and-fairness-in-the-release-of-economic-statistics.htm), [ukončení lockupu](https://www.bls.gov/bls/discontinuing-department-of-labor-media-lockup-effective-june-3.pdf) |
| Chyba úřadu | kdokoli, kdo čte web | 15. 5. 2024 BLS omylem zveřejnil soubory CPI o 32 min dřív | [BLS](https://www.bls.gov/bls/early-data-release-05152024.htm) |

Poznámka: aktuální stav lockupu pro BLS po 2020 jsem nenašel potvrzený (zdroje si odporují). Platí, co je
doložené: od června 2020 BLS dává data na web v čas zveřejnění.

**Co to znamená pro nás:** U BLS jsme v principu na stejné startovní čáře jako banky (rozdíl = jejich rychlejší
linka a počítač u burzy, milisekundy). U Fedu mají agentury náskok mikrosekund. Ani jedno nevyhrajeme a
**nepotřebujeme**: S5 nevstupuje na zprávu, jen se jí má vyhnout. K tomu stačí kalendář + bezplatné RSS.

## 2. Co používají banky a algo tradeři a kolik to stojí
| Služba | Co | Cena | Zdroj ceny |
|---|---|---|---|
| Bloomberg Terminal | zprávy, data, chat | ~31 980 USD/rok za 1 terminál (od 1. 1. 2027 +155 USD/měsíc) | třetí strany, Bloomberg ceník nezveřejňuje: [Koyfin](https://www.koyfin.com/blog/bloomberg-terminal-cost/), [Eulerpool](https://eulerpool.com/blog/bloomberg-terminal-cost) |
| LSEG (Reuters) Machine Readable News, Dow Jones Newswires (strojově čitelné feedy pro algoritmy) | titulky s časem v ms, kódy témat | **jen na poptávku**, veřejná cena NENALEZENA; podnikové smlouvy | – |
| Newsquawk | lidský „squawk“ (hlas) + titulky | 199 USD/měsíc (1 kanál), Pro 399 USD/měsíc | [newsquawk.com/pricing](https://newsquawk.com/pricing) |
| Benzinga Pro | titulky + audio squawk | Essential 197 USD/měsíc (ročně 1 997 USD) | [benzinga.com/pro/pricing](https://www.benzinga.com/pro/pricing/) |
| FinancialJuice | titulky + hlas | Lite zdarma (zpoždění ≥15 s), PRO ~23 USD/měsíc, ELITE ~33 USD/měsíc | jen ze srovnání Newsquawku, NEOVĚŘENO u FinancialJuice |
| **Náš bot** | přímo Fed/BLS/BEA/SEC/burzy + kalendář | **0 Kč** (AI hodnocení volitelně ~1,4 USD/měsíc, ODHAD) | výpočet v `config/zpravodajsky_bot.yaml` |

Nic placeného bez tvého souhlasu. Doporučení: zatím nic nekupovat; pokud po měsíci deníku uvidíme, že nám
unikají důležité neplánované zprávy (geopolitika, výroky politiků), zvážit FinancialJuice (nejlevnější).

## 3. Bezplatné primární zdroje v botu (`config/zdroje_zprav.yaml`)
Fed (měnová politika + vše), BLS, BEA, SEC tiskové zprávy, Coinbase status, Bybit oznámení (oficiální API v5).
SEC povoluje max. 10 dotazů/s a chce, aby se automat představil ([SEC](https://www.sec.gov/os/accessing-edgar-data));
bot se ptá každých 20 s, kolem plánované zprávy každé 3 s.
Binance: oficiální odběr oznámení je přes WebSocket a vyžaduje API klíč ([Binance docs](https://developers.binance.com/en/docs/products/announcements/general-info)); zatím vynecháno.
**Adresy nešly z cloudu ověřit** (síť blokuje tyto weby). Ověří je příkaz `--test-zdroje` na tvém počítači.

Chybí (zdarma rozumně nejde): výroky politiků na sociálních sítích, válečné zprávy v reálném čase.

## 4. Jak bot funguje
1. **Kalendář** (`config/kalendar_udalosti.yaml`): FOMC 2027 podle Fedu (revize 12. 11. 2026), CPI a NFP z BLS.
   **BLS seznam je neúplný** (chybí CPI 6, 8, 10/2027 a většina NFP). Bot při startu vypíše chybějící měsíce.
2. **Stahování** zpráv z primárních zdrojů, u každé měří zpoždění (od zveřejnění do stažení).
3. **Hodnocení 0–10**: pravidla s klíčovými slovy (zdarma). Volitelně Claude Haiku jen u zpráv se skóre ≥ 4
   (vypnuto, dokud neschválíš cenu). Bot nikdy neříká kup/prodej, jen „riziko“.
4. **Upozornění** na Telegram: skóre ≥ 6 upozornění, ≥ 8 pauza nových obchodů na 60 min (ODHAD prahů).
5. **Stav pro strategii**: `stav/pauza.json` = smí/nesmí otevírat + důvod. Tohle čte motor strategie.
6. **Deník** `journal/zpravy.jsonl`: každá zpráva se skóre, aby šly prahy později upravit podle dat.

Spuštění: `python -m zpravy.bot --test-zdroje`, `--stav`, nebo bez parametru (běží pořád).
Kde běží: **na tvém počítači** nebo bezplatném serveru. Ne v cloudu Claude (síť) a ne v GitHub Actions
(plánování po 5+ minutách se zpožděním).

## 5. Pravidlo pauzy: zjištění a návrh v2
Ověřeno výpočtem na kalendáři 2027 (všech 21 zapsaných událostí):
- Pravidlo v1 (±30 min) **zablokovalo 0 minut vstupu**. Okna: Londýn 8:00–11:30 London = cca 3:00–6:30 NY,
  New York 9:30–12:30 NY. CPI je 8:30 NY (mezi okny), FOMC 14:00 NY (po oknech).
- **Ve všech 21 případech** by obchod otevřený v okně ještě držel v čase zprávy (výstup až 16:00 NY).
- NFP je vždy v pátek, S5 obchoduje po–čt → NFP se S5 netýká. Týká se jí CPI a FOMC.

**Návrh v2** (v botu připraveno, vypnuto: `drzeni_pres_udalost: zakazat`): v den CPI/FOMC neotevírat obchod,
který by držel přes zprávu, a otevřený zavřít 5 min před ní (5 min = ODHAD, podle FXIFY zákazu 5 min).
Protože S5 je předregistrovaná, změna = **nová verze S5 v2 s vlastním testem**. Rozhoduješ ty.

## 6. Limity (upřímně)
- HFT a banky nepředběhneme. Náš cíl je **nebýt v pozici, když zpráva přijde**, ne na ní vydělat.
- Pravidla s klíčovými slovy jsou hrubá (falešné poplachy i přehlédnutí). Deník ukáže, kde se plete.
- Prahy 6/8 a pauza 60 min jsou ODHAD, ne ze studie.
