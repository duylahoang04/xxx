# VD1 a VD2: „Bude dnes velký den?“ a S14f s radou bota (23. 12. 2026)

**Závěr: AI neprošla, S14f zůstává beze změny.** Jednoduchý číselný model S14f na testovaných měsících zlepšil, ale laťku těsně netrefil. Report: https://claude.ai/artifact/FEX4MGVpdWXP92GNEP1Az1
Pravidla předem: `docs/velky-den-prereg.md` (d7c78be), `docs/velky-den-s14f-prereg.md` (5a5be0c). Období 6/2025–11/2026. AI = Qwen3-30B-A3B, váhy z 28. 4. 2025, takže testované dny nezná.

## VD1: pozná velký den? (357 dnů, velkých 20 %)
| | AUC | zlepšení proti soupeři | t | poloviny |
|---|---|---|---|---|
| jen VIX | 0,669 | | | |
| číselný model | 0,692 | +0,0030 | 0,41 | obě + |
| AI sama | **0,456** (90 % interval 0,40–0,51) | | | 0,35 / 0,58 |
| číselný model + AI | 0,696 | +0,0010 | 0,87 | + / − |

Laťka A i B **neprošla**. AI řadila dny jako hod mincí. Její odhad se držel údaje „velké dny za posledních 250 seancí“ ze zadání (Spearman 0,65), ne zpráv.

## VD2: S14f s poloviční velikostí v „klidných“ dnech (361 dnů, stejné kolísání, bez denního stopu)
| | Sharpe | rozdíl (90 % interval) | bootstrap > 0 | lepší než náhoda | propad |
|---|---|---|---|---|---|
| S14f | 0,35 | | | | −14,8 % |
| S14f + AI (hlavní) | 0,26 | −0,09 (−0,43 až 0,21) | 31 % | 37 % | −16,8 % |
| S14f + číselný model (srovnání) | 0,70 | +0,35 (0,04 až 0,67) | 97 % | 94,2 % (laťka 95) | −11,7 % |

**Neprošlo.** Velkých dnů bylo v „klidných“ dnech AI 17,8 %, v ostatních 21,9 %. Kdo by velké dny znal dokonale, dostal by Sharpe 1,64 (jen diagnostika).
S rizikem „Střed“ a denním stopem za 18 měsíců: S14f +10,5 %, s AI +0,3 %, s čísly +15,1 %. Účet s AI kvůli stopu přišel o velký den 5. 6. 2026, část rozdílu je tedy smůla.

## Oprava po prvním spuštění
První běh VD2 bral S14f **bez její vlastní velikosti** (sloupec `ciste` místo `ciste × lev`), tedy ne strategii z paperu, jak předpis žádal. Našla to kontrola proti reportu (korelace dnů 0,90, po opravě 1,00).
Původní čísla jsou ve `vysledky/velky_den_s14f_bez_velikosti.json`: S14f 0,59, s AI 0,55, s čísly 0,79 (náhoda 84 %). Závěr o AI je stejný. Číselný model se opravou zlepšil, proto opatrně. Do N se počítají oba běhy (+4).

## Co z toho plyne
- Neříká to nic o dnešní silnější AI. Ta se ověřuje jen dopředu (`docs/velky-den-dopredu.md`).
- Nové zadání pro AI na stejných měsících nezkoušet, bylo by to ladění na viděném.
- Stopa: S14f × číselný model na starších letech, s modelem učeným vždy jen na minulosti. Jen s novou předregistrací a souhlasem Duye.
- Kdo platí: žádný nový zdroj zisku, jen menší riziko ve dnech, kdy S14f nemá z čeho vydělat.

<!-- souvisi -->
---
## Souvisí
- **Strategie:** [[Mapa/Strategie/VD|VD]]
- **Témata:** [[Mapa/Pojmy/Stop-loss|Stop-loss]]
- **Zmiňuje:** [[docs/velky-den-prereg|VD1 „Bude dnes velký den?“: předregistrace (23. 12. 2026, zapsáno…]] · [[docs/velky-den-s14f-prereg|VD2 „S14f s odhady bota“: předregistrace (23. 12. 2026, zapsáno…]] · [[docs/velky-den-dopredu|„Bude dnes velký den?“ dopředu: pravidla předem (23. 12. 2026)]]
- **Zmiňuje ji:** [[docs/slepa-mista|Registr slepých míst]]
<!-- /souvisi -->
