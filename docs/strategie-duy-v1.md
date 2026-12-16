# Strategie Duye, návrh v1 (16. 12. 2026, 13:58)

Zadání Duye (jeho slovy, zkráceně):
1. Vstup: odraz na VWAP.
2. Držení klidně hodiny. Běžný setup cíl 2:1 (2× riziko). Silný setup („potvrdí vše“) nechat běžet déle.
3. Čas: New York a Londýn.
4. Riziko 1 % na obchod; po ztrátě riziko na 0,5 % (půlit); po další ztrátě pauza do konce dne.
5. Výstup viz 2.
6. Ztráta viz 4.
7. Po–Čt, max 3 obchody denně, které splní podmínky. Silně sledovat zprávy. Bot, který bude přijímat [zprávy? – upřesnit].

## Co k tomu říkají data (test 16. 12., BTCUSDT perp 1m, Bybit poplatky)
Nejbližší testovaná varianta: odraz od VWAP ±1 SD / ±2 SD, NY nebo Londýn, cíl 1,5× riziko, bez filtru režimu
(`vysledky/kombinace_vysledky.csv` na větvi claude/project-thread-h53hpo):
- úspěšnost 37–43 %, před náklady ~0 bps, po nákladech −6 až −9 bps na obchod (2021–23 i 2024–26).
- Odraz přímo od čáry VWAP (ne od pásma) a držení hodiny **netestováno**.

## Otevřené body (doplnit s Duyem)
- Co přesně je „silný setup“ (měřitelně, aby to bot uměl)?
- Odraz jen ve směru trendu (nad VWAP jen long)?
- Druhý den riziko zpět na 1 %? Týdenní limit?
- Které zprávy a co dělat (např. nic 30 min před a po CPI/FOMC/NFP)?
- Jaký bot „přijímá“ (zprávy, signály)?
