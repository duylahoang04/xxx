# Kronos na Nasdaqu: umí předpovědět volatilitu lépe než náš HAR? (zápis před výpočtem, 23. 12. 2026)

Zadání Duye: stáhnout Kronos a připravit ho na test. Toto je test **předpovědi**, ne strategie: nepočítá zisk, Sharpe ani směr, takže do N nepřibývá nic.
Směr trhu se záměrně nevyhodnocuje. To by byl nápad na strategii a patří před soud s vlastní předregistrací.

- **Model:** Kronos-mini (4,1 mil. parametrů) hlavní, Kronos-small (24,7 mil.) kontrola, bez dolaďování. Kronos-base je na našem procesoru moc pomalý.
- **Data:** NQ 1m → 30min svíčky, 1. 7. 2024 – 30. 11. 2026. Trénovací data Kronosu končí v červnu 2024 (Shi a kol. 2025, arXiv:2508.02739, příloha),
  takže tohle období neviděl. My ho z jiných testů známe.
- **Okamžik předpovědi:** 9:30 NY. Vstup je posledních 276 svíček do 9:30 (asi 6 dní včetně noci). Předpověď je 13 svíček do 16:00.
- **Cíl:** ln RV seance z 30min výnosů zavření→zavření. Předpověď Kronosu = průměr ln RV přes nasimulované cesty (mini 16, small 6), T = 1, top_p = 0,9.
- **Soupeř:** log-HAR + rozpětí noci (včera, 5 dní, 22 dní, rozpětí 18:00–9:30), koeficienty z rostoucího okna od roku 2010. Vidí také noc.
- **Srovnání:** každá předpověď se přepočte regresí na minulých dnech testu (start 120 dní), pak QLIKE. Rozdíl s Newey-West t (21 zpoždění).
- **Laťka:** Kronos má smysl, jen když HAR + Kronos sníží QLIKE proti HAR aspoň o 5 % a t ≤ −2 (hlavní je mini). Jinak ho pro volatilitu zamítáme.
- Jedno spuštění, žádné ladění nastavení po výsledku.
