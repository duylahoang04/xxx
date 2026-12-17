"""Hlavní smyčka zpravodajského bota.

Spuštění (na tvém počítači, ne v cloudu Claude, tam je síť zablokovaná):
  python -m zpravy.bot --test-zdroje     # jednou: který zdroj odpovídá a jak je rychlý
  python -m zpravy.bot --stav            # jen řekne, jestli teď smí strategie otevírat obchody
  python -m zpravy.bot                   # běží pořád, čte zprávy, hodnotí, upozorňuje

Výstupy:
  stav/pauza.json        -> co smí strategie (čte ji motor strategie / paper trading)
  journal/zpravy.jsonl   -> každá zpráva se skóre a zpožděním (pro pozdější rozbor)
Bot NIKDY neobchoduje.
"""
from __future__ import annotations

import argparse
import json
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from . import hodnoceni, kalendar, upozorneni, zdroje

KOREN = Path(__file__).resolve().parent.parent


def nacti_env(cesta: Path = KOREN / ".env") -> None:
    if not cesta.exists():
        return
    for radek in cesta.read_text(encoding="utf-8").splitlines():
        if "=" in radek and not radek.lstrip().startswith("#"):
            k, v = radek.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"'))


def nastaveni() -> dict:
    return yaml.safe_load((KOREN / "config/zpravodajsky_bot.yaml").read_text(encoding="utf-8"))


def spoj_stav(planovane: kalendar.Rozhodnuti, neplan_pauza_do: datetime | None, neplan_duvod: str,
              ted: datetime) -> dict:
    """Výsledné rozhodnutí = nejpřísnější z plánovaných a neplánovaných zpráv."""
    nove = planovane.nove_vstupy
    duvody = [] if nove else [planovane.duvod]
    if neplan_pauza_do and ted < neplan_pauza_do:
        nove = False
        duvody.append(f"neplánovaná zpráva: {neplan_duvod} (pauza do {neplan_pauza_do:%H:%M} UTC)")
    return {
        "cas_utc": ted.isoformat(timespec="seconds"),
        "nove_vstupy_povoleny": nove,
        "zavrit_otevrene_do_utc": planovane.zavrit_otevrene_do.isoformat() if planovane.zavrit_otevrene_do else None,
        "duvod": "; ".join(duvody) or planovane.duvod,
        "dalsi_planovana": planovane.dalsi_udalost.popis() if planovane.dalsi_udalost else None,
    }


def zpracuj(zprava: zdroje.Zprava, vaha: int, nast: dict) -> hodnoceni.Hodnoceni:
    h = hodnoceni.ohodnot_pravidly(zprava.titulek, zprava.text, vaha)
    ai = nast.get("ai", {})
    if ai.get("zapnuto") and h.skore >= ai.get("ai_od_skore", 4):
        try:
            h = hodnoceni.ohodnot_ai(zprava.titulek, zprava.text, zprava.zdroj, ai["model"])
        except Exception as e:
            h.duvod += f" (AI nedostupná: {type(e).__name__})"
    return h


def _zapis_json(cesta: Path, data) -> None:
    cesta.parent.mkdir(parents=True, exist_ok=True)
    tmp = cesta.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(cesta)


def test_zdroju() -> None:
    kontakt = os.environ.get("ZPRAVY_KONTAKT", "")
    for z in zdroje.nacti_zdroje(KOREN / "config/zdroje_zprav.yaml"):
        t0 = time.monotonic()
        try:
            zp = zdroje.stahni(z, kontakt)
            ms = (time.monotonic() - t0) * 1000
            nejnovejsi = max((x.publikovano for x in zp if x.publikovano), default=None)
            print(f"OK   {z['id']:22} {len(zp):3} zpráv, odpověď {ms:5.0f} ms, nejnovější {nejnovejsi}")
        except Exception as e:
            print(f"CHYBA {z['id']:22} {type(e).__name__}: {e}")


def smycka(jednou: bool = False) -> None:
    nast = nastaveni()
    udalosti = kalendar.nacti_kalendar(KOREN / "config/kalendar_udalosti.yaml")
    rok = datetime.now(timezone.utc).year
    for r in (rok, rok + 1):
        chybi = kalendar.chybejici_mesice(udalosti, ["CPI", "NFP"], r)
        if chybi:
            print(f"[KALENDÁŘ] {r}: chybí měsíce {chybi} – doplň z bls.gov do config/kalendar_udalosti.yaml")
    seznam = zdroje.nacti_zdroje(KOREN / "config/zdroje_zprav.yaml")
    vahy = {z["id"]: z.get("vaha", 0) for z in seznam}
    videne_cesta = KOREN / nast["videne_soubor"]
    videne = set(json.loads(videne_cesta.read_text())) if videne_cesta.exists() else set()
    prvni_kolo = not videne  # při prvním spuštění neupozorňovat na staré zprávy
    kontakt = os.environ.get("ZPRAVY_KONTAKT", "")
    pauza_do, pauza_duvod = None, ""
    denik = KOREN / nast["denik"]
    denik.parent.mkdir(parents=True, exist_ok=True)

    while True:
        ted = datetime.now(timezone.utc)
        for z in seznam:
            try:
                zpravy_zdroje = zdroje.stahni(z, kontakt)
            except Exception as e:
                print(f"[ZDROJ] {z['id']} nedostupný: {type(e).__name__}", flush=True)
                continue
            for zp in zpravy_zdroje:
                if zp.id in videne:
                    continue
                videne.add(zp.id)
                if prvni_kolo:
                    continue
                h = zpracuj(zp, vahy[z["id"]], nast)
                with denik.open("a", encoding="utf-8") as f:
                    f.write(json.dumps({
                        "stazeno": zp.stazeno.isoformat(timespec="seconds"),
                        "publikovano": zp.publikovano.isoformat() if zp.publikovano else None,
                        "zpozdeni_s": zp.zpozdeni_s(), "zdroj": zp.zdroj, "titulek": zp.titulek,
                        "odkaz": zp.odkaz, "skore": h.skore, "kategorie": h.kategorie,
                        "duvod": h.duvod, "metoda": h.metoda}, ensure_ascii=False) + "\n")
                np_ = nast["neplanovane"]
                if h.skore >= np_["pauza_od_skore"]:
                    pauza_do = ted + timedelta(minutes=np_["pauza_minut"])
                    pauza_duvod = zp.titulek[:120]
                    upozorneni.posli(f"⛔ PAUZA nových obchodů {np_['pauza_minut']} min. Skóre {h.skore}/10\n"
                                     f"{zp.titulek}\n{h.duvod}\n{zp.odkaz}\nRozhoduješ ty.")
                elif h.skore >= np_["upozornit_od_skore"]:
                    upozorneni.posli(f"⚠️ Skóre {h.skore}/10: {zp.titulek}\n{h.duvod}\n{zp.odkaz}")
        prvni_kolo = False
        _zapis_json(videne_cesta, sorted(videne)[-5000:])

        stav = spoj_stav(kalendar.rozhodni(ted, udalosti, nast["pauza"]), pauza_do, pauza_duvod, ted)
        _zapis_json(KOREN / nast["stav_soubor"], stav)
        if jednou:
            print(json.dumps(stav, ensure_ascii=False, indent=1))
            return
        dalsi = kalendar.rozhodni(ted, udalosti, nast["pauza"]).dalsi_udalost
        blizko = dalsi and abs((dalsi.cas - ted).total_seconds()) <= 120
        time.sleep(nast["interval_kolem_udalosti_sekund"] if blizko else nast["interval_sekund"])


def main() -> None:
    ap = argparse.ArgumentParser(description="Zpravodajský bot (nikdy neobchoduje)")
    ap.add_argument("--test-zdroje", action="store_true")
    ap.add_argument("--stav", action="store_true", help="jen vypiš, jestli teď smí strategie otevírat obchody")
    ap.add_argument("--jednou", action="store_true", help="jedno kolo stahování a konec")
    a = ap.parse_args()
    nacti_env()
    if a.test_zdroje:
        test_zdroju()
    elif a.stav:
        nast = nastaveni()
        ud = kalendar.nacti_kalendar(KOREN / "config/kalendar_udalosti.yaml")
        ted = datetime.now(timezone.utc)
        print(json.dumps(spoj_stav(kalendar.rozhodni(ted, ud, nast["pauza"]), None, "", ted),
                         ensure_ascii=False, indent=1))
    else:
        smycka(jednou=a.jednou)


if __name__ == "__main__":
    main()
