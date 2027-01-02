# Test: Kronos jako předpověď volatility Nasdaqu (23. 12. 2026)

**Verdikt: NEPROŠEL, pro volatilitu ho nepoužívat.** Předregistrace `docs/kronos-volatilita-prereg.md` (zapsána před výpočtem), skript
`scripts/kronos_volatilita.py`, předpovědi `vysledky/kronos_vol_*.csv`. Jedno spuštění, 591 dní 7/2024–11/2026, hodnoceno 471 (prvních 120 na přepočet).

| Model | QLIKE (méně = lépe) | R² | proti HAR | t |
|---|---|---|---|---|
| HAR + noc (náš) | 0,3316 | 0,395 | | |
| Kronos-mini | 0,3775 | 0,291 | +13,8 % (horší) | +2,56 |
| Kronos-small | 0,3617 | 0,303 | +9,1 % (horší) | +1,84 |
| HAR + Kronos-mini (hlavní) | 0,3297 | 0,401 | −0,6 % | −0,47 |
| HAR + Kronos-small | 0,3255 | 0,399 | −1,8 % | −1,48 |

Laťka byla zlepšení aspoň 5 % a t ≤ −2. Kronos o volatilitě něco ví, ale skoro nic navíc proti jednoduchému HAR.
Bez přepočtu volatilitu silně podceňuje (rozdíl ln RV −1,4 až −1,7, tedy zhruba poloviční výkyvy).

**Co test neříká:** nic o směru trhu, o zisku, o modelu base, o dolaďování na našich datech ani o jiném nastavení vzorkování. Jen NQ, jen 30min svíčky.
Do N nepřibývá nic (žádná strategie ani výnos). Test směru jen s novou předregistrací a soudem: kdo je na druhé straně a proč prodělává.

## Proč neprošel a co by se dalo změnit (23. 12. 2026, 3:30)
Dodatečná diagnostika `scripts/kronos_diagnostika.py` na 40 dnech 1–6/2024 (před testovacím obdobím, spadá do tréninku modelu; verdikt nemění).

| Rozdíl ln RV proti skutečnosti | mini | small |
|---|---|---|
| jen zakódovat a dekódovat skutečné svíčky | −0,07 | −0,08 |
| předpověď, top_p 0,9 (náš test) | −1,26 | −1,71 |
| předpověď, top_p 1,0 | −0,73 | −1,06 |

- Kódování svíček problém není. Ořez málo pravděpodobných svíček (top_p 0,9) dělá asi 40 % podcenění, zbytek je v samotném modelu.
- Samotné podcenění test nerozhodlo: vyhodnocení ho opravuje přepočtem. Chybí hlavně informace navíc proti HAR.
- Model nikdo neučil předpovídat volatilitu, učil se další svíčku. V testu viděl 276 svíček (asi 6 dní), HAR má 22 dní.
- Možná úprava: dotrénovat na NQ do 2023, cíl přímo ln RV, delší historie, top_p 1,0. Skripty na doladění autoři zveřejnili.
- Studie: modely bez doladění Log-HAR většinou neporazí, výjimka těsně TTM (Brini, arXiv 2607.05291); doladěný TimesFM tradiční modely podle autorů
  porazil (Goel a kol., arXiv 2505.11163). Obě přečteny jen z výtahu vyhledávače.
- Období 7/2024–11/2026 je už použité, další verze by potřebovala čistá data (jiný index) a novou předregistraci.

## Soud: doučit ho? (23. 12. 2026, `runs/KRONOS-soud/verdikt.md`)
**Teď ne**, jistota 85 % (týká se priority, ne toho, že by doučení nikdy nepomohlo). Ani dokonalá předpověď výkyvů nezvedla S14f průkazně Sharpe (1,21 proti 1,06),
šanci na FTMO do roka zvedla z 56,5 na 68,5 % (těsně nad šumem). Skutečný model by přidal jen zlomek. Doučení do dneška by vzalo data ke kontrole, čekání ODHAD 350 obchodních dní.
Vrátit se k tomu, až bude předem zapsané použití, kde už HAR proti σ14 zvedne šanci na FTMO aspoň o 2 body. Simulace FTMO nemá strop páky 4, je jen orientační.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/Kronos|Kronos]]
- **Témata:** [[Mapa/Pojmy/Volatilita|Volatilita]] · [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]]
- **Zmiňuje:** [[docs/kronos-volatilita-prereg|Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR?…]] · [[runs/KRONOS-soud/verdikt|KRONOS-soud: verdikt]]
- **Zmiňuje ji:** [[docs/velky-den-prereg|VD1 „Bude dnes velký den?“: předregistrace (23. 12. 2026, zapsáno…]] · [[runs/KRONOS-soud/1-obhajce|KRONOS-soud: 1-obhajce]] · [[runs/KRONOS-soud/1-zalobce|KRONOS-soud: 1-zalobce]] · [[runs/KRONOS-soud/podklady|KRONOS-soud: podklady]]
<!-- /souvisi -->
