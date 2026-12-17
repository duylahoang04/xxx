"""Stahování zpráv z bezplatných primárních zdrojů (RSS a JSON). Jen standardní knihovna."""
from __future__ import annotations

import hashlib
import json
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import yaml

# Fed, BLS a SEC chtějí, aby automat řekl, kdo je (SEC to vyžaduje). Kontakt doplň v .env jako
# ZPRAVY_KONTAKT (např. e-mail); bez něj se pošle obecný název.
UA_ZAKLAD = "mf-zpravodajsky-bot/0.1"


@dataclass
class Zprava:
    zdroj: str
    titulek: str
    odkaz: str
    text: str
    publikovano: datetime | None
    stazeno: datetime

    @property
    def id(self) -> str:
        return hashlib.sha1(f"{self.zdroj}|{self.odkaz}|{self.titulek}".encode()).hexdigest()[:16]

    def zpozdeni_s(self) -> float | None:
        """Kolik sekund uběhlo od zveřejnění do stažení (měří, jak rychlý zdroj je)."""
        if self.publikovano is None:
            return None
        return (self.stazeno - self.publikovano).total_seconds()


def nacti_zdroje(cesta: str | Path) -> list[dict]:
    return yaml.safe_load(Path(cesta).read_text(encoding="utf-8"))["zdroje"]


def _cas(s: str | None) -> datetime | None:
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def parsuj_rss(xml_text: str | bytes, zdroj_id: str, ted: datetime) -> list[Zprava]:
    """RSS 2.0 i Atom."""
    koren = ET.fromstring(xml_text)
    zpravy = []
    for item in koren.iter():
        tag = item.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        def najdi(*jmena):
            for ch in item:
                if ch.tag.split("}")[-1] in jmena:
                    if ch.tag.split("}")[-1] == "link" and ch.get("href"):
                        return ch.get("href")
                    return (ch.text or "").strip()
            return ""
        zpravy.append(Zprava(
            zdroj=zdroj_id,
            titulek=najdi("title"),
            odkaz=najdi("link", "guid", "id"),
            text=najdi("description", "summary", "content"),
            publikovano=_cas(najdi("pubDate", "published", "updated", "date")),
            stazeno=ted,
        ))
    return zpravy


def parsuj_bybit(json_text: str | bytes, zdroj_id: str, ted: datetime) -> list[Zprava]:
    """Bybit v5 /announcements/index: result.list[] s title, description, url, dateTimestamp (ms)."""
    data = json.loads(json_text)
    zpravy = []
    for a in (data.get("result") or {}).get("list") or []:
        ts = a.get("dateTimestamp") or a.get("publishTime")
        pub = datetime.fromtimestamp(int(ts) / 1000, tz=timezone.utc) if ts else None
        zpravy.append(Zprava(zdroj_id, a.get("title", ""), a.get("url", ""), a.get("description", ""), pub, ted))
    return zpravy


PARSERY = {"rss": parsuj_rss, "bybit_json": parsuj_bybit}


def stahni(zdroj: dict, kontakt: str = "", timeout: float = 10.0) -> list[Zprava]:
    ua = f"{UA_ZAKLAD} {kontakt}".strip()
    req = urllib.request.Request(zdroj["url"], headers={"User-Agent": ua, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        telo = r.read()
    return PARSERY[zdroj["typ"]](telo, zdroj["id"], datetime.now(timezone.utc))
