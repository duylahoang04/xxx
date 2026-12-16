# Postup: co jsme udělali a jak jsme k tomu došli

Každý výsledek: **cíl → zdroje → kroky → výsledek → co jsme zamítli a proč**.

---

## 2026-12-15/16 – Session 1

### 1. Zadání a plán
- **Cíl:** pochopit, co má projekt dokázat, a rozplánovat ho.
- **Kroky:** 2 kola otázek (cíl, publikum, AI, trh, data, spolupráce) → plán o 4 krocích → úpravy podle Duye.
- **Výsledek:** `docs/PLAN.md`. Start jen s BTC, backtest → paper trading → fundovaný účet do 6 měsíců.

### 2. Repozitář
- Starý `ai-obchodni-tym` měl pravidlo „systém nikdy neobchoduje" a swing/FTMO zaměření → nehodí se. Nic se v něm neměnilo.
- Založen nový soukromý `mf-millionaire-trading`.

### 3. Prop firmy → top 5 (`docs/prop-firmy.md`)
- **Zdroje:** 5 srovnávacích webů (CoinGecko, Kraken Learn, PropFirmMap, CryptoPropFirms, BestPropFirms) jen pro seznam kandidátů (~40 firem); pravidla **jen z oficiálních stránek** firem.
- **Kroky:** 1) seznam z 5 webů, 2) výběr 10 kandidátů (BTC, renomé, Trustpilot ≥ 4,0 bez skrytého hodnocení),
  3) 1. kolo čtení oficiálních pravidel, 4) 2. kolo doplnění mezer u nejlepších, 5) seřazení podle kritérií:
  vlastní bot povolen, účet 200k, shoda cen s burzou (order flow), přesné poplatky, Česko povoleno.
- **Zamítnuto:** FundedNext (boti zakázáni, pokuta 25k USD), The5ers (zákaz HFT/bulk trading, limit 40k),
  SizeProp (nová, chybí pravidla), Funding Pips (málo informací), firmy se skrytým Trustpilotem.
- **Zjištění:** limity na osobu → 10 × 200k u jedné firmy nejde.

### 4. Architektura a tokeny (`docs/ARCHITEKTURA.md`)
- **Úvaha:** Claude odpovídá v sekundách a stojí tokeny, order flow se mění v milisekundách → kód = motor, Claude = mozek.

### 5. Order flow a option flow (`docs/strategie-zdroje.md`)
- **Zdroje:** vyhledávání na webu → 6 studií o order flow (arXiv, J. Financial Econometrics, Digital Finance)
  a 5 zdrojů o option flow (J. Financial Economics, Glassnode, arXiv, pracovní verze).
- **Kroky:** u každé studie zjištěno: data, definice, čísla, **predikuje vs. jen vysvětluje**, **po poplatcích**.
- **Výsledek:** order flow predikuje BTC jen 0,1–3 s a po poplatcích prodělává → scalping zamítnut.
  Gamma dealerů + vnitrodenní momentum doloženo jen na S&P 500 → hlavní hypotéza k testu na BTC (H1–H4).

### 6. Získávání znalostí (`knihovna/README.md`)
- **Zamítnuto:** ruční čtení stovek SSRN studií (pomalé), placené API pro shrnutí (požadavek 0 Kč).
- **Zvoleno:** OpenAlex (zdarma, indexuje SSRN) → třídění podle citací, přednost přehledovým studiím → plné čtení top ~20 → kartičky.
- **Blokováno:** prostředí neumí na OpenAlex ani data burz → vytvořeno prostředí `mf-millionaire-trading`, čeká na výběr v Project settings.

### 7. Získávání znalostí přes web (2026-12-16)
- **Proč:** prostředí zatím blokuje OpenAlex → webové vyhledávání (zdarma).
- **Kroky:** 5 cílených dotazů (BTC vnitrodenní momentum, přehledy mikrostruktury, VPIN, opční tok, perpetuals) →
  výběr 10 zdrojů → přečtení → kartičky (`knihovna/karticky/`, celkem 19).
- **Hlavní zjištění:** Shen, Urquhart, Wang (2022) prokázali vnitrodenní momentum přímo na BTC, ale edge je jen 3–10 bps
  → nutné limitní příkazy. Order flow na BTC na minutách stále bez důkazu (Jeon 2026). Přehledy ukazují neefektivitu
  na 5–120 min, ne na 1 min.
- **Zamítnuto:** Fieberg (týdenní, ne intraday), Atanasova a Cestari (jiný předmět), day/night pravidla (Wu & Pinsky – selhala v holdoutu).

### 8. Kompletní čtení klíčových studií (2026-12-16)
- **Proč:** Duy chce čtení celých studií, ne kousků.
- **Jak:** čtecí nástroj vrací doslova jen ~40k znaků → dlouhé PDF čteno opakovaně s cílenými dotazy na každou sekci a tabulku.
- **Shen 2022:** 89 % doslova. Nové: SLH (obrácený signál) je silnější než ONFH; **edge slábne – Sharpe 2020 jen 0,21**; zisk na obchod 0,096 %.
- **Baltussen 2021:** 33 % doslova + všechny tabulky vytaženy. Potvrzeno: β 6,63 při záporné gammě vs 0,82 při kladné; bez poplatků.
- **Omezení:** 100% doslovné čtení dlouhých PDF jde až v novém prostředí (`scripts/stahni_texty.py` + pdftotext).

### 9. Dočtení zbylých 12 studií (2026-12-16)
- **Jak:** opakované čtení po sekcích až do konce každého dokumentu.
- **Výsledek:** celé přečteno 10 z 12; Silantyev 2019 (plný text na stránce není) a tabulky některých článků (jen obrázky) chybí.
- **Nová zjištění:** (1) opční imbalance na Deribitu **nepředpovídá směr BTC**, jen volatilitu (Alexander 2022) → opce = filtr režimu;
  (2) tick data opcí Deribit jsou dnes jen placeně (Tardis, CoinAPI) → konflikt s 0 Kč;
  (3) sekundový order flow na BTC statisticky nevyhrál nad buy-and-hold (Bieganowski 2026, p 0,75);
  (4) odchylka perp–spot BTC po 2022 klesla na medián 0,08 ročně (He a kol.);
  (5) přehledy: BTC neefektivní na 5–120 min, ne na 1 min → náš horizont jsou desítky minut.

### Náklady zatím: 0 Kč

## 10. Vlna 2: 100 studií a výběr strategie (2026-12-15)
**Zadání:** přečíst 100 studií o order flow / option flow, vybrat nejlepší strategie a kombinaci pro vyšší win rate.
**Postup:**
1. Seznam skupin A–N (`knihovna/SEZNAM.md`), pak dohledání dalších přes web (skupiny O–S).
2. Každá studie čtena po částech (WebFetch vrací ~40k znaků naráz, proto opakované čtení s posunem). U každé kartičky je napsáno, co bylo čteno doslova a co jen výtahem.
3. Kartičky: `knihovna/karticky/v2A…v2S`.
**Počet (přibližně):** zpracováno ~106 různých studií (20 z vlny 1 + ~86 z vlny 2). Celé doslova ~69, většinou (60–95 %) ~20, částečně (~40 %) ~17. Nedostupné (zablokované weby): 5, nepočítají se. 1 jen abstrakt (Neo 2026), nepočítá se.
**Co se zamítlo:** scalping na order flow, VPIN, opční skew jako směr, pinning, klasická TA, čtvrthodinový efekt (důvody v `docs/nejlepsi-strategie.md` sekce 4).
**Výsledek:** `docs/nejlepsi-strategie.md` – kandidát č. 1 „Večerní momentum s filtry" (Shen 2022 + F1–F11), záložní „Fade po extrémním pohybu" (De Nicola 2021). Realistický cíl win rate 60–65 % (ODHAD), nutný test na datech 2021–2026.
**Náklady:** 0 Kč.

## 11. Test strategie č. 1 na datech 2021–2026 (2026-12-16)
**Zadání:** ověřit, jestli Shenův edge přežil po roce 2020 (pre-registrovaný krok 6.3).
**Postup:** stažení Binance 1min spot i futures 2021-01–2026-11 (`scripts/stahni_binance.py`, checksumy) →
pravidla přesně podle studie → maker/taker náklady, odmocninová slippage, maker plnění jen při průchodu cenou →
IS 2021–23 / OOS 2024–26, regrese, náhodný směr, Deflated Sharpe (72 zkoušek).
**Výsledek:** edge zmizel (hrubě 0–1,3 bps vs 9,6 bps ve studii; po nákladech −7 až −8 bps, Sharpe −1,9 až −2,4). Detail `docs/test-shen-2021-2026.md`.
**Zamítnuto:** ladit časy/prahy, dokud to nevyjde (přeladění). Druhý výklad „EST" přidán, ale započten do zkoušek.

## 12. YouTube přepisy (2026-12-16)
**Zadání:** stáhnout titulky videí o order flow a GEX a naučit se z nich praxi.
**Postup:** vyhledávání na YouTube funguje (seznam 25 videí: `knihovna/prepisy/SEZNAM.md`), ale stažení titulků
YouTube z cloudu odmítá („Sign in to confirm you're not a bot"). Obcházení ochrany jsme nezkoušeli.
**Další krok:** stáhnout přepisy z počítače uživatele (`scripts/stahni_prepisy.py`) nebo je vložit ručně.
**Náklady:** 0 Kč.
