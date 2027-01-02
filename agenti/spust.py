"""Spouští pět agentů za sebou: data, signál, riziko, exekuce, dohled. Během americké seance každou minutu, jinak jednou.

Chyby zapisuje do chyby.txt. Běžet smí jen jednou, druhé spuštění se samo ukončí.
"""
import socket
import sys
import time
import traceback
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import agent_1_data  # noqa: E402
import agent_2_signal  # noqa: E402
import agent_3_riziko  # noqa: E402
import agent_4_exekuce  # noqa: E402
import agent_5_dohled  # noqa: E402
import spolecne as S  # noqa: E402

AGENTI = (agent_1_data, agent_2_signal, agent_3_riziko, agent_4_exekuce, agent_5_dohled)
posledni_chyba = ""


def kolo():
    """Jeden průchod. Když agent spadne, ostatní běží dál a exekuce bez čerstvého slova od rizika nic neotevře."""
    global posledni_chyba
    ted = S.ted()
    for a in AGENTI:
        try:
            a.main(ted)
        except Exception:
            text = f"{a.__name__}\n{traceback.format_exc()}"
            print(text)
            if text != posledni_chyba:  # stejnou chybu nezapisuj každou minutu
                with (S.KOREN / "chyby.txt").open("a", encoding="utf-8") as f:
                    f.write(f"{ted.isoformat(timespec='seconds')} {text}\n")
            posledni_chyba = text


def bezi_seance():
    _, m = S.seance(S.ted())
    return m is not None and S.OTEVRENI - 20 <= m < S.ZAVRENI + 20


def main():
    zamek = socket.socket()
    try:
        zamek.bind(("127.0.0.1", 47114))
    except OSError:
        print("Agenti už běží v jiném okně.")
        return
    kolo()
    while bezi_seance():
        print(f"{S.datetime.now():%H:%M} hotovo, další kolo za minutu. Zavřením okna agenty zastavíš.")
        ted = S.ted()
        dalsi = ted.replace(second=3, microsecond=0) + timedelta(minutes=1)  # 3 s po celé minutě už je minuta hotová
        time.sleep((dalsi - ted).total_seconds())
        kolo()
    print("Hotovo. Výsledek je v poznámce Přehled agentů.")


if __name__ == "__main__":
    main()
