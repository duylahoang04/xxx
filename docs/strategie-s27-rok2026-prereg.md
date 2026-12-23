# Předregistrace: S27 na roce 12/2025–11/2026, jeden běh beze změny pravidel (22. 12. 2026)

Duy 22. 12. 2026 10:24 vybral „Ano, jednou a beze změny pravidel“. Původní předregistrace S27 (`docs/strategie-s27-prereg.md`) tento rok nečetla,
takže pro S27 je nový. Pro S14f, S30 a S32 už viděný je.

## Co se spustí
- Pravidla, náklady, swap a motor přesně ze `scripts/test_s27.py`. Stejné soubory GEX a VIX jako v původním testu (kontrola otisku SHA-256).
- Výstupy nocí od 1. 12. 2025 do 30. 11. 2026. Dny bez pozice = 0.
- S14f jako v testu S27: náklady 0,975 bodu na stranu, bez pravidel gap/FOMC. Součet = prostý součet obou řad, bez převážení.
- Tabulka po měsících: obě řady vynásobené stejným číslem tak, aby S14f měla v letech 2012–2018 denní volatilitu 1 %. Prostý součet dní.

## Jak se výsledek bude číst (dáno předem)
1. **Verdikt S27 se nezmění v žádném případě:** zůstává NEPROŠLA. Čekáme jen asi 10–40 nocí, a to je na důkaz málo (chyba ročního Sharpe je asi ±1).
2. Čistý výnos za rok ≤ 0 nebo součet horší než samotná S14f → S27 končí i jako kandidát a už se k ní nevracíme.
3. Čistý výnos > 0 a zároveň součet má vyšší Sharpe než S14f → S27 zůstane na seznamu jako nejlepší nápad na druhý zdroj zisku.
   Dál jen na nových dnech od 12/2026 a jen s povolením SqueezeMetrics nebo vlastním výpočtem GEX. Žádné ladění.
4. Méně než 10 nocí s pozicí → bez závěru.
Ukáže se i počet nocí a podíl tří nejlepších nocí na zisku.

## Předpověď předem (ODHAD)
Od roku 2023 byl hrubý Sharpe jen 0,29, takže čekám výnos blízko nuly. Šance na bod 3 asi 45 %.
