"""Upozornění na telefon přes Telegram (zdarma). Bez nastavení jen vypíše do konzole.

V .env (nikdy ne do gitu):
  TELEGRAM_BOT_TOKEN=...   (od @BotFather)
  TELEGRAM_CHAT_ID=...     (tvoje chat id)
"""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request


def posli(text: str) -> bool:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")
    print(f"[UPOZORNĚNÍ] {text}", flush=True)
    if not token or not chat:
        return False
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=data, timeout=10) as r:
            return json.loads(r.read()).get("ok", False)
    except Exception as e:  # upozornění nesmí shodit bota; token se nevypisuje
        print(f"[UPOZORNĚNÍ] Telegram selhal: {type(e).__name__}", flush=True)
        return False
