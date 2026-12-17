"""Plánované zprávy (CPI, NFP, FOMC) a pravidlo pauzy kolem nich.

Čistá logika bez sítě, aby šla testovat a použít i v backtestu.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

UTC = ZoneInfo("UTC")
NY = ZoneInfo("America/New_York")


@dataclass(frozen=True)
class Udalost:
    typ: str
    cas: datetime  # aware, UTC

    def popis(self) -> str:
        ny = self.cas.astimezone(NY)
        return f"{self.typ} {ny:%Y-%m-%d %H:%M} NY"


@dataclass(frozen=True)
class Rozhodnuti:
    nove_vstupy: bool          # smí strategie otevřít nový obchod?
    zavrit_otevrene_do: datetime | None  # pokud má být otevřená pozice zavřena, do kdy (UTC)
    duvod: str
    dalsi_udalost: Udalost | None


def nacti_kalendar(cesta: str | Path) -> list[Udalost]:
    data = yaml.safe_load(Path(cesta).read_text(encoding="utf-8"))
    tz = ZoneInfo(data.get("casova_zona", "America/New_York"))
    udalosti = []
    for u in data.get("udalosti") or []:
        d = u["datum"] if isinstance(u["datum"], date) else date.fromisoformat(str(u["datum"]))
        h, m = (int(x) for x in str(u["cas"]).split(":"))
        lokalni = datetime.combine(d, time(h, m), tzinfo=tz)
        udalosti.append(Udalost(u["typ"], lokalni.astimezone(UTC)))
    return sorted(udalosti, key=lambda x: x.cas)


def chybejici_mesice(udalosti: list[Udalost], typy: list[str], rok: int) -> dict[str, list[int]]:
    """Které měsíce daného roku nemají záznam pro daný typ (např. CPI)."""
    vysledek = {}
    for t in typy:
        mesice = {u.cas.astimezone(NY).month for u in udalosti if u.typ == t and u.cas.astimezone(NY).year == rok}
        chybi = [m for m in range(1, 13) if m not in mesice]
        if chybi:
            vysledek[t] = chybi
    return vysledek


def _konec_drzeni(ted: datetime, konec_ny: str) -> datetime:
    h, m = (int(x) for x in konec_ny.split(":"))
    ny = ted.astimezone(NY)
    konec = datetime.combine(ny.date(), time(h, m), tzinfo=NY)
    if konec <= ny:  # po 16:00 NY už by se neotevíralo, ale pro jistotu další den
        konec += timedelta(days=1)
    return konec.astimezone(UTC)


def rozhodni(ted: datetime, udalosti: list[Udalost], nastaveni: dict) -> Rozhodnuti:
    """Pravidlo pauzy pro okamžik `ted` (aware datetime).

    v1 (Duy): žádný nový vstup `pred_minut` před a `po_minut` po zprávě.
    Návrh v2 (drzeni_pres_udalost = zakazat): neotevírat obchod, který by do konce držení
    (16:00 NY) překryl zprávu; otevřený zavřít `zavrit_minut_pred` minut před ní.
    """
    if ted.tzinfo is None:
        raise ValueError("čas musí mít časovou zónu")
    ted = ted.astimezone(UTC)
    p = nastaveni
    pred = timedelta(minutes=p["pred_minut"])
    po = timedelta(minutes=p["po_minut"])
    zakazat_drzeni = p.get("drzeni_pres_udalost", "povolit") == "zakazat"

    budouci = [u for u in udalosti if u.cas + po > ted]
    dalsi = budouci[0] if budouci else None

    for u in budouci:
        if u.cas - pred <= ted < u.cas + po:
            return Rozhodnuti(False, None, f"okno ±{p['pred_minut']}/{p['po_minut']} min kolem {u.popis()}", u)

    if zakazat_drzeni:
        konec = _konec_drzeni(ted, p.get("konec_drzeni_ny", "16:00"))
        prekryte = [u for u in budouci if ted < u.cas <= konec]
        if prekryte:
            u = prekryte[0]
            zavrit = u.cas - timedelta(minutes=p.get("zavrit_minut_pred", 5))
            return Rozhodnuti(False, zavrit, f"obchod by držel přes {u.popis()} (návrh v2)", u)

    return Rozhodnuti(True, None, "bez plánované zprávy v okně", dalsi)
