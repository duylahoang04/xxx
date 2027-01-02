### I Built a Trading AI and Almost Got Sued (FZaR0RNujy8)
NIC KONKRÉTNÍHO. Video je o vývojáři, který vytvořil open-source nástroj (MCP konektor) pro propojení TradingView a AI asistenta Claude, obdržel od TradingView výzvu k zastavení činnosti (cease and desist) kvůli porušení podmínek použití a následně tool upravil tak, aby využíval oficiální rozhraní.
### I Tested 4 Million Trading Strategies. This Is the ONLY One That Worked... (ULfzDlCh8tg)
- **Trh, vstup, výstup, stop, timeframe:** 
  - (02:49) Trh: Vybraná podskupina 19 kryptoměn.
  - (02:49) Vstup: Vždy ve čtvrtek, pokud je cena aktiv nad průměrem svých posledních 20 zavíracích cen (20-day average).
  - (02:49) Výstup: Vždy v neděli.
  - (03:36) Stop loss / Timeframe: Stop-loss není zmíněn; timeframe denní graf (`daily chart`).
- **Čísla s důkazem:** 
  - (01:05) Výnos: „modest 13%“ (později upřesněno na 13,5% za 8 týdnů na reálném testovacím účtu s $500). 
  - Žádné ověřené metriky jako Sharpe ratio, max drawdown nebo celkový počet obchodů doložené nezávislým auditem nejsou ve videu uvedeny; jde o autorovo tvrzení a 8týdenní test na živém účtu s $500 ($500 $\rightarrow$ $567,64).
- **Zdroj zisku:** 
  - (01:41) Zachycení týdenní momentum anomálie na specifických kryptoměnách (nákup před víkendem).
- **Náklady, prop firmy:** 
  - Žádné informace o nákladech ani prop firmách nebyly zmíněny.
- **Co autor prodává:** 
  - (01:20) Kopírovací prompt pro AI (Claude) pro vytvoření bota a backtestovací nástroj.
### I Reverse Engineered 3 Polymarket Bots That Made $4.3M (LgarA3zdif4)
* **(1) Konkrétní obchodní pravidla:**
  * **Gabagool (03:36):** Trh Polymarket (binární 15minutové sázky na cenu BTC), vstup nákup obou směrů (ano/ne) pod hodnotou 1 dolar (v součtu < 1 $) za pomoci zpoždění cen oproti Binance, výstup/stop neuveden, timeframe 15 minut.
  * **0x (06:50):** Trh Polymarket, vstup skrze latenci (nákup 79 % v posledním směru pohybu BTC na Binance do 10 sekund), timeframe sekundový.
  * **Coinman2 (08:30):** Trh Polymarket (např. ETH nad X do konce listopadu), vstup nákup opčních kontraktů s lepšími pravděpodobnostmi, než oceňuje trh (ocenění na 50 %, pravděpodobnost výhry 63 %), timeframe týdenní až měsíční.
* **(2) Čísla s důkazem:**
  * **Tři králové (00:15):** Výnos přes 4 miliony USD dohromady (tvrzení podložené veřejnými blockchain daty).
  * **Gabagool (00:03, 03:08):** Výnos 5–12 tisíc USD denně, 113 ziskových dní v řadě (založeno na backtestu/analýze blockchainu).
  * **0x (06:45):** Výnos 2 miliony USD za zhruba 110 dní (založeno na analýze blockchainu).
  * **Coinman2 (08:45, 09:27):** 7 900 obchodů za 7 týdnů, win rate 63 %, ztráta 145 000 USD za 1 den (založeno na analýze on-chain dat).
  * **Paper trading/konvertor (11:40):** Ztráta -107 USD za den (živý test/paper trading konvertoru).
* **(3) Zdroj zisku:** Pomalé aktualizace cen na Polymarketu vůči externím burzám (Binance) a neefektivní oceňování pravděpodobností na binárních trzích (obdoba opčního nacenění).
* **(4) Náklady, prop firmy:** Poplatky s'žírají až 2/3 zisků u speed botů (13:25); žádné prop firmy zmíněny nejsou.
* **(5) Co autor prodává:** Autor neprodává přímý kurz, ale propaguje zdarma nástroj "bot x-ray", prompty, QR kódy ke stažení a měsíční obchodní soutěž na platformě "Part-Time Quant" (13:40–14:50).
### I Cloned TradingView and Made It FREE (Insanely Cool) (ifQKpTFfBdQ)
NIC KONKRÉTNÍHO. Video ukazuje proces generování vlastní lokální verze uživatelského rozhraní grafů podobného platformě TradingView pomocí AI promptu v nástroji Claude Code.
### I Gave JEV Control of a Trading Bot (8DgRqDukf-U)
- **NIC KONKRÉTNÍHO** + Video prezentuje návod jak pomocí AI modelu „Jev“ a kopírovatelného promptu v aplikaci Claude nastavit automatizovaný papírový (příp. živý) vysokofrekvenční obchodní systém pro kryptoměny napojený na burzu Alpaca.
### GPT-6 Astra Is INSANE for Trading (Full Test) (vVT6vzpRB3o)
- **Konkrétní obchodní pravidla:**
  - [05:05] Trh: Bitcoin. Vstup: když uzavřená 4hodinová svíce zavře nad nejvyšší cenou posledních 7 dnů (nákup na otevření další svíce). Výstup: když zavře pod nejnižší cenou předchozích 3 dnů (prodej na otevření další svíce). Stop: není explicitně definován, ale pravidlo pro zamítnutí strategie byl pokles účtu o více než 40 % [05:35]. Timeframe: 4hodinové svíce [05:09].
- **Čísla s důkazem:**
  - [06:21] Backtest: 61 obchodů, výnos 384 % po nákladech, ovšem max. drawdown dosáhl 45 % (což porušilo 40% limit a vedlo k zamítnutí strategie). Jde o historický backtest vygenerovaný AI podle zadaných pravidel.
- **Zdroj zisku:**
  - Video neuvádí, odkud plynou zisky (žádné vysvětlení tržní mikrostruktury typu vynucené toky, rebalancing apod.).
- **Náklady, prop firmy:**
  - [05:21] Zmíněny pouze transakční náklady a allowance pro skluz ceny (slippage) zahrnuté do backtestu. O prop firmách padne zmínka.
- **Co autor prodává:**
  - [07:33], [17:05] Autor prodává/propaguje přístup k výukovým materiálům / systému pro instalaci quant AI trading strategií a měsíční obchodní soutěže o peněžní ceny (přes odkaz v popisku videa).
### 7 Levels of AI Trading (6BDfAkHfxAo)
* NIC KONKRÉTNÍHO. Video popisuje konceptuální úrovně vývoje algoritmického obchodování pomocí AI od chatovacího okna až po multiagentní systémy, aniž by poskytlo reálnou obchodní strategii.
### The Complete AI Trading System (Full Course) (HXQV_Sorp6w)
* NIC KONKRÉTNÍHO + 1 věta o čem je. 
* 00:00 Video je o návodu, jak pomocí AI (Claude a skriptů) nastavit investiční/obchodní systém a agenty.
### I Re-Built A Quant Trading Strategy With Fable 5 (Z-hU97WO30I)
* **(1) Obchodní pravidla:** Žádná konkrétní obchodní pravidla (vstup, výstup, stop loss) video neuvádí; autor používá vágní Markovovy stavy (býčí/medvědí/stranový režim dle 20denní změny ceny, [03:10]) a tvrdí, že si uživatel může nechat vygenerovat Pine Script v Claude LLM, [15:20].
* **(2) Čísla s důkazem:** Žádná ověřená reálná čísla, výnosy, win rate, Sharpe ratio, drawdown ani živé účty. Autor zmiňuje pouze vágní AI backtesty (např. 23x až 60x růst Bitcoinu), jde však pouze o tvrzení bez ověřitelného důkazu, [13:10].
* **(3) Zdroj zisku:** Není uvedeno.
* **(4) Náklady, prop firmy:** Není uvedeno.
* **(5) Co autor prodává:** Prodává (resp. láká zdarma na) kopírovatelný AI prompt pro Claude LLM skrze placenou či freemium platformu „01 systems“ (sekce classroom/YouTube prompts), [14:40].
NIC KONKRÉTNÍHO: Video je pouze marketingovou ukázkou AI promptu pro generování indikátorů na TradingView.
### Hands-Off AI Trading Is A Myth (My Challenge So Far) (Eozt4PHbKt8)
* **Pravidla:** 
  * [01:45] **Trh:** Krypto (Bitensor subnety, Bitcoin jako indikátor pro DCA portfolio).
  * [06:36] **Vstup:** DCA strategie spouštěná při poklesu: buď 3 po sobě jdoucí červené dny (pokles > 1 %), nebo zadané cenové hladiny.
  * [07:15] **Výstup / Stop / Timeframe:** Nevypsáno (nejsou definována konkrétní výstupní pravidla, autor zmiňuje, že take-profit strategii teprve bude muset vytvořit).
* **Čísla s důkazem:**
  * [00:00] **Cíl/Období:** 10x zúročení portfolia z 50 000 £ na 500 000 £ za 365 dní (únor 2025 až červen 2026, jde o osobní výzvu/živý účet autora, nikoli ověřený audit).
  * [01:36] **Kapitál:** Investováno téměř 42 000 £ z 50 000 £ (zbývá 8 000 £ v hotovosti).
  * [03:48] **P&L dílčích subnetů:** Subnet 95 = +115 %, subnet 46 = +156 %, subnet 91 = +2,6 %.
  * [06:21] **Celkový stav:** Aktuálně cca +20 % v zisku na portfoliu, splněno 12 z 15 nákupních bodů.
* **Zdroj zisku:** 
  * [01:45] Nákup kryptoměn v propadech (DCA) a predikce cenových pohybů pomocí vlastního ML modelu (Wacko Alpha) na síti Bitensor.
* **Náklady, prop firmy:** 
  * [02:00] Vkládáno cca 105 000 $ do ekosystému Bitensor (subnety). Žádná prop firma zmíněna není.
* **Co autor prodává:** 
  * [11:30] Odkaz na dashboard v popisku videa pro sledování jeho portfolia; obecně propaguje budování vlastních AI trading systémů.
### How To Get TradingView Paid Features For FREE (Claude Code Is Insane) (PgwctmzVUCI)
NIC KONKRÉTNÍHO + 1 věta o čem je.
Video je návod, jak pomocí nástroje Claude Code a skriptovacího jazyka Pine Script replikovat prémiové funkce (více indikátorů, dashboardy, zóny, skreener, vol. profil, alerty) placeného plánu na TradingView zdarma na bezplatném účtu.
### So My AI Agent Does Insider Trading Now... (flZA58F0BOQ)
NIC KONKRÉTNÍHO. Video je návod na vytvoření sedmi AI agentů (skrze kopírování promptů) pro sledování vládních dat a insider aktivit (SEC, Fed, whales).
### How To Build A Self-Improving AI Trading Agent (Insanely Cool) (6njREUQAFdg)
- [00:00] **NIC KONKRÉTNÍHO** + Video ukazuje ukázku nastavení autonomního AI agenta (Hermes agent + Claude) pro správu obchodní strategie "Wacko Alpha" s použitím cloudu (Railway).
### How To Connect ChatGPT 5.5 To TradingView (Insanely Cool) (44ydkl1KS70)
* NIC KONKRÉTNÍHO + 1 věta o čem je.
Video ukazuje, jak pomocí terminálu (CLI) propojit model OpenAI Codex přes MCP server s platformou TradingView pro generování a správu obchodní strategie.
### I Built a 32-Agent Trading Team With Claude (Insane) (cXhEw2jF4go)
- NIC KONKRÉTNÍHO + Video ukazuje návod na instalaci open-source softwaru „Paperclip“ (pomocí kódu v Claude Code) k vytvoření 6členného týmu AI agentů simulujících autonomní obchodní firmu.
### Claude Can Now TRADE For You On TradingView (Insane) (aDWJ6lLemJU)
- NIC KONKRÉTNÍHO: Video ukazuje návod, jak pomocí nástroje Claude Code a jednoho příkazu (tzv. oneshot prompt z GitHubu) propojit grafy z TradingView s kryptoměnovou burzou (BitGet) a spustit v cloudu AI obchodního bota pro papírové nebo živé obchodování.
### How To Connect Claude to Trading View (Insanely Cool) (vIX6ztULs4U)
* NIC KONKRÉTNÍHO. Video představuje tool „Trading View MCP“ pro propojení AI (Claude) s desktopovou aplikací TradingView v terminálu.
### I Built An Automated System To Catch Bitcoin Dips (OtImPEfcpvc)
- **NIC KONKRÉTNÍHO** + Video je marketingový monolog influencera o jeho vlastní investiční strategii do kryptoměn a akcií, kde propaguje brokerské služby a placený e-mailový zpravodaj (signály).
### I Built An AI Trading Bot On 42 Rented Computers (Q_L8SXTRIH8)
* **(1) Konkrétní obchodní pravidla:** NIC KONKRÉTNÍHO (žádné přesné trhy, vstupní signály, výstupy, stop lossy ani timeframe nebyly zveřejněny).
* **(2) Čísla s důkazem:** 
  * [04:48] 9 obchodů celkem, 8 výherních (cca 89 % win rate) – jde o tvrzení autora o počátečním testu bota.
  * [06:45] Autor uvádí cíl budoucí výkonnosti: kolem 60 % win rate a vysoký Sharpe ratio (pouze plán/cíl).
  * [07:28] První nákup kryptoměn: investováno 2 666 GBP (živý účet/portfolio).
  * [08:58] Aktuální hodnota krypto portfolia: 2 425 GBP, pokles o 9,04 % (živý účet).
  * [09:59] Aktuální pokles akciového portfolia (eToro): 7 % (živý účet).
* **(3) Zdroj zisku:** 00:00 Není specifikován, autor pouze obecně mluví o predikcích cen Bitcoinu pomocí strojového učení.
* **(4) Náklady, prop firmy:** 03:40 Zmíněno pronájem výpočetního výkonu (36 až 42 počítačů globálně přes decentralizovanou službu podobnou Airbnb), konkrétní peněžní náklady neuvedeny; prop firmy zmíněny nebyly.
* **(5) Co autor prodává:** [00:20] Odkazy v popisu videa na sledování vizualizace bota, [07:18] sponzorské odkazy na kryptoměnovou platformu Caleb & Brown a [09:28] brokerskou platformu eToro.
### I Tried Crypto Trading With No Experience (DXQRBOYTlPY)
NIC KONKRÉTNÍHO. Video je o YouTubera, který s kapitálem 1 000 USD zkouší denní obchodování s kryptoměnami bez předchozích zkušeností a spoléhá čistě na náhodu, trendové čáry a štěstí.
### Everything About My Crypto Strategy In 18 Minutes (Uy3pMqxDXqM)
- **NIC KONKRÉTNÍHO**: Video je osobním vlogem o kryptoměnové strategii, diverzifikaci a osobních finančních cílech influencera.
### Crypto Exit Strategy (LiJ2NY31S50)
NIC KONKRÉTNÍHO. Video je o subjektivním názoru autora na strategii vybírání zisků, alokaci portfolia a výpočet pravděpodobnosti budoucích scénářů (spekulace vs. utilita) u kryptoměn jako XRP a XDC.
### I Don't Use Ledger Nano X Anymore... Let Me Explain (chPHuIO1PKE)
* **Obchodní pravidla:** NIC KONKRÉTNÍHO
* **Čísla s důkazem:** NIC KONKRÉTNÍHO
* **Zdroj zisku:** NIC KONKRÉTNÍHO
* **Náklady, prop firmy:** NIC KONKRÉTNÍHO
* **Co autor prodává:** Autor prodává přístup do „Beyond broke Mastermind“ (0:10:10) od Jakea Clavera, který slouží jako obchvat pro získání přístupu k institucionální úschově u PolySign/Standard Custody bez splnění kritérií akreditovaného investora (0:10:20).
Video je o důvodech, proč autor opustil peněženku Ledger a jak rozděluje svá kryptoaktiva mezi makléřskou společnost Caleb & Brown a institucionální úschovu PolySign (Standard Custody) (0:00:00, 0:03:25, 0:07:40).
### This Indicator Could Change How You Trade (rtOSezgE9dg)
Jako skeptický kvantitativní analytik hodnotím obsah videa následovně:
* **(1) Obchodní pravidla:**
  * **Trh:** Bitcoin a altcoiny [slyšeno v 00:07].
  * **Timeframe:** 5denní graf (5D) [viděno i slyšeno v 00:39–00:53].
  * **Vstup:** Nákup, když cena klesne pod 275 SMA (klouzavý průměr s periodou 275 s nejtenčí linií) [01:00–01:15, 03:36–03:42].
  * **Výstup:** Neuveden [00:00–04:58].
  * **Stop-loss:** Neuveden [00:00–04:58].
* **(2) Čísla s důkazem:**
  * Žádný backtest, žádný ověřený živý účet. Výnos, Sharpe poměr, drawdown ani celkový počet obchodů nejsou uvedeny.
  * Jde pouze o **subjektivní tvrzení** a vizuální přeoptimalizaci (curve-fitting); autor tvrdí „100% přesnost“ [01:46] na základě pouhých 4 vybraných historických situací (2015, 2018, 2020, 2022) [00:30, 02:05, 02:22, 02:45].
* **(3) Zdroj zisku:**
  * Neuveden (žádné strukturální toky, likvidita, rebalancing ani fundamentální mechanismus).
* **(4) Náklady, prop firmy:**
  * Ve videu nezaznělo nic o transakčních nákladech, skluzech, financování ani prop firmách [00:00–04:58].
* **(5) Co autor prodává:**
  * Placené členství na YouTube kanálu od 3 £ měsíčně za přednostní přístup k tipům [slyšeno i viděno na obrazovce v 04:22–04:29].

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/AI agenti|AI agenti]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]]
<!-- /souvisi -->
