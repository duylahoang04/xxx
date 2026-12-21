# S14f – jednorázový test na zamčeném roce 12/2025–11/2026 (předregistrace, 21. 12. 2026)

Duy 21. 12. 2026 10:39 zvolil „Ano, jen pevná S14f“: otevřít holdout jednou a jen pro pevnou S14f (`scripts/test_s14f.py`, beze změny,
σ 14 dní, šířka 1,0, náklady 1,5 ticku/stranu, velikost min(4, 2 %/σ_d), vyřazení rolů). Žádná jiná varianta (ani 28/1,25 z S14g) se
na tomto roce testovat nebude. Po testu se pravidla neupravují. Data už máme (NQ 1m do 30. 11. 2026), 0 Kč.

Soud se nekoná: nejde o nový návrh ani parametr, jen o laťku pro hotovou strategii (S14f prošla soudem i testem 6/8).
Zdroj peněz: jako S14f/S14g (chyba lidí, ODHAD → počítat se slábnutím po zveřejnění, McLean & Pontiff 2016 −58 %).

## Kritéria (období 1. 12. 2025 – 30. 11. 2026, ~245 obchodních dní)
1. **Hlavní:** čistý Sharpe > 0.
2. Čistý Sharpe ≥ 0,5 → „potvrzeno“; 0 až 0,5 → „slabé“; ≤ 0 → „nepotvrzeno“ (S14f se nekupuje, jen paper).
3. 2× náklady: Sharpe > 0.
4. Informace: výnos, max. propad a nejhorší den při FTMO velikosti 0,5 % a 0,75 % denní vol s R1+R2; počet dní se zásahem R1;
   jestli by challenge 2-Step (cíl +10 %, pak +5 %, denní limit 3 %, max. ztráta 10 %) začatá 1. 12. 2025 do 30. 11. 2026 prošla
   (jedna cesta = anekdota, ne důkaz); NQ koupit a držet ve stejném roce; 90% bootstrap interval Sharpe.
Pozor: 1 rok = chyba Sharpe ~±1 (ODHAD). Výsledek nerozhodne sám, je to kontrola, že se nic nerozbilo.

## Předpověď předem
Sharpe 0,3–1,0 (po zveřejnění 0,99 na 358 dnech; slábnutí). Pravděpodobnost Sharpe > 0 ~ 75 % (ODHAD z OOS 1,33 a ±1).
