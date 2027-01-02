---
tags: [navod]
---
# Sdílení vaultu přes Obsidian Sync

Zpět na [[Návody/Návody|Návody]]. Vzdálený trezor `MFMP` už existuje (od 24. 12. 2026) a má standardní šifrování, takže žádné heslo k trezoru není potřeba.

## Pozvat dalšího člověka
1. V Obsidianu otevři **Nastavení → Synchronizace**.
2. U vzdáleného trezoru klikni na **Spravovat → Spravovat sdílení**.
3. Do pole **Pozvat uživatele** napiš e-mail, který má ten člověk u účtu Obsidian, a klikni na **Přidat**.

## Co udělá pozvaný
1. Pořídí si vlastní předplatné Sync a přihlásí se v Obsidianu.
2. V **Nastavení → Synchronizace** vybere trezor `MFMP` a připojí se.
3. Zapne **Synchronizovat všechny ostatní typy souborů** a restartuje Obsidian. Bez toho se nepřenesou data a skripty. Nastavuje se na každém počítači zvlášť.

> [!warning] Pozor
> - Pozvaný může všechno upravovat i mazat stejně jako ty. Jen čtení nastavit nejde.
> - Změny se ukážou až po synchronizaci, ne živě při psaní.
> - Do vaultu proto nepiš hesla ani klíče.
> - Agenty spouštěj jen na jednom počítači, jinak si budou přepisovat soubory.

## Cena
K 24. 12. 2026 stál Sync [5 USD měsíčně na osobu, při roční platbě 4 USD](https://obsidian.md/sync). Tarif Standard má [1 GB a soubory do 5 MB](https://obsidian.md/help/sync/plans), což na tenhle vault stačí.

## Zdarma místo Sync
- **Soukromý repozitář na GitHubu a plugin Git:** přenese všechno, ale nastavení je složitější a při úpravě stejné poznámky může vzniknout konflikt.
- **Plugin [Relay](https://community.obsidian.md/plugins/system3-relay):** nejvýš 3 lidé, píšete spolu živě, zdarma ale přenáší jen poznámky a plátna.

Nápověda Obsidianu: [sdílení](https://obsidian.md/help/sync/collaborate), [nastavení Sync](https://obsidian.md/help/sync/settings).

## Nový vzdálený trezor pro jiný vault
1. **Nastavení → Synchronizace → Vytvořit vzdálený trezor**, zadej název.
2. Vyber **šifrování**, později nejde změnit. Standardní je bez hesla, klíč spravuje Obsidian. End-to-end přečte jen ten, kdo zná heslo, a při jeho ztrátě trezor neotevřeš.
3. Klikni na **Vytvořit**, připoj místní vault, zapni ostatní typy souborů a restartuj Obsidian.
