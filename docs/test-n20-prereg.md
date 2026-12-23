# N20 podrobně: předregistrace testu všech strategií „Vader“ (23. 12. 2026, před výpočtem zisku)

Zadání Duy 23. 12. 2026 11:12: „simulovat všechny jeho modelové strategie, zapsat si to, provést test, výsledky černé na bílém“.
Kód `scripts/test_n20.py`, otisky `vysledky/n20_otisk.json`. Data NQ 1 min 2010–11/2026 (Databento, viděná). Zdroj pravidel: 73 videí [@astongilltrading](https://www.tiktok.com/@astongilltrading) (přepis zvuku a obrazovky).

## Co se testuje: 15 z 22
| Strategie | Pravidlo z videí | Jeho čísla (2020–11/2026) |
|---|---|---|
| Legion | 17 průlomů naráz (New York, Tokio, začátek noci): závěr svíčky mimo úvodní rozpětí, filtr síly trendu, objemu a volatility, nikdy přes noc ([video](https://www.tiktok.com/@astongilltrading/video/7722035667529665814)) | 11 328 obchodů, 57,1 %, PF 1,54 |
| Blackout | bariéra podle včerejšího rozpětí, závěr 30min svíčky za ní na správné straně VWAP, pevný stop a cíl ([video](https://www.tiktok.com/@astongilltrading/video/7719654927492025622)) | 3 585, 67,2 %, PF 1,36 |
| Sovereign | průlom úvodního rozpětí jednou denně, známkuje svíčku (tělo, závěr, počet testů úrovně), slabý průlom otočí, konec 15:30 ([video](https://www.tiktok.com/@astongilltrading/video/7718387206322244886)) | 1 343 (od 2021), 52,1 %, PF 1,63 |
| Reaper | průlom první hodiny, slabé odmítne, konec po 180 minutách ([video](https://www.tiktok.com/@astongilltrading/video/7718835339422453014)) | 1 567 (od 7/2020), 45,6 %, PF 1,52 |
| Havoc | průlom otevření jen směrem konce noci (horní/dolní třetina), jen v trendu, jeden obchod ([video](https://www.tiktok.com/@astongilltrading/video/7719600232882883862)) | 725, PF 1,70 |
| Onslaught | první 5min závěr mimo rozpětí a 4 otázky (trend, tělo, stop, vzdálenost), stop za svíčkou, konec v poledne ([video](https://www.tiktok.com/@astongilltrading/video/7718324782684540182)) | 940, 82,9 % |
| Eclipse | jen long, průlom pásma volatility, konec podle VWAP ([video](https://www.tiktok.com/@astongilltrading/video/7720558683410795798)) | ~1 230 (dopočet), 37 %, PF 1,39 |
| Revenant | směr úvodního pohybu, držet do konce dne ([video](https://www.tiktok.com/@astongilltrading/video/7719623830620130582)) | 1 774, 51,2 %, PF 1,20 |
| Tyrant, Tyrant X | průlom otevření ve směru trendu držený do konce; X má přísnější filtry | 1 720, 54,8 %, PF 1,17; 984, 57,1 %, PF 1,30 |
| Specter, Wraith, Wraith X | rychlý skalp průlomu s malým cílem | 2 590, 82,7 %, 1,13; 2 622, 84,6 %, 0,97; 1 841, 85,2 %, 1,02 |
| Bastion | úvodní rozpětí na delším grafu | 1 411, 69,5 %, PF 1,13 |
| Vanguard | průlom, po ztrátě otočit | 2 526, 78,6 %, PF 1,03 |

Popisy Tyrantu, Spectru, Wraithů, Bastionu a Vanguardu jsou z karet v [dlouhém videu](https://www.tiktok.com/@astongilltrading/video/7718049189170515222).
**Netestuje se 7:** Dominion (potřebuje knihu příkazů, tu nemáme), Nemesis (jen „široká velikost“ Wraithu, bez čísel), Nightfall, Shadow, Phantom, Phantom X, Obsidian (žádné pravidlo neukázal).

## Jak se našla skrytá čísla
Stopy, cíle a prahy autor neříká. Z 17 240 verzí se vzala ta, která má nejpodobnější **počet obchodů, úspěšnost a podíl longů**. Zisk se při tom nepočítal ani nevypsal.
U Legionu první mřížka neseděla (46 % longů proti jeho 61 %), proto přibyl směr podle denního trendu. I to se dělo jen podle otisku.
Je to rekonstrukce, ne jeho kód (ODHAD). Jistotu měří 10 nejbližších verzí: uvádí se i jejich střed a rozsah.

## Měření
- Stejné riziko na obchod (R), vstup na otevření další minuty, v jedné minutě má přednost stop, cíl až při překročení.
- Náklady na obchod tam a zpět: jeho 1,18 bodu; FTMO 1,95 bodu (S43); roky 2010–2019 0,7 bp z ceny (dnešní poměr).
- Zdroj peněz (kdo platí): stejný jako u S14f, tedy opožděné reakce a nucené zajišťování ve dnech, kdy se Nasdaq rozjede jedním směrem. Skalpy (úspěšnost přes 78 %) žádný zdroj nemají, prodávají jen malou pravděpodobnost velké ztráty.

## Otázky a laťka (zamčeno)
**A. Sedí jeho čísla?** PF 2020–11/2026 s jeho náklady je nejvýš o 0,10 horší než jeho.
**B. Hodí se nám?** Strategie projde, jen když splní všech pět:
1. roky 2010–2019, které autor neukazuje: Sharpe ≥ 0,5;
2. roky 2020–11/2026 s náklady FTMO: Sharpe ≥ 0,5 a s dvojnásobnými náklady ≥ 0,3;
3. přidá k S14f: půl na půl (stejná volatilita) Sharpe aspoň o 0,10 vyšší v obou obdobích zvlášť a p < 0,10 za celek (bloky 20 dnů);
4. střed 10 nejbližších verzí splní body 1 a 2 také (ne jedna šťastná verze);
5. strážce dat: deflated Sharpe ≥ 0,95.

Kdo splní 1–4, je kandidát k rozhovoru a čeká ho pokus o zabití (vstup o minutu později, 3× náklady, bez 10 nejlepších dnů). Ostatní končí bez dalších variant.
Pro přehled navíc: roky po jednom, zkouška dopředu 8–11/2026 proti jeho číslům, šance na FTMO do roka stejným výpočtem jako u S42/S43, spojení „Blackout + Legion“, jeho 7 nejlepších a všech 15.

N: 15 výsledků = +15. Kdyby se s některou pokračovalo, přičte se všech 17 240 verzí. Data jsou viděná, nejvýš KANDIDÁT.
