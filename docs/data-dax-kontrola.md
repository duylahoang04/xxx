# DAX (HistData GRXEUR) – kontrola kvality, 22. 12. 2026
Zdroj: `/mnt/project-files/data/s29/grxeur_1m_2010_2026_puvodni_cas.parquet` (3 823 171 minut, bid). Výstup: `dax_utc.parquet` (3 185 464 minut, UTC,
sha256 4f1f012b8f48f0dcb41d9c0f7bac6d22dcee81cb80a935d8ae0d27f9571bffab). Skripty: `prevod_dax.py` (převod), `k1`–`k6` (kontroly). Seznam seancí: `seance.csv`.

**Závěr:** data jdou použít, ale v testu musí být ošetřená díra 6/2020–12/2023, svátky a zkrácené dny (bod 7).

## 1. Kontaminace = Euro Stoxx 50
- Původní čas: první špatná minuta 2020-06-15 02:00, poslední 2023-12-01 15:59. Poslední dobrá před ní 2020-06-12 16:14 (12 001,66), první dobrá po ní 2023-12-03 18:03 (16 429,76).
- V UTC výstupu je díra 2020-06-12 20:14 → 2023-12-03 23:03. Vyřazeno 637 707 minut, 890 dní.
- Důkaz: medián odchylky od Yahoo ^STOXX50E −0,03 %, nejvíc 0,75 %; od ^GDAXI asi −73 %. Korelace denních výnosů 0,991 se SX5E, 0,962 s DAX.
- Jinde kontaminace není: mimo úsek se žádný den neliší od DAX o víc než 5 %.

## 2. Čas
- Do 31. 12. 2018 America/New_York, od 1. 1. 2019 Europe/London − 5 h. Značka = začátek minuty.
- Týdny s rozdílem USA/Evropa, skok rozpětí v původním čase: 2011–2018 vždy ve 04:00 (USA), 2019–2026 vždy ve 03:00 (Evropa).
- Přesný den přepnutí nejde určit (mezi 11/2018 a 3/2019 dávají obě pravidla totéž), na výsledek nemá vliv.
- Po převodu skok v 9:00 Berlín (rozpětí 9:00–9:02 / 8:50–8:59): 2010 2,65; 2011 2,33; 2012 2,65; 2013 3,18; 2014 2,61; 2015 2,47; 2016 3,01; 2017 3,08; 2018 2,65; 2019 3,02; 2020 2,21; 2023 3,06; 2024 2,93; 2025 3,22; 2026 3,07. Po měsících (152) nejméně 1,73.
- 15:30 (v týdnech s rozdílem 14:30): poměr 1,4–2,2 ve všech letech. V 17:30 je skok slabý (0,9–1,45), aukce je vidět v minutě 17:34.
- Oficiální close sedí nejlíp na minutu 17:34 ve všech letech. Jen v týdnech s rozdílem je tahle kontrola v letech 2011 a 2013 neprůkazná (málo dní, odchylka od indexu); tam rozhoduje skok v 9:00.

## 3. Shoda s Yahoo ^GDAXI (platné dny)
| | korelace den. výnosů | medián abs. odchylky po letech | dny > 0,5 % |
|---|---|---|---|
| zavření minuty 17:29 | 0,9917 | 0,04–0,17 % | 21 |
| zavření minuty 17:35 | 0,9979 | 0,02–0,15 % | 4 |

- 17:29, dny > 0,5 %: 2011-03-15, 03-16, 03-18, 08-01, 09-19; 2013-12-30; 2016-03-24, 06-22; 2018-02-08, 10-26; 2019-12-30; 2020-03-03, 03-09, 03-12, 03-13, 03-18, 03-20, 03-24, 03-25, 06-11; 2025-12-30.
- 17:35, dny > 0,5 %: 2013-12-30, 2019-12-30, 2025-12-30 (zkrácené dny) a 2020-03-16.
- 2010–2011 je cena proti indexu výš o 0,12–0,17 % (medián).

## 4. Seance (≥ 90 % minut 9:00–17:29, první minuta do 9:05)
| rok | platné | z toho Yahoo nemá DAX | z toho zkrácené (Xetra do 14:00) | čisté |
|---|---|---|---|---|
| 2010 | 32 | 0 | 0 | 32 |
| 2011 | 254 | 1 | 0 | 253 |
| 2012 | 252 | 1 | 0 | 251 |
| 2013 | 252 | 1 | 1 | 250 |
| 2014 | 251 | 0 | 1 | 250 |
| 2015 | 251 | 0 | 1 | 250 |
| 2016 | 254 | 0 | 1 | 253 |
| 2017 | 247 | 0 | 1 | 246 |
| 2018 | 250 | 0 | 1 | 249 |
| 2019 | 252 | 2 | 1 | 249 |
| 2020 | 115 | 3 | 0 | 112 |
| 2023 | 18 | 0 | 1 | 17 |
| 2024 | 258 | 5 | 1 | 252 |
| 2025 | 257 | 5 | 1 | 251 |
| 2026 | 225 | 2 | 0 | 223 |
| celkem | 3168 | 20 | 10 | 3138 |

- 2010 od 15. 11., 2020 do 12. 6., 2023 od 4. 12., 2026 do 13. 11. Do konce 2018 je platných 2 043, od 2019 1 125.
- Neplatných dní s daty 20: 2010-12-30, 2011-04-05, 2011-10-11, 2011-12-30, 2012-02-17, 2012-12-28, 2013-08-26, 2015-02-17, 2015-07-20, 2016-02-22, 2018-03-16, 2019-04-22, 2019-05-01, 2019-05-27, 2019-12-24, 2019-12-26, 2019-12-31, 2020-04-14, 2024-07-19, 2025-01-20.
- Data úplně chybí, i když Xetra obchodovala: 2014-06-02, 2017-02-20 až 02-24.
- Platné, ale Yahoo nemá DAX: 3. 10. 2011, 2012, 2013 (chybí i SAP, Siemens, Allianz; jestli bylo opravdu zavřeno, neověřeno); 2019-06-10, 2019-10-03, 2020-04-13, 2020-05-01, 2020-06-01, 2024-04-01, 2024-05-01, 2024-12-24, 2024-12-26, 2024-12-31, 2025-04-21, 2025-05-01, 2025-12-24, 2025-12-26, 2025-12-31, 2026-04-06, 2026-05-01.
- Zkrácené dny (poslední burzovní den roku) jsou označené podle kalendáře [Z PAMĚTI: Xetra končí ve 14:00]; Yahoo to podporuje hlavně 2017, 2019, 2024 a 2025.

## 5. Mezery, zdvojení, zamrznutí
- V platných dnech chybí v průměru 0,04–1,53 minuty denně. Mezer > 10 min je 34, nejdelší 40 min (2013-03-25 do 10:54). Minuta 9:00 nechybí v žádném platném dni.
- Zdvojené časy v zipech 176: 170 shodných řádků v noci na konci evropského letního času (2019, 2024, 2025), 6 s jinou cenou: 2026-07-13 14:10–11, 2026-07-14 9:04–05, 2026-10-09 8:59–9:00 Berlín. Vstupní parquet nechal první řádek, takže minuta 9:00 dne 2026-10-09 je neúplná (rozdíl do ~20 bodů).
- Zamrzlé ceny (≥ 5 minut beze změny) v seanci žádné. Nekonzistentní OHLC 0. Víkendové seance 0.

## 6. Výstřelky (ponechány, neopraveny)
- Zjevná chyba: 2025-03-26 19:42 Berlín, high 23 714 při ceně 22 709 (mimo seanci).
- V seanci: 2015-02-20 13:04, high 11 158 proti oficiálnímu dennímu maximu 11 081,8. Může falešně spustit stop.
- Další knoty 0,3–0,5 % v seanci: 2015-06-17 16:53, 2024-05-14 14:30, 2025-04-24 13:39, 2026-02-23 11:26, 2026-04-07 12:09, 2026-04-15 13:46. Pravost neověřena.
- 2025-04-07: oficiální minimum 18 490, CFD 18 810 (rozdíl 1,7 %).

## 7. Co může test zneplatnit
1. **Díra 12. 6. 2020 → 4. 12. 2023.** Klouzavé průměry, volatilita, „včerejší zavření“ a gap nesmí přes ni přejít (12 002 → 16 430). Po ní nový rozjezd. Totéž v malém 17. → 27. 2. 2017.
2. **Od 2019 jen 1 125 platných seancí** ve dvou blocích, chybí celé období 2020–2023 (inflace, válka, růst sazeb).
3. **Pravidlo platnosti pustí 20 dnů bez Yahoo DAX a 10 zkrácených dnů.** Rozhodnout před testem, ne po něm. V letech 2010–2012 zkrácené dny vypadnou samy, později ne.
4. **Změna zdroje cen 16. 12. 2018 23:00 UTC**, skoro přesně na hranici návrh/test: krok ceny 0,25 → 0,001, obchodní doba 8:00–22:00 → skoro celý den. Chování před 8:00 nejde na starších datech ověřit.
5. **Do roku 2018 cena nejspíš z futures** (odchylka od indexu roste s dobou do expirace, 2011 až 0,3 %). Na expirační pátky 9/2012–9/2018 bývá kolem 13:00–13:30 mezera 2–22 min a odchylka se přes ni mění až o ~0,35 %. To je umělý pohyb uvnitř seance.
6. Cena 17:29 není oficiální close (aukce kolem 17:35). Data jsou bid bez spreadu a bez objemu (v = 1,0 je výplň).

## 8. Přiznání
Při hledání výstřelků jsem u 13 jednotlivých minutových skoků (12× 2011–2012, 1× 2015) zobrazil i změnu v následující minutě. Nic jsem z toho nepočítal, sloupec je ze skriptu pryč. Žádná strategie ani zisk počítány nebyly, do N přidat 0.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/DAX|DAX]] · [[Mapa/Pojmy/Korelace|Korelace]]
- **Zmiňuje ji:** [[docs/strategie-s29-prereg|S29 předregistrace: pásmo šumu (S14f beze změny) na DAX a dalších…]] · [[knihovna/vyzkum/2026-12-22-doplnek-volatilita|Doplněk k S14f – téma VOLATILITA (krátká gamma, expirace, VRP) –…]]
<!-- /souvisi -->
