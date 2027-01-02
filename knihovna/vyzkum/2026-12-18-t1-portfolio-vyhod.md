# T1: Portfolio slabých, nesouvisejících výhod (2026-12-18)

## 1. Závěr pro Duye
Skládání funguje jen matematicky: čtyři strategie se Sharpe 0,4 a vzájemnou korelací 0,1 dají ~0,7, ne 1,0 (výpočet níže, ODHAD). Na Sharpe ~1,0 by bylo potřeba ~6 skutečně nesouvisejících výhod, nebo ~15 při korelaci 0,1. Navíc studie ukazují, že samotné stylové prémie (carry, momentum, value) po zveřejnění slábnou, takže vstupní Sharpe 0,4 je optimistické. Nejlepší kandidát: diverzifikovaný trend + carry + value napříč více třídami aktiv (Asness/Moskowitz/Pedersen) jako „šíře“ nad naším S6/S9. Doporučuji nejdřív spočítat korelační matici už hotových denních výnosů S6/S9/sezónnosti, než se přidá cokoli nového. Výsledek S9 (30 futures) už ukazuje, že samotná šíře trendu nestačila.

## 2. Co jsem hledal
- Dotazy (OpenAlex + arXiv): „value and momentum everywhere“, „combining style premia diversification multi-asset trend carry“, „time series momentum carry portfolio correlations crisis futures“. 3 hledání, ~45 záznamů, 0 stažených PDF.
- Hloubka čtení: **jen abstrakty** (primární zdroj z OpenAlex), žádná studie celá. Čísla níže jsou jen z abstraktů; ostatní tvrzení jsou označena.

## 3. Kandidáti
| Název | Zdroj | Kdo platí | Hrubý zisk vs. náklady | OOS | Data | FTMO | Verdikt |
|---|---|---|---|---|---|---|---|
| Value + momentum napříč 8 trhy | Asness, Moskowitz, Pedersen, J. of Finance 2013, doi 10.1111/jofi.12021 (abstrakt) | rizikové prémie, nucený obchod; value a momentum jsou záporně korelované (abstrakt) | denní/měsíční frekvence, náklady malé; Sharpe v abstraktu není | publikováno 2013, dále jen vzorek autorů | futures zdarma jen částečně | OK (swing, nízká frekvence) | Projde sítem. Hlavní kandidát na princip, ne na čísla. |
| Carry, momentum, value v měnách po zveřejnění | Int. Review of Financial Analysis 2022, „Are carry, momentum and value still there in currencies?“ (abstrakt) | rizikové prémie, ale autoři říkají „mispricing“ | průměrný OOS Sharpe klesl z +0,39 na −0,32 po zveřejnění | to je právě OOS | FX dostupné | OK | Varování, ne kandidát. Měnové styly po zveřejnění zmizely. |
| Kombinace momentum + carry v FX | J. of Derivatives & Hedge Funds 2013 (abstrakt) | rizikové prémie | zlepšení Sharpe, číslo v abstraktu není | nevím | FX | OK | Podporuje princip kombinace, čísla neověřena. |
| Factor momentum (časování faktorů vlastním výnosem) | J. of Portfolio Mgmt 2019, „Factor Momentum Everywhere“ (abstrakt) | pomalá reakce kapitálu | Sharpe 0,84 na 65 akciových faktorech | ne na CFD | akciové faktory, nemáme | těžké (akcie) | Zahodit pro FTMO (akciové long/short faktory). |
| Short-term momentum 1 měsíc napříč třídami | JIFMIM 2019 „Short-term momentum (almost) everywhere“ (abstrakt) | podreakce | v abstraktu bez bp | 2 století dat | indexy, komodity, měny | OK | Zajímavé, překrývá se s trendem. Zkontrolovat před použitím. |
| Hodnota předpovídá hodnotu napříč třídami | European Finance Review 2020 (abstrakt) | rizikové prémie, společná složka | nepřečteno | nevím | potřebuje fundamenty | těžké | Odložit (data na value nemáme zdarma). |

## 4. Nejlepší: diverzifikovaný styl-mix (hlavní nit)
Pravidla podle studie: jen přibližně z abstraktu. Přesné vstupy (okno, žebříček value) jsem nečetl, **nelze přepsat bez čtení celého článku**.
- Princip: měsíční long/short podle momentumu (12 m) a value (zde nutné fundamenty), váhy podle inverzní volatility, oba styly mají zápornou korelaci (abstrakt).
- Slabiny: (a) vstupní Sharpe po zveřejnění klesá (FX příklad výše); (b) korelace stylů se v krizích zvyšuje [Z PAMĚTI, ověřit]: momentum crash 2009, krypto s akciemi při výprodejích (MOZEK 5.3); (c) váhy z historie = přeučení.
- Matematika diverzifikace (vlastní výpočet, vzorec Sharpe_portfolia = s·√(N / (1+(N−1)·ρ)) pro stejné Sharpe s a stejnou korelaci ρ):
  - N=4, s=0,4, ρ=0,1 → ~0,70
  - cíl 1,0 při s=0,4: ρ=0 → N≈6; ρ=0,1 → N≈15; ρ=0,3 → nedosažitelné (strop 0,4/√0,3 ≈ 0,73)
  - Strop při velkém N je s/√ρ. Korelace tedy rozhoduje víc než počet strategií.
- Rychlá kontrola nákladů: swing denní/týdenní strategie CFD, náklady ~2 bp (NQ) na obchod, roční obrat jednotky–desítky obchodů na strategii. Hrubý zisk Sharpe 0,4 při vol 10 % ≈ 4 % ročně = 400 bp; 3× náklady splní snadno. Slabé místo jsou ne náklady, ale **počet pokusů a vymizení efektu**.
- Future work autorů: v abstraktech neuvedeno (nečteno).
- Návrh rozšíření: jen jako zkouška v hlavní relaci: (1) korelační matice výnosů S6, S9, sezónnost NQ (z t-swing-kalendar), krátkodobý návrat; (2) pevné váhy 1/N nebo inverzní volatilita (bez optimalizace); (3) deflated Sharpe s počtem pokusů (skill statistics-fundamentals); (4) stres: korelace jen v 5 % nejhorších dnech.

## 5. Zahozené
- Factor momentum everywhere: akciové long/short faktory, nehodí se na CFD.
- Value napříč třídami (EFR 2020): fundamenty nemáme zdarma, nepřečteno.
- FX carry/momentum/value samostatně: OOS Sharpe po zveřejnění −0,32 (IRFA 2022, abstrakt).
- Optimalizace vah (Markowitz): chyba odhadu se zesiluje (LMU disertace 2018, abstrakt: „maximalizuje chyby“), proto jen 1/N nebo inverzní volatilita.
- Investovatelné rizikové prémie (KTH 2014 diplomka) a Kroencke (Mannheim 2013): nepřečteno, jen jako možné zdroje přehledu.

## 6. Otevřené otázky
- Jaká je skutečná korelace S6, S9, sezónnosti a krátkodobého návratu na našich datech? (první spočítat)
- Kolik nezávislých výhod vůbec máme? Zatím žádná neprošla samostatně, takže „portfolio nul“ nepomůže.
- Zvětšuje korelace krypto-CFD s indexy při výprodejích limit ztráty FTMO? (potřeba tabulka krizových dnů)
- Přečíst celé: Asness-Moskowitz-Pedersen 2013 (SSRN/AQR zdarma) a Hurst-Ooi-Pedersen „century of evidence on trend following“ [Z PAMĚTI, ověřit existenci a odkaz].
- Čísla Sharpe výše jsou z abstraktů, nikoliv z tabulek; před použitím dohledat stránku.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Tým|Tým]]
- **Témata:** [[Mapa/Pojmy/Momentum|Momentum]] · [[Mapa/Pojmy/Korelace|Korelace]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
<!-- /souvisi -->
