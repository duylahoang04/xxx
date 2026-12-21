# Předregistrace S26: návrat do value area po neúspěšném průrazu (NQ 1m), 21. 12. 2026

Duy 21. 12. 19:48: „zkusme kandidáta a spusť další test“. Kandidát z rozboru videí (`docs/videa-6-kanalu.md`, IQ Capital
CGjT1Yi46S8 22:30–27:30, UTd7PiaOaGc 00:00:27). Cíl: **druhá strategie s jiným zdrojem peněz než S14f** (mean reversion proti momentu),
ne další filtr na S14f (`docs/sebereflexe-2026-12-21.md`).

## Zdroj peněz (kdo je na druhé straně)
- **Chycení obchodníci průrazu:** koupí nad horní hranou včerejší hodnoty (VAH), průraz selže, jejich stopky pod VAH tlačí cenu zpět
  dovnitř k těžišti objemu (POC). To tvrdí video (24:30–25:50), ne data.
- **Odpovídající obchodníci delšího horizontu:** Market Profile (Steidlmayer, CBOT 1984; Dalton, Jones & Dalton, *Mind Over Markets*, 1990)
  popisuje ceny mimo hodnotu jako „odmítnuté“. Když se trh vrátí do value area, často ji projde („pravidlo 80 %“, Dalton).
  Tohle pravidlo je jen tvrzení praktiků, recenzovanou studii nemám (ODHAD).
- Typ: **chyba lidí** (stopky a FOMO u průrazu). Metoda je veřejná od 80. let, takže počítáme se slábnutím (McLean & Pontiff 2016).
- **Riziko konfliktu:** S14f ukazuje, že na NQ intradenní pohyby ven z pásma šumu pokračují. Mean reversion po průrazu jde proti tomu.
  Proto čekáme slabý výsledek.

## Pravidla (pevná, nic se neladí)
Data `nq_1m_2010-2026_adj.parquet` a seance 9:30–16:00 ET. Dny rolování se vyřadí, stejně jako u S14f.
1. **Profil včerejška:** z 1m svíček včerejší seance 9:30–16:00 ET. Objem každé svíčky přiřadit do koše své typické ceny (h+l+c)/3.
   Šířka koše je 5 bazických bodů ceny. POC = koš s největším objemem. Value area se rozšiřuje od POC vždy o sousední koš s větším
   objemem, dokud nemá **70 % objemu** (standard Market Profile). VAH a VAL jsou horní a dolní hrana value area.
2. **Short:** dnes mezi 9:31 a 15:00 ET nějaká svíčka měla high > VAH (pokus o průraz) a pak svíčka zavřela **< VAH** (návrat).
   Vstup je na otevření další minuty. Stop je nejvyšší high dne + 1 tick. Cíl je POC, limit plněný jen když low ≤ POC − 1 tick.
   Pokud je vstup už pod POC, obchod se nedělá.
3. **Long:** zrcadlově. Low < VAL, potom close > VAL, stop nejnižší low dne − 1 tick, cíl POC.
4. Nejvýš **1 long a 1 short za den**, vždy první signál. Signál po 15:00 ET se ignoruje. Výstup nejpozději 15:55 ET na close.
5. Když v jedné minutě padne stop i cíl, počítá se **stop** (konzervativně).
6. **Náklady:** 1,5 ticku na stranu (0,375 bodu, jako u S14f) a navíc 1 tick skluzu na stopu. Zátěž: 2× náklady.
7. **Velikost:** stejné riziko na obchod (1 R = vzdálenost ke stopu). Denní výnos = součet R × 0,5 %. Pro Sharpe na měřítku nezáleží.

## Úpravy ze soudu před zamčením (obhájce, žalobce, soudce; zkrácený soud, 1 kolo)
- Když minuta (kterákoli) otevře už za stopem, plní se na **open** (ne na stopu), plus skluz.
- Profil jen z **bezprostředně předchozí plné seance** (mezi dny žádný obchodní den NYSE). Jinak se den vynechá.
  Zkrácené seance (< 380 minut) vyřazuje už načítání dat.
- Průraz a návrat ve **stejné svíčce** je povolený. Remíza při rozšiřování value area jde **nahoru**.
- Mikro-stopy: pozice nikdy nepřesáhne **4× účet** (stejný strop páky jako S14f). Výnos obchodu = R × min(0,5 %; 4 × vzdálenost stopu v %).
- Méně než 300 obchodů v OOS = verdikt „NEROZHODNUTO“.
- Neúspěch = konec nápadu. Žádné další varianty (cíl, koš, čas, filtry), N zůstává 133.
- Informace (ne kritérium): zpoždění vstupu o 1 minutu, medián vzdálenosti stopu, kolik dní mají S14f i S26 pozici současně.

Volné parametry: 70 % (standard), koš 5 bp, konec signálů 15:00, cíl POC. Všechny jsou dané předem, nic z nich se nezkouší ve víc
variantách. Varianta „cíl protilehlá hrana“ z videa se **netestuje**, aby N nerostlo.

## Data a zóny (strážce dat)
NQ IS 2010-06–2018 a OOS 2019–11/2025 jsou už viděné daty S14f. Tahle strategie se na nich ale nikdy neladila, a proto IS slouží jako
druhý nezávislý test. Holdout 12/2025–11/2026 je spotřebovaný a nečte se. Nejlepší možný verdikt: **KANDIDÁT** (potvrdit jde jen
paperem). N = 132 + 1 = **133**.

## Kritéria (všechna musí projít)
1. OOS 2019–11/2025: Sharpe denních výnosů (1× náklady) ≥ 0,5, průměr R na obchod > 0 a obě poloviny (2019–6/2022, 7/2022–11/2025) > 0.
2. IS 2010-06–2018: Sharpe > 0 (strategie se tu neladila).
3. OOS Sharpe při 2× nákladech ≥ 0,3.
4. Stacionární bootstrap OOS (bloky 20 dní) p < 0,10.
5. Nezávislost: korelace denních výnosů s S14f ≤ 0,3 a portfolio S14f + S26 (stejné riziko) má OOS Sharpe při 2× nákladech vyšší
   než samotná S14f.
Informace (ne kritérium): DSR s N 133, úspěšnost obchodů, průměrné R, long/short, výsledek po rocích, počet obchodů, šance na FTMO
do roka pro portfolio.

## Předpověď předem
OOS Sharpe −0,5 až 0,5. Šance, že projde všech 5 kritérií: ~15 % (ODHAD). Hlavní důvod skepse: S14f na stejném trhu a ve stejných
hodinách vydělává na opaku.
