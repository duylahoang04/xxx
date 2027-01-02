# Vlna 2 – S: Plnění limitních příkazů a adverse selection (6 studií)
Hloubka: 5 celých doslova; 2504.00846 do sekce 3.3 (chybí Monte Carlo a přílohy).

## Albers, Cucuringu, Howison, Shestopaloff (2025, arXiv 2502.18625) – The Market Maker's Dilemma
**Živý experiment na Binance BTC perp**, 233 tis. příkazů. Pravděpodobnost plnění 30 % (velká fronta na naší straně) až 90 % (malá naše, velká protější). **Po plnění cena jde proti nám**: −0,06 až −1,16 bp za 1 s, ~−0,8 bp za 5 s. Naivní market making −60 %. Imbalance taker −1,96 bp/obchod po poplatcích.
→ Plnění = mírná adverse selection (~1 bp). Na našem 30min horizontu malé vůči cíli, ale **musíme měřit výnos podmíněný plněním**.
## Lokin, Yu (2024, arXiv 2403.02572) – Fill probabilities (EUR/USD)
99,9 % limitů se zruší; plnění pravděpodobné jen při malé frontě. → ne přímo.
## Fabre, Ragel (2023, arXiv 2307.04863) – Interpretable ML for execution (Coinbase BTC)
Pravidlo: limit vyplatí, když P(plnění) × úspora > (1 − P) × očekávaný pohyb proti nám (V). **Při vysoké volatilitě V roste → přejít na taker nebo nevstupovat.**
## Arroyo, Cartea, Moreno-Pino, Zohren (2024, Quant. Finance) – Survival analysis fill probabilities
Nasdaq; plnění na nejlepší ceně 4–9 % za ~1 min; uvnitř spreadu vyšší. Nejdůležitější: microprice, volatilita, imbalance objemu.
## Ma, Saggese, Smith (2025, arXiv 2504.00846) – Latence a exekuce
Teorie: posun limitu pro stejnou šanci plnění roste s √T. Latence pro 5–120 min zanedbatelná.
## Chávez Casillas, Gan (2026, arXiv 2610.37324) – Hawkes optimal placement (MSFT)
Market making; malý přenos.

## Závěr S
Nová pravidla: (1) klást maker tam, kde je **naše fronta malá a protější velká** (vyšší plnění, menší adverse selection); (2) když se limit nevyplní do X min, **obchod vynechat** (taker by edge zabil – break-even 10 bps); (3) v backtestu modelovat neplnění a −1 bp po plnění.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Market making|Market making]] · [[Mapa/Pojmy/Bitcoin|Bitcoin]] · [[Mapa/Pojmy/Latence|Latence]]
<!-- /souvisi -->
