"""Složí mt5/S14f_robot.mq5 z indikátoru (stejný výpočet signálů) a robot_cast.mqh (příkazy). Spustit po každé změně: python3 mt5/vyrob_robota.py"""
from pathlib import Path
T = Path(__file__).parent


def sloz():
    s = (T / "S14f_signaly.mq5").read_text(encoding="utf-8-sig")
    def n(a, b, kolik=1):
        nonlocal s
        assert s.count(a) == kolik, (s.count(a), a); s = s.replace(a, b)
    i, j = s.index("//+---"), s.index("#define DNU")
    s = s[:i] + '''//+------------------------------------------------------------------+
//| S14f_robot.mq5 - obchoduje strategii S14f sám                    |
//| Vyrobeno skriptem mt5/vyrob_robota.py, tady nic neupravovat.     |
//| Obchoduje jen na účtu, jehož číslo je v nastavení.               |
//+------------------------------------------------------------------+
#property copyright "MF Millionaire Trading"
#property version   "1.00"
#include <Trade\\Trade.mqh>

input long   InpUcet       = 0;      // ČÍSLO ÚČTU, na kterém smí obchodovat (0 = vypnuto)
input bool   InpJenDemo    = true;   // Jen demo účet (pozor, FTMO vede jako demo i placenou challenge)
input double InpVelikost   = 0.8564; // Velikost: násobek k (0.8564 = „Střed“, denní pohyb účtu asi 0,75 %)
input double InpStopUctu   = 1.5;    // Denní stop v % účtu, platí i pro jeden obchod
input double InpTyden      = 4.0;    // Týdenní stop v % účtu
input double InpPauza      = 6.0;    // Pauza při propadu od startu v % (po rozboru zvýšit)
input double InpStart      = 0;      // Počáteční stav účtu (0 = stav při prvním spuštění)
input double InpCil        = 0;      // Cíl fáze v % (10 nebo 6, 0 = bez cíle): poslední 2 % poloviční velikost
input bool   InpServerUSA  = true;   // Server mění letní čas podle USA (false = podle EU)
input bool   InpPush       = true;   // Posílat zprávy na mobil
input bool   InpTest       = true;   // Po spuštění poslat zkušební zprávu

#define MAGIC 140600
CTrade obchod;
''' + s[j:]
    n('return "S14f_" +', 'return "S14fA_" +')  # vlastní paměť, indikátor může běžet vedle
    n("   return false;\n}\n// Poslední pozice", "   gDalsiPokus = 0; return true; // robot na mobil nečeká\n}\nbool Ticho(string text) { Print(\"S14f: \", text); return true; } // pokyny pro člověka robot jen zapíše\n// Poslední pozice")
    n('Posli("ZAVŘI HNED', 'Ticho("ZAVŘI HNED'); n('Posli("ZAVŘI vše', 'Ticho("ZAVŘI vše'); n('Posli(kdy + " DENNÍ STOP', 'Ticho(kdy + " DENNÍ STOP'); n("Posli(TextZmeny(", "Ticho(TextZmeny(")
    n('   Ohlas(dnes, po); Uloz("bod"', '   if(po != pred) Uloz("vstup", (double)(long)bod);\n   Ohlas(dnes, po); Uloz("bod"')
    n('"S14f – jen signály, nic neobchoduje\\n" + gStav', '"S14f robot\\n" + gStav + (gRobot != "" ? "\\n" + gRobot : "")')
    n("void Ukaz()", (T / "robot_cast.mqh").read_text() + "\nvoid Ukaz()")
    n("   EventSetTimer(1);", "   obchod.SetExpertMagicNumber(MAGIC); obchod.SetDeviationInPoints(500); obchod.SetTypeFillingBySymbol(_Symbol);\n   EventSetTimer(1);")
    n("{ Krok(); Ukaz(); }", "{ Krok(); Srovnej(); Ukaz(); }")
    return s[:s.index("int OnCalculate")] + "void OnTick() {}\n"


if __name__ == "__main__": (T / "S14f_robot.mq5").write_text("\ufeff" + sloz(), encoding="utf-8")
