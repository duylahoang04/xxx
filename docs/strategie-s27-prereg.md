# Předregistrace S27: obrat po dni s nízkou gammou dealerů (NQ), 22. 12. 2026

Duy 22. 12. 2026 00:31 vybral „Ano, soud a jeden test“. Odvození, zdroje a zamítnuté cesty: `docs/navrh-s27-tlak-zajisteni.md`.
Cíl: druhá strategie s jiným zdrojem peněz než S14f. Není to filtr S14f.

## Zdroj peněz
- **Nucený účastník:** dealeři s nízkou nebo zápornou gammou musí kupovat do růstu a prodávat do poklesu. Pohyb tím přeženou a přehnaná část
  se má vrátit (Baltussen a kol. 2021, tab. 11; Barbon a kol. 2021). Platí za okamžitou likviditu, my neseme riziko přes noc.
- Část zisku může být jen **odměna za riziko** (nákup po propadu). Proto kritérium 4.
- **Riziko:** efekt je zveřejněný od 2021 a „obrat po −2σ“ na NQ po 2020 zmizel (`docs/rychle-kontroly-nq.md`, C).

## Data
- NQ 1m, `nq_1m_2010-2026_adj.parquet`, jen do 30. 11. 2025. Holdout 12/2025–11/2026 je spotřebovaný a nečte se.
- GEX (S&P 500, SqueezeMetrics, soubor stažený 22. 12. 2026) a VIX (Cboe). Soubory nejsou v repu, do výsledků se zapíše jejich otisk SHA-256.
  Historie GEX se zpětně opravuje, OOS proto není přesný obraz tehdejších dat.
- **Povolená noc** t → t+1: obě seance plné a jdou hned po sobě v kalendáři (žádný víkend ani svátek mezi nimi), beze změny kontraktu od závěru t−1 do t+1,
  známý GEX a VIX z předchozí seance.

## Pravidla (pevná, nic se neladí; po soudu)
1. **Signál v den t:** GEX(t−1) < 0.
2. **Pohyb dne:** r = cena v 15:55 NY / závěr předchozí seance − 1.
3. **Riziko:** σ = VIX(t−1) / √252 / 100.
4. **Pozice:** w = −oříznuto(r/σ; ±2) × (0,5 % / σ), nejvýš 4× účet.
5. **Vstup** na open minuty 15:59 v den t, **výstup** na open minuty 15:59 v den t+1. Navazující pozice platí náklad jen za změnu.
6. **Náklady:** 0,975 bodu na stranu z neupravené ceny a swap za noc 2,6 bp long, 0,2 bp short (short ODHAD), ze středy na čtvrtek 3× (ODHAD dne).
   2× náklady = dvojnásobek spreadu, skluzu i swapu.

Volný parametr je jeden: ořez ±2. Jiná hodnota se nezkouší. Výnos noci se zapisuje ke dni výstupu, dny bez pozice = 0, Sharpe = denní řada × √252.

## Kritéria (všechna)
1. OOS 2019–11/2025: čistý Sharpe ≥ 0,5 a obě poloviny (do 6/2022, od 7/2022) > 0.
2. IS 2012–2018: čistý Sharpe > 0.
3. OOS při 2× nákladech ≥ 0,3.
4. **Přínos gammy:** B = stejné pravidlo ve všech povolených nocích bez podmínky GEX. Regrese čistého S27 na hrubé B a hrubý výnos NQ 15:59 → 15:59.
   Alfa 2012–11/2025 má t ≥ 1,65 (Newey-West, 5 zpoždění) a v OOS je alfa > 0.
5. **Mechanismus:** povolené noci, sklon výnosu 15:59 → 15:59 na r. Při GEX < 0 je záporný a nižší než při GEX ≥ 0, p < 0,05
   (10 000 permutací znaku GEX po blocích 20 dní, seed 1). V OOS stejná obě znaménka.
6. **Doplněk:** korelace s S14f ≤ 0,3 a prostý součet S14f + S27 (náklad 0,975 bodu, bez převážení) má OOS Sharpe vyšší než S14f.
7. **FTMO:** `mc` z `challenge_do_roka.py` na OOS, 20 000 cest, seed 1, fáze 1,25 % / 0,75 %, bez pojistek R1 a R2, obě řady dělené denní volatilitou S14f.
   Součet nesmí mít nižší šanci do roka ani víc porušení než S14f. Nejhorší průběh dne = součet nejhorších průběhů obou.
   Nejhorší noc S27 včetně průběhu > −3 % účtu.
8. **DSR ≥ 0,95** při N = 134 (strážce dat).

Méně než 100 nocí s pozicí v OOS, nebo méně než 30 v některé polovině = NEROZHODNUTO a konec. Data už jsou viděná, takže nejlepší verdikt je **KANDIDÁT**.
Bez svolení SqueezeMetrics nebo vlastního výpočtu GEX nesmí jít do paperu ani provozu. Neúspěch = konec nápadu, žádné varianty.
Informace (ne kritérium): long/short, roky, zpoždění GEX o další den, výsledek bez swapu.

## Předpověď předem (ODHAD)
OOS Sharpe −0,5 až 0,6. Šance projít všechna kritéria nejvýš 5 %.
