# AI rozhoduje nanečisto: pravidla předem (21. 12. 2026)

Duy 21. 12. 2026 vybral „AI rozhoduje, zkusit nanečisto“. Zapsáno před prvním rozhodnutím, během pokusu se nemění.

**Otázka:** přidá AI něco k pevnému pravidlu S14f, když smí jen zmenšit nebo vynechat den?

- **Rozhodnutí:** každý den burzy kolem 14:43 Praha, uzávěrka 9:25 New York. Násobek velikosti 1 / 0,5 / 0 a důvod. Nejde zvětšit ani změnit směr.
- **Podklady:** jen veřejné informace známé v té chvíli (kalendář, zprávy, noční pohyb), zdarma.
- **Důkaz času:** každé rozhodnutí se hned commitne a pushne (`paper/ai_rozhodnuti.csv`). Po uzávěrce skript zápis odmítne.
- **Chybějící zápis = 1.** Dny se zpětně nedoplňují.
- **Srovnání:** účet S14f z papíru (`ucet_pct`) vs. stejný účet × násobek. Kontrola: stejné násobky náhodně přeházené mezi dny (10 000×).
- **Kdy hodnotit:** první pohled po 60 dnech burzy, závěr po 250. Mezitím se průběžná čísla neberou jako výsledek.
- **Verdikt po 250 dnech:** PŘIDÁVÁ, když je rozdíl kladný a náhoda ho dorovná nejvýš v 5 % případů. ŠKODÍ, když je rozdíl záporný a náhoda
  dopadne aspoň tak dobře v 95 % a víc. Jinak NEPROKÁZÁNO.
- **Kdo je na druhé straně:** žádný známý zdroj zisku. Očekávání předem: nejspíš NEPROKÁZÁNO. Zisk S14f nese pár velkých dnů a ty bývají dny zpráv,
  takže opatrnost AI může snadno škodit.
- **Meze:** i 250 dnů odhalí jen velký rozdíl. Zpětně to testovat nejde, model minulost zná z tréninku. Změna modelu AI se poznamená do paměti projektu.
- Neobchoduje se, papír S14f ani jeho velikosti se nemění. Do počtu pokusů N přibude jeden pokus při vyhodnocení.
