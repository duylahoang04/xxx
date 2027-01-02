"""Spojení s programem MetaTrader 5 na tomhle počítači. Přihlášený účet si bere z něj, heslo nikde nezadáváš."""
import spolecne as S

MAGIC = 14270101  # podle tohohle čísla agenti poznají svoje obchody
MAGIC_ROBOTA = 140600  # obchody robota mt5/S14f_robot.mq5


def pripoj(terminal=""):
    try:
        import MetaTrader5 as mt5
    except ImportError:
        raise RuntimeError("chybí doplněk pro MT5, poklepej na „0 Připravit MT5.bat“") from None
    if not (mt5.initialize(terminal) if terminal else mt5.initialize()):
        raise RuntimeError(f"MT5 se nepřipojil, je spuštěný a přihlášený? {mt5.last_error()}")
    return mt5


def demo_ucet(mt5, cislo: int):
    """Vrátí účet, jen když je to přesně ten zadaný a je demo. Jinak odmítne. Ostrý účet povolit nejde."""
    u = mt5.account_info()
    if u is None:
        raise RuntimeError("v MT5 není přihlášený žádný účet")
    if u.login != cislo:
        raise RuntimeError(f"v MT5 je přihlášený jiný účet než {cislo} z nastavení")
    if u.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        raise RuntimeError("účet v MT5 není demo, příkazy neposílám")
    return u


def svicky(z, pocet, ted):
    """Minutové svíčky jako řádky pro agenta 1. Čas MT5 je čas serveru, pásmo je v zadání zdroje."""
    mt5 = pripoj(z["terminal"])
    if not mt5.symbol_select(z["symbol"], True):
        raise RuntimeError(f"symbol {z['symbol']} v MT5 není")
    server = lambda s: S.na_utc((S.datetime.fromtimestamp(s, S.timezone.utc)).replace(tzinfo=None), z["pasmo"])
    t = mt5.symbol_info_tick(z["symbol"])
    _, m = S.seance(ted)
    if t and m is not None and S.OTEVRENI < m < S.ZAVRENI:
        posun = (server(t.time) - ted).total_seconds()
        hodin = round(posun / 3600)
        if hodin and abs(hodin) <= 12 and abs(posun - hodin * 3600) < 90:
            raise RuntimeError(f"čas serveru MT5 nesedí o {hodin:+d} h, oprav „pasmo“ u zdroje")
    r = mt5.copy_rates_from_pos(z["symbol"], mt5.TIMEFRAME_M1, 0, pocet)
    if r is None or not len(r):
        raise RuntimeError(f"MT5 nedal ceny {z['symbol']}: {mt5.last_error()}")
    return [dict(cas=server(int(x["time"])).isoformat(), open=float(x["open"]), high=float(x["high"]), low=float(x["low"]),
                 close=float(x["close"]), volume=int(x["tick_volume"])) for x in r]
