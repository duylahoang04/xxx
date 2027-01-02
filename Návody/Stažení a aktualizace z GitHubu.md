---
tags: [navod]
---
# Stažení a aktualizace z GitHubu

Zpět na [[Návody/Návody|Návody]]. Vault je kopie repozitáře [duylahoang04/xxx](https://github.com/duylahoang04/xxx) a k tomu přidané složky `Mapa`, `agenti` a `Návody`.

## Aktualizovat vault MFMP
Napiš Claudovi „aktualizuj mapu“. Nové verze se samy nestahují.

> [!warning] Ve vaultu MFMP nespouštěj `git pull`
> Hlásil by konflikt, protože některé soubory jsou tu upravené.

## Stáhnout čistou kopii jinam
Hodí se na novém počítači nebo pro někoho, kdo nemá Obsidian Sync.

**S Gitem**, v PowerShellu (cestu nahraď svou):

```powershell
cd "C:\cesta\ke\slozce"
git clone https://github.com/duylahoang04/xxx MF-Millionaire
```

Novější verzi téhle čisté kopie stáhneš ze stejné složky:

```powershell
git -C MF-Millionaire pull
```

**Bez Gitu:** na GitHubu dej **Code → Download ZIP**, klikni na soubor pravým tlačítkem a zvol **Extrahovat vše**.

V Obsidianu pak začni poznámkou `MOZEK`. Složku `.claude` Obsidian neukazuje, na disku ale je.
