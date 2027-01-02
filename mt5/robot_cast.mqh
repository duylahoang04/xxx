//--- ROBOT: příkazy ---------------------------------------------------
// Krok() rozhodne, co S14f drží (Ohlaseno). Srovnej() podle toho srovná skutečnou pozici na účtu.
datetime gDalsiPrikaz = 0; // po každém příkazu se chvíli čeká, než se pozice ukáže na účtu
datetime gPoslChyba = 0;
double   gZaklad = 0, gVrchol = 0;
string   gRobot = "";

void Hlas(string text) { Posli("Robot: " + text); }
string KlicU(string co) { return "S14fR_" + IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + "_" + co; }
double CtiU(string co) { return GlobalVariableGet(KlicU(co)); }
void UlozU(string co, double v) { GlobalVariableSet(KlicU(co), v); GlobalVariablesFlush(); }

// Součet otevřených lotů robota se znaménkem. Ruční obchody uživatele nechává být.
double MojePozice()
{
   double l = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
      if(PositionGetTicket(i) > 0 && PositionGetString(POSITION_SYMBOL) == _Symbol && PositionGetInteger(POSITION_MAGIC) == MAGIC)
         l += PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? PositionGetDouble(POSITION_VOLUME) : -PositionGetDouble(POSITION_VOLUME);
   return l;
}
bool ZavriVse(string proc)
{
   bool ok = true;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong t = PositionGetTicket(i);
      if(t == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol || PositionGetInteger(POSITION_MAGIC) != MAGIC) continue;
      if(!obchod.PositionClose(t) || (obchod.ResultRetcode() != TRADE_RETCODE_DONE && obchod.ResultRetcode() != TRADE_RETCODE_PLACED)) ok = false;
   }
   gDalsiPrikaz = (datetime)((long)TimeGMT() + (ok ? 2 : 5));
   if(ok) { UlozU("drzi", 0); Hlas("zavřeno (" + proc + "), účet " + DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 0) + "."); }
   else if((long)TimeGMT() - (long)gPoslChyba >= 120)
   { gPoslChyba = TimeGMT(); Hlas("POZOR, pozice se nedaří zavřít (" + obchod.ResultRetcodeDescription() + "). Zavři ji ručně, zkouším to dál."); }
   return ok;
}

// Limity z plánu rizika. Vrací důvod, proč se nesmí obchodovat, nebo "".
string Limity(datetime dnes)
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY), bal = AccountInfoDouble(ACCOUNT_BALANCE);
   if(eq <= 0 || bal <= 0) return "účet není připojený";
   if(CtiU("start") <= 0) UlozU("start", InpStart > 0 ? InpStart : bal);
   double start = InpStart > 0 ? InpStart : CtiU("start");
   if(CtiU("den") != (double)(long)dnes) { UlozU("denstart", bal); UlozU("den", (double)(long)dnes); UlozU("denstop", 0); UlozU("drzi", 0); }
   datetime tyden = (datetime)((long)dnes - ((DenTydne(dnes) + 6) % 7) * 86400); // pondělí
   if(CtiU("tyden") != (double)(long)tyden) { UlozU("tydstart", bal); UlozU("tyden", (double)(long)tyden); UlozU("tydstop", 0); }
   gVrchol = MathMax(CtiU("vrchol"), MathMax(start, eq)); if(gVrchol > CtiU("vrchol")) UlozU("vrchol", gVrchol);
   gZaklad = CtiU("denstart");
   if(eq <= start * 0.90 || eq <= gVrchol - start * 0.15) UlozU("konec", 1);
   if(CtiU("konec") > 0) return "konec strategie (−10 % od startu nebo −15 % od vrcholu)";
   if(eq <= start * (1 - InpPauza / 100.0) && CtiU("pauza") < InpPauza) UlozU("pauza", InpPauza);
   if(CtiU("pauza") >= InpPauza) return "pauza, účet spadl o " + DoubleToString(InpPauza, 0) + " % od startu. Po rozboru zvyš v nastavení Pauzu";
   if(eq <= CtiU("tydstart") - start * InpTyden / 100.0) UlozU("tydstop", 1);
   if(CtiU("tydstop") > 0) return "týdenní stop, další obchod až v pondělí";
   if(eq <= gZaklad - gZaklad * InpStopUctu / 100.0) UlozU("denstop", 1);
   if(CtiU("denstop") > 0) return "dnes už konec (denní stop nebo pozice zavřená mimo robota)";
   return "";
}
double RobotLoty(int smer, double cena)
{
   double start = InpStart > 0 ? InpStart : CtiU("start"), paka = MathMin(4.0, gPaka * gVel);
   if(InpCil > 0 && AccountInfoDouble(ACCOUNT_EQUITY) >= start * (1 + (InpCil - 2) / 100.0)) paka *= 0.5;
   double l = MathMin(Loty(cena, paka), SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX)), marze = 0, krok = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   if(l <= 0 || !OrderCalcMargin(smer > 0 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, l, cena, marze)) return 0;
   double volna = AccountInfoDouble(ACCOUNT_MARGIN_FREE) * 0.95;
   if(marze > volna && marze > 0) l = MathFloor(l * volna / marze / krok) * krok;
   return l < SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN) ? 0 : l;
}
bool Otevri(int smer)
{
   double cena = SymbolInfoDouble(_Symbol, smer > 0 ? SYMBOL_ASK : SYMBOL_BID), l = RobotLoty(smer, cena);
   double tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE), ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   gDalsiPrikaz = (datetime)((long)TimeGMT() + 5);
   if(cena <= 0 || l <= 0 || tv <= 0 || ts <= 0) { gRobot = "velikost obchodu nejde spočítat"; return false; }
   // stop = kolik smí účet dnes ještě ztratit, včetně už zavřených dnešních obchodů
   double smi = gZaklad * InpStopUctu / 100.0 + AccountInfoDouble(ACCOUNT_BALANCE) - gZaklad, dal = smi / (l * tv / ts);
   if(smi <= 0) { UlozU("denstop", 1); return false; }
   double sl = MathRound((cena - smer * dal) / ts) * ts;
   bool ok = smer > 0 ? obchod.Buy(l, _Symbol, 0, sl, 0, "S14f") : obchod.Sell(l, _Symbol, 0, sl, 0, "S14f");
   ok = ok && (obchod.ResultRetcode() == TRADE_RETCODE_DONE || obchod.ResultRetcode() == TRADE_RETCODE_PLACED || obchod.ResultRetcode() == TRADE_RETCODE_DONE_PARTIAL);
   if(ok) { UlozU("drzi", smer); Hlas(Smer(smer) + " " + DoubleToString(l, 2) + " lotu, cena " + DoubleToString(obchod.ResultPrice() > 0 ? obchod.ResultPrice() : cena, 1) + ", stop " + DoubleToString(sl, 1) + "."); }
   else if((long)TimeGMT() - (long)gPoslChyba >= 120)
   { gPoslChyba = TimeGMT(); Hlas("příkaz neprošel (" + obchod.ResultRetcodeDescription() + "), zkouším znovu."); }
   return ok;
}

void Srovnej()
{
   gRobot = "";
   if(InpUcet <= 0 || (long)AccountInfoInteger(ACCOUNT_LOGIN) != (long)InpUcet) { gRobot = "VYPNUTO: do nastavení napiš číslo účtu, na kterém smí obchodovat"; return; }
   if(InpJenDemo && AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO) { gRobot = "VYPNUTO: tohle není demo účet"; return; }
   if(!TerminalInfoInteger(TERMINAL_CONNECTED)) { gRobot = "MT5 není připojené"; return; }
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED)) { gRobot = "zapni v MT5 tlačítko Algo Trading"; return; }
   datetime utc = TimeGMT(), ny = UtcNaNY(utc), dnes = Pulnoc(ny);
   if((long)utc < (long)gDalsiPrikaz) return;
   string proc = Limity(dnes);
   double mam = MojePozice();
   int cil = Ohlaseno(dnes), ted = mam > 0 ? 1 : (mam < 0 ? -1 : 0), mel = (int)CtiU("drzi");
   if(proc == "" && ted == 0 && mel != 0) // pozici zavřel stop nebo člověk: dnes se znovu neotvírá
   { UlozU("drzi", 0); UlozU("denstop", 1); Hlas("pozice je zavřená stopem nebo ručně. Dnes už neobchoduju."); return; }
   if(proc != "")
   {
      gRobot = proc; cil = 0;
      if(CtiU("hlaseno") != (double)(long)dnes) { UlozU("hlaseno", (double)(long)dnes); Hlas(proc + "."); }
   }
   if(ted != 0 && ted != cil) { ZavriVse(proc != "" ? proc : "signál S14f"); return; } // otočení směru dokončí další sekunda
   if(cil == 0 || ted != 0) return;
   // vstup jen do 5 minut od kontroly, kdy signál přišel
   datetime bod = (datetime)(long)GlobalVariableGet(Klic("vstup"));
   if((long)ny - (long)bod > 300) { gRobot = "na vstup je pozdě, čekám na další signál"; return; }
   Otevri(cil);
}
