---
tags: [nastaveni-agent]
---
# Exekuce

Kam agent 4 posílá obchody.

- `nanecisto`: jen zápis do vaultu, nic se nikam neposílá.
- `mt5_demo`: navíc posílá příkazy jedné strategie do MT5. Přepiš `ucet` na číslo svého **demo** účtu. Jiný nebo ostrý účet agent odmítne.

`vedle_robota`: `true` jen pro srovnání s robotem `S14f_robot` na stejném zkušebním účtu. Agenti pak obchodují poloviční velikostí a obchody robota nechají být. V robotovi nastav `InpVelikost` na **0.4282**, taky polovinu. Jinak by byl risk vyšší, než má být.

`max_zpozdeni_min`: starší signál už se neotevře.

```json
{
  "kam": "nanecisto",
  "ucet": 0,
  "strategie": "S14f",
  "symbol": "US100.cash",
  "max_zpozdeni_min": 5,
  "vedle_robota": false
}
```
