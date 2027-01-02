# Plán (schváleno 2026-12-15)

## Tým
- **Duy**: strategie (pravidla), financování, důkaz že backtest funguje.
- **Parťák**: automatizace, hledání děr v systému (s Claude), pomoc s backtestem.
- **Claude**: píše a spouští kód, ověřuje zdroje, vede deník.

## 1. Základy a data (prosinec–leden)
- Prop firmy: ověřit všechny renomované firmy, kompletní pravidla od A do Z, vybrat top 5 pro náš projekt.
- Pravidla strategie order flow + option flow sestavit spolu, jen z ověřených zdrojů.
- Data: Bitcoin, zdarma z burz (order flow z burzy, option flow z opční burzy).

## 2. Backtest (únor–březen)
- Tickový backtest s přesnými poplatky, slippage a pravidly vybrané prop firmy.
- Claude přehrává historické dny, rozhoduje podle pravidel a vysvětluje každý obchod.
- Smyčka učení: každá chyba se zapíše, spočítají se alternativní scénáře, upraví se pravidla,
  nové pravidlo se ověří na datech, na kterých se neladilo.

## 3. Paper trading (duben–květen)
- Bot 24/7 na serveru přes Claude API, signály s vysvětlením do telefonu, možnost zásahu.

## 4. Fundovaný účet (červen)
- Jeden challenge. Projde → škálovat k 10 účtům. Neprojde → hypotéza neplatí.

<!-- souvisi -->
---
## Souvisí
- **Témata:** [[Mapa/Pojmy/Prop firmy|Prop firmy]] · [[Mapa/Pojmy/Náklady a skluz|Náklady a skluz]] · [[Mapa/Pojmy/Order flow|Order flow]]
- **Zmiňuje ji:** [[docs/slepa-mista|Registr slepých míst]]
<!-- /souvisi -->
