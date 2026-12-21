# S25 předregistrace: Markovovy režimy (HMM) jako filtr S14f (21. 12. 2026)

Duy 13:12: „zkus to, použij nástroj správně … abychom měli maximální jistotu, že to (ne)funguje“.
Cíl testu: poctivě zjistit, jestli skrytý Markovův model režimů zlepší S14f. Rozhodují kritéria níže, ne pocit.

## Kdo je na druhé straně
Stejná jako u S14f (dealeři se zápornou gammou, pákové ETF). Hypotéza: v režimu vysoké volatility je tlak nucených
účastníků silnější (Baltussen a kol. 2021: β 6,63 při záporné gammě vs 0,82; vysoká vol ~ záporná gamma), takže S14f
vydělává víc. Typ: nucený účastník. HMM nic nového nepřidává, jen má poznat ten stav.

## Nástroj a správné nastavení (zdroje)
- Model: Hamilton (1989) – 2 režimy, Gaussovské výnosy s vlastním průměrem a rozptylem (`statsmodels` `MarkovRegression`,
  `k_regimes=2, switching_variance=True`), denní výnosy NQ (close→close RTH, v %).
- **Jen filtrované pravděpodobnosti, nikdy vyhlazené** (vyhlazené používají budoucnost): signál pro den t =
  P(vysoká vol v den t | výnosy do t−1) = filtrovaná pravděpodobnost z t−1 × matice přechodů (jednokroková předpověď).
  Zdroj: [arXiv 2602.03874](https://arxiv.org/pdf/2602.03874) (filtrované pro reálný provoz), [arXiv 2611.41189](https://arxiv.org/pdf/2611.41189) (rozšiřující se okno).
- **Přepočet parametrů jen na minulosti**: rozšiřující se okno od 2010-06, první odhad na datech do 2012-12-31, poté přeodhad
  každých 21 obchodních dní; mezi přeodhady parametry pevné a filtr běží dál.
- Více startů optimalizace (`search_reps=20`, pevné semínko), režimy pojmenovány podle rozptylu (vyšší σ = „vysoká vol“), ať se
  neprohodí popisky.
- **Srovnání s jednoduchou základnou** (doporučení praxe, viz zdroje): stejný filtr z obyčejné 14denní realizované volatility
  nad jejím mediánem do t−1. Když HMM nepřekoná základnu, nástroj nic nepřidává.
- Persistence/zpoždění: HMM má známé zpoždění (Nystrup a kol.; [Shu, Yu, Mulvey 2024, arXiv 2402.05272](https://arxiv.org/abs/2402.05272)
  doporučují „jump model“). Jump model netestujeme (další parametry); když HMM neprojde, zaznamenáme to jako otevřenou možnost.

## Pravidlo (0 laděných parametrů, práh 0,5 = přirozená hranice)
S25: den t obchodovat S14f beze změny, jen když P(vysoká vol) ≥ 0,5; jinak bez obchodu.

## Data a zóny (strážce dat)
NQ 1m (`nq_1m`), denní výsledky S14f z `vysledky/s14f_dny_2010_2026.csv`. Hodnocení: IS 2013–2018 (popis), OOS 2019-01..2025-11
(rozhodující, **viděná zóna → nejlépe KANDIDÁT**), HOLDOUT 12/2025–11/2026 jen informace (viděný).

## Kritéria (všechna musí platit, jinak NEFUNGUJE)
1. OOS: Sharpe S25 > Sharpe S14f při 1× i 2× nákladech (stejné dny).
2. Rozdíl průměrného denního výsledku S14f mezi režimy (vysoká − nízká) > 0 s p < 0,05 (Welch) zvlášť v IS 2013–18 i v OOS.
3. S25 má v OOS vyšší Sharpe než základna (filtr z 14denní volatility).
4. Strážce: DSR ≥ 0,95 s N z registru (na viděné zóně nejlépe KANDIDÁT).
Nic se nepřelaďuje (počet režimů, práh, okno). N = registr + 1.
