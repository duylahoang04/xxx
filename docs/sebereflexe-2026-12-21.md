# Sebereflexe 21. 12. 2026: co děláme špatně a co musíme udělat (Duy 13:24 „hluboko přemýšlej, kde je chyba“)

## Fakta
- S14f od 2019: ztrátových **35 z 95 měsíců (37 %)**, nejhorší −9,6 %; ztrátových 55 % obchodních dní (`vysledky/s14f_dny_2010_2026.csv`).
- Teorie: podíl ztrátových měsíců ≈ Φ(−SR/√12): Sharpe 1,3 → 35 %, 2 → 28 %, 3 → 19 %, 4 → 12 %, 6 → 4 %.
  Každý měsíc v zisku = Sharpe 4–6 = jen šířka (tisíce nezávislých sázek), ne jedna směrová strategie.
- Tvůrci trhu (Virtu: 1 ztrátový den z 1 238 podle prospektu IPO 2014 [Z PAMĚTI]) vydělávají spread, rychlost a tok objednávek, ne předpověď.

## Chyby, které jsme přehlíželi
1. **Ladíme pořád jednu strategii** (S14c, S14d, S21, S23, S25 – filtry na viděných datech, nic výrazně nepomohlo). Každý pokus zvedá laťku.
2. **Šířku jsme hledali přes trhy, ale výhoda S14f je jen na Nasdaqu** (ES, zlato, Nikkei, Dow, Russell neprošly). Šířka = **jiné typy
   strategií s jiným zdrojem peněz**: 2 nezávislé se Sharpe ~1,1 → ~1,6; 3 → ~1,9 (√N při korelaci ~0, ODHAD).
3. **Největší riziko je provedení**: plnění za nejhorší cenu minuty → Sharpe −1,40 (`docs/zabij-s14f.md`); spread FTMO US100 ~2× náš model.
4. **Optimalizujeme Sharpe, ale challenge je jiná hra** (+10 % dřív než −10 % / −3 % za den).
5. **Moje zaujatost**: příliš opatrný, čtu hlavně akademické studie (po zveřejnění slábnou −58 %). Hledat výhody moc malé pro velké fondy
   a z nucených toků, ne z chyb lidí.

## Co musíme udělat (pořadí)
1. **FTMO Free Trial hned (zdarma)**: 1–2 týdny S14f v 10:00–15:30 New York, změřit skutečný spread a skluz. Rozhodne víc než filtr.
2. **Hloubková rešerše na 2. strategii**: jiný zdroj peněz, korelace s S14f ~0, nástroje FTMO, nízké náklady, „kdo je na druhé straně“.
   Kandidáti k prověření: drift před Fedem (Lucca & Moench 2015), noc vs. den (Lou, Polk, Skouras 2019), návrat po extrémních dnech.
3. **Žádné další filtry na S14f** na viděných datech NQ.
4. **Challenge jako test** (≈540 EUR, ODHAD 55–60 % do roka) až po potvrzení nákladů ve Free Trial; rozhoduje Duy.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/FTMO a challenge|FTMO a challenge]] · [[Mapa/Pojmy/Nasdaq|Nasdaq]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]]
- **Zmiňuje:** [[docs/zabij-s14f|Pokus zabít S14f na NQ (21. 12. 2026) – diagnostika, žádný výběr…]]
- **Zmiňuje ji:** [[docs/strategie-s26-prereg|Předregistrace S26: návrat do value area po neúspěšném průrazu (NQ…]] · [[runs/S27-soud/podklady|S27-soud: podklady]]
<!-- /souvisi -->
