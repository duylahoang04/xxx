# J1 „šíře trhu“: předregistrace jednoho testu na 2019–3/2026 (23. 12. 2026)

Duy schválil otevření let 2019–2026 pro jeden test 23. 12. 2026 v 7:17. Vývoj a výběr: `docs/vyvoj-s50-plan.md` (dodatky 3 a 4, jen 2005–2018).

**Přiznání předem:** J1 na vývojových datech svou laťku nesplnila (k S14f přidala 0,04–0,07 místo 0,1). Tento test je výjimka na Duyovo rozhodnutí.
Roky 2019–2026 jsou nové pro signál z akcií, ale ne úplně pro index: S14f už ukázala, že v nich Nasdaq uvnitř dne trendoval. J1 má s S14f korelaci asi 0,4, takže část dobrého výsledku by nebyla nový důkaz.

## Zdroj peněz
Na druhé straně je ten, kdo během dne prodává do nákupů velkých fondů (a naopak). Fondy musí koupit nebo prodat celý koš akcií a příkaz rozkládají do hodin, takže směr většiny akcií napoví zbytek dne. Typ: nucený účastník. Slabina: stejný zdroj jako S14f, tedy silné dny.

## Pravidlo (beze změny proti vývoji)
Šíře B = podíl rostoucích minus klesajících mezi 500 nejlikvidnějšími akciemi proti včerejšímu zavření. Průměr tří částí na SPY a QQQ, vše se zavírá v 16:00 NY:
- **I1** v 10:00 podle B (normováno 250 dny, nejvýš ±2). **I2** totéž v 15:30.
- **I4** ve 12:00 ve směru indexu, jen když je |B| v horní třetině za 250 dní.
Velikost: každá část na 1 % denní volatility podle 60 minulých dnů.

**Provedení se zpřísňuje:** plnění o minutu později než signál; v den FOMC se neotvírá I1 ani I4; v pátek a před svátkem se neotvírá I2 (stejná pravidla FTMO jako u S14f). Náklad 0,5 bp na stranu (ODHAD z vývoje).

## Data
`/mnt/project-files/data/akcie` (všechny US akcie včetně zaniklých) a ceny SPY a QQQ minutu po signálu (`scripts/data_etf_zpozdeni.py`). Rozjezd výpočtu bere 2016–2018. Fondy se vyřazují podle dnešního seznamu, ručního seznamu zaniklých a názvu ETN; zaniklý fond, který v seznamech chybí, mezi akciemi zůstane (malý vliv).

## Kontrola na 2005–2018 před zámkem (stejný skript, volba `kontrola`)
Čistě 1,13 → **1,01** se zpožděním a pravidly FTMO (poloviny 1,48 / 0,56; 2× náklady 0,69; 3× 0,35; o 5 minut později 1,06).
**Varování:** stejné pravidlo jen z pohybu indexu, úplně bez akcií, dává na stejných letech 1,11, tedy stejně. Šíře 500 akcií nejspíš nic nepřidává a J1 je běžný trend indexu uvnitř dne. Pravidlo se kvůli tomu nemění, srovnání bez akcií je součástí testu.

## Laťka (všech šest = PROŠLO)
1. Čistý Sharpe ≥ 0,7.
2. Obě poloviny kladné (hranice 15. 8. 2022).
3. Při 2× nákladech ≥ 0,4.
4. S14f + poloviční J1 má ve stejných dnech Sharpe aspoň o 0,1 vyšší než S14f sama.
5. S14f + S43 + poloviční J1 není horší než S14f + S43.
6. Strážce dat: DSR ≥ 0,95 při N z registru. Při N kolem 360 je to velmi přísné, splnění nečekám.

**Co bude následovat:** 6/6 = prošlo. 1–5 bez 6 = kandidát, do paperu jen když přežije pokus o zabití (`zabij` ve skriptu: plnění o 5 minut později, 3× a 4× náklady, bez 10 a 20 nejlepších dnů, náhodný směr, stejné pravidlo jen z ceny indexu bez akcií) a Duy souhlasí.
Hranice přežití: 5 minut ≥ 0,5; 3× náklady > 0; bez 10 nejlepších dnů > 0; náhodný směr lepší v < 1 % případů; J1 lepší než verze bez akcií.
Cokoli jiného = konec, žádné ladění, obracení směru ani nové varianty na těchto letech.

Jeden běh, kód `scripts/test_j1.py`. Do N +1.
