//+------------------------------------------------------------------+
//| S14f_robot.mq5 - obchoduje strategii S14f sám                    |
//| Vyrobeno skriptem mt5/vyrob_robota.py, tady nic neupravovat.     |
//| Obchoduje jen na účtu, jehož číslo je v nastavení.               |
//+------------------------------------------------------------------+
#property copyright "MF Millionaire Trading"
#property version   "1.00"
#include <Trade\Trade.mqh>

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
#define DNU 15
#define MIN 390
#define ZAC 570

double   gO[16][390], gH[16][390], gL[16][390], gC[16][390]; // 0..14 historie (14 = včera), 15 = dnes
datetime gDen[16];        // půlnoc dne v čase New Yorku
double   gSig[390];       // průměrný odklon od otevření
double   gPaka = 0;       // páka před násobkem k
bool     gHist = false;   // historie připravena
datetime gHistDen = 0;    // pro který den je připravena
string   gChyba = "";
datetime gPoslZprava = 0; // poslední zpracovaný bod (čas NY)
datetime gPoslVypocet = 0;
int      gCil[12];        // rozhodnutí dne
double   gHorni = 0, gDolni = 0, gPrumer = 0;
string   gStav = "";
int      gPosledni = -1;  // poslední skutečná minuta v načteném dni
double   gVel = 0;        // velikost platná dnes; od 10:00 NY se do konce dne nemění
datetime gCekaBod = 0, gCekaOd = 0; // na svíčky se čeká od prvního pokusu, ne od času kontroly (Mac mohl spát)
datetime gDalsiPokus = 0; // po neúspěšném odeslání se čeká 10 s (limit MT5 je 10 zpráv za minutu)
bool     gNutnyVcerejsek = true; // vypíná jen test, v datech NQ některé dny chybí
int      gSpatnyCas = 0;  // kolik sekund po sobě nesedí čas serveru

//--- kalendář ---------------------------------------------------------
datetime Datum(int r, int m, int d)
{
   MqlDateTime t; ZeroMemory(t);
   t.year = r; t.mon = m; t.day = d;
   return StructToTime(t);
}
datetime Pulnoc(datetime t) { return (datetime)((long)t - (long)t % 86400); }
int DenTydne(datetime t) { MqlDateTime s; TimeToStruct(t, s); return s.day_of_week; } // 0 = neděle
int Rok(datetime t) { MqlDateTime s; TimeToStruct(t, s); return s.year; }

// n-tý den v týdnu (dow) v měsíci; n = 5 znamená poslední
datetime NtyDen(int rok, int mes, int dow, int n)
{
   if(n < 5)
   {
      datetime p = Datum(rok, mes, 1);
      int posun = (dow - DenTydne(p) + 7) % 7;
      return (datetime)((long)p + (posun + 7 * (n - 1)) * 86400);
   }
   datetime dalsi = (mes == 12) ? Datum(rok + 1, 1, 1) : Datum(rok, mes + 1, 1);
   datetime posl = (datetime)((long)dalsi - 86400);
   int zpet = (DenTydne(posl) - dow + 7) % 7;
   return (datetime)((long)posl - zpet * 86400);
}
bool LetniUSA(datetime utc) // od 2. neděle března 7:00 UTC do 1. neděle listopadu 6:00 UTC
{
   int r = Rok(utc);
   return (long)utc >= (long)NtyDen(r, 3, 0, 2) + 7 * 3600 && (long)utc < (long)NtyDen(r, 11, 0, 1) + 6 * 3600;
}
bool LetniEU(datetime utc) // od poslední neděle března do poslední neděle října, 1:00 UTC
{
   int r = Rok(utc);
   return (long)utc >= (long)NtyDen(r, 3, 0, 5) + 3600 && (long)utc < (long)NtyDen(r, 10, 0, 5) + 3600;
}
datetime UtcNaNY(datetime utc) { return (datetime)((long)utc - (LetniUSA(utc) ? 4 : 5) * 3600); }
int PosunServeru(datetime utc) { return ((InpServerUSA ? LetniUSA(utc) : LetniEU(utc)) ? 3 : 2) * 3600; }
datetime ServerNaUtc(datetime s)
{
   datetime u = (datetime)((long)s - 7200);
   return (datetime)((long)s - PosunServeru(u));
}
datetime ServerNaNY(datetime s) { return UtcNaNY(ServerNaUtc(s)); }

datetime VelkyPatek(int r)
{
   int a = r % 19, b = r / 100, c = r % 100, d = b / 4, e = b % 4, f = (b + 8) / 25, g = (b - f + 1) / 3;
   int h = (19 * a + b - d - g + 15) % 30, i = c / 4, k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7;
   int m = (a + 11 * h + 22 * l) / 451, mes = (h + l - 7 * m + 114) / 31, den = (h + l - 7 * m + 114) % 31 + 1;
   return (datetime)((long)Datum(r, mes, den) - 2 * 86400);
}
datetime Pozorovany(datetime d) // sobota -> pátek, neděle -> pondělí
{
   int w = DenTydne(d);
   if(w == 6) return (datetime)((long)d - 86400);
   if(w == 0) return (datetime)((long)d + 86400);
   return d;
}
bool Svatek(datetime den) // burza v New Yorku zavřena celý den
{
   int r = Rok(den);
   datetime novy = Datum(r, 1, 1);
   if(DenTydne(novy) == 0) novy = (datetime)((long)novy + 86400); // v sobotu se nepřesouvá
   return den == novy || den == NtyDen(r, 1, 1, 3) || den == NtyDen(r, 2, 1, 3) || den == VelkyPatek(r)
          || den == NtyDen(r, 5, 1, 5) || den == Pozorovany(Datum(r, 6, 19)) || den == Pozorovany(Datum(r, 7, 4))
          || den == NtyDen(r, 9, 1, 1) || den == NtyDen(r, 11, 4, 4) || den == Pozorovany(Datum(r, 12, 25));
}
bool ZkracenyDen(datetime den) // burza zavírá v 13:00 NY: strategie na takových dnech netestována
{
   int r = Rok(den), w = DenTydne(den);
   if(Svatek(den)) return false;
   if((long)den == (long)NtyDen(r, 11, 4, 4) + 86400) return true;
   if(den == Datum(r, 12, 24) && w >= 1 && w <= 4) return true;
   if(den == Datum(r, 7, 3) && w >= 1 && w <= 4) return true;
   return false;
}
bool Fomc(datetime den) // federalreserve.gov/monetarypolicy/fomccalendars.htm, staženo 21. 12. 2026
{
   string s = TimeToString(den, TIME_DATE);
   return StringFind("2027.01.27,2027.03.17,2027.04.28,2027.06.09,2027.07.28,2027.09.15,2027.10.27,2027.11.17,", s) >= 0;
}
bool PredZavrenim(datetime den)
{
   return DenTydne(den) == 5 || Svatek((datetime)((long)den + 86400));
}

//--- data -------------------------------------------------------------
// Načte seanci 9:30-16:00 NY do řádku "radek". Vrací počet skutečných minut.
int NactiDen(datetime denNY, int radek, int doMinuty)
{
   for(int i = 0; i < MIN; i++) { gC[radek][i] = 0; gO[radek][i] = 0; gH[radek][i] = 0; gL[radek][i] = 0; }
   // okno v čase serveru s rezervou; přesný čas NY se počítá u každé svíčky
   datetime od = (datetime)((long)denNY + ZAC * 60 + 5 * 3600);
   datetime konec = (datetime)((long)denNY + 960 * 60 + 9 * 3600);
   MqlRates r[];
   int n = CopyRates(_Symbol, PERIOD_M1, od, konec, r);
   if(n <= 0) return 0;
   int pocet = 0; gPosledni = -1;
   for(int i = 0; i < n; i++)
   {
      datetime ny = ServerNaNY(r[i].time);
      if(Pulnoc(ny) != denNY) continue;
      int k = (int)(((long)ny % 86400) / 60) - ZAC;
      if(k < 0 || k >= doMinuty) continue;
      gO[radek][k] = r[i].open; gH[radek][k] = r[i].high; gL[radek][k] = r[i].low; gC[radek][k] = r[i].close;
      pocet++; if(k > gPosledni) gPosledni = k;
   }
   if(gC[radek][0] == 0) return 0; // chybí otevírací minuta 9:30
   for(int k = 1; k < doMinuty; k++)
      if(gC[radek][k] == 0)
      { gC[radek][k] = gC[radek][k - 1]; gO[radek][k] = gC[radek][k]; gH[radek][k] = gC[radek][k]; gL[radek][k] = gC[radek][k]; }
   return pocet;
}

bool PripravHistorii(datetime dnes)
{
   gHist = false; gChyba = "";
   int radek = DNU - 1, preskoceno = 0;
   datetime d = (datetime)((long)dnes - 86400);
   while(radek >= 0)
   {
      if(((long)dnes - (long)d) / 86400 > 40)
      { gChyba = "málo historie (mám " + IntegerToString(DNU - 1 - radek) + " z 15 dnů, chvíli počkej)"; return false; }
      int w = DenTydne(d);
      if(w >= 1 && w <= 5 && !Svatek(d) && !ZkracenyDen(d))
      {
         if(NactiDen(d, radek, MIN) >= 370) { gDen[radek] = d; radek--; }
         else
         {
            if(radek == DNU - 1 && gNutnyVcerejsek) { gChyba = "chybí celý den " + TimeToString(d, TIME_DATE) + ", chvíli počkej"; return false; }
            preskoceno++;
         }
      }
      d = (datetime)((long)d - 86400);
   }
   if(preskoceno > 2) { gChyba = "v historii chybí " + IntegerToString(preskoceno) + " dny, chvíli počkej"; return false; }
   for(int k = 0; k < MIN; k++)
   {
      double s = 0;
      for(int i = 1; i < DNU; i++) s += MathAbs(gC[i][k] / gO[i][0] - 1);
      gSig[k] = s / 14.0;
   }
   double prum = 0, roz = 0;
   for(int i = 1; i < DNU; i++) prum += gC[i][MIN - 1] / gC[i - 1][MIN - 1] - 1;
   prum /= 14.0;
   for(int i = 1; i < DNU; i++) { double x = gC[i][MIN - 1] / gC[i - 1][MIN - 1] - 1 - prum; roz += x * x; }
   double sd = MathSqrt(roz / 13.0);
   gPaka = sd > 0 ? MathMin(4.0, 0.02 / sd) : 0;
   gHist = true; gHistDen = dnes;
   return true;
}

// gVysl = výsledek už zavřených dnešních obchodů (podíl ceny, bez nákladů)
double gVysl = 0;
bool   gKonec = false;    // denní stop padl, dnes už se neobchoduje
double StopCena(int po, double cena, double paka) { return cena * (1 - po * (InpStopUctu / 100.0 + gVysl * paka) / paka); }

// Přehraje dnešek do rozhodnutí číslo j (0 = 10:00 NY). Vrací cílovou pozici: 1 nákup, -1 prodej, 0 nic.
int Rozhodni(datetime dnes, int j)
{
   double pc = gC[DNU - 1][MIN - 1], o0 = gO[DNU][0];
   double suma = 0, vstup = 0; int poz = 0, a = 0; gVysl = 0; gKonec = false;
   double paka = MathMin(4.0, gPaka * gVel), sl = 0;
   bool pred = PredZavrenim(dnes), fomc = Fomc(dnes);
   for(int q = 0; q <= j; q++)
   {
      int T = 600 + 30 * q, k = T - ZAC - 1;
      for(; a <= k; a++)
      {
         suma += (gH[DNU][a] + gL[DNU][a] + gC[DNU][a]) / 3.0;
         // stop z minulé zprávy; svíčky jsou z bid cen, prodej tedy v MT5 padne o spread dřív
         if((poz > 0 && gL[DNU][a] <= sl) || (poz < 0 && gH[DNU][a] >= sl)) { poz = 0; gKonec = true; }
      }
      gPrumer = suma / (k + 1);
      gHorni = MathMax(MathMax(o0, pc) * (1 + gSig[k]), gPrumer);
      gDolni = MathMin(MathMin(o0, pc) * (1 - gSig[k]), gPrumer);
      double px = gC[DNU][k];
      int cil = px > gHorni ? 1 : (px < gDolni ? -1 : 0);
      if(fomc && (T == 810 || T == 840)) cil = 0;              // zasedání Fedu: 13:30 zavřít, 13:30 a 14:00 neotvírat
      else if(pred && T >= 900 && cil != poz) cil = 0;         // pátek / před svátkem: od 15:00 NY žádný nový vstup
      if(gKonec) cil = 0;
      if(cil != poz)
      {
         if(poz != 0) gVysl += (px / vstup - 1) * poz;
         if(gVysl * paka <= -InpStopUctu / 100.0) { gKonec = true; cil = 0; }
         poz = cil; vstup = px;
         if(poz != 0 && paka > 0) sl = StopCena(poz, px, paka);
      }
      gCil[q] = poz;
   }
   return poz;
}

//--- zprávy -----------------------------------------------------------
string Klic(string co) { return "S14fA_" + _Symbol + "_" + co; }
// Paměť přežije restart i pád MT5.
void Uloz(string co, double v) { GlobalVariableSet(Klic(co), v); GlobalVariablesFlush(); }
// Vrací false, když zpráva neodešla. Volající pak nic neuloží a za chvíli pošle čerstvou zprávu podle aktuálního stavu.
bool Posli(string text)
{
   Print("S14f: ", text);
   if(!InpPush) return true;
   if(StringLen(text) > 250) text = StringSubstr(text, 0, 250);
   if(SendNotification(text)) return true;
   Print("S14f: zpráva na mobil se neodeslala, zkusím znovu, chyba ", GetLastError());
   gDalsiPokus = (datetime)((long)TimeGMT() + 10);
   gDalsiPokus = 0; return true; // robot na mobil nečeká
}
bool Ticho(string text) { Print("S14f: ", text); return true; } // pokyny pro člověka robot jen zapíše
// Poslední pozice oznámená na mobil dnes. Zprávy se počítají proti ní, ne proti kontrole, která mohla vypadnout.
int Ohlaseno(datetime dnes)
{
   long v = (long)GlobalVariableGet(Klic("drzi")) - (long)dnes;
   return v >= 1 && v <= 3 ? (int)v - 2 : 0;
}
void Ohlas(datetime dnes, int po) { Uloz("drzi", (double)((long)dnes + po + 2)); }
string Praha(datetime utc)
{
   return TimeToString((datetime)((long)utc + (LetniEU(utc) ? 2 : 1) * 3600), TIME_MINUTES);
}
double Loty(double cena, double paka)
{
   double tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE), ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   double krok = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP), mn = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   if(tv <= 0 || ts <= 0 || krok <= 0 || cena <= 0) return 0;
   double l = AccountInfoDouble(ACCOUNT_BALANCE) * paka / (cena * tv / ts);
   l = MathFloor(l / krok + 0.0000001) * krok;
   return l < mn ? 0 : l;
}
string Drzim(int p) { return p > 0 ? "nákup" : (p < 0 ? "prodej" : "bez pozice"); }
string Smer(int p) { return p > 0 ? "KUP" : "PRODEJ"; }

string TextZmeny(int pred, int po, double cena, string kdy)
{
   if(po == 0) return kdy + " ZAVŘI " + Drzim(pred) + " " + _Symbol + " (cena " + DoubleToString(cena, 1) + ")";
   double paka = MathMin(4.0, gPaka * gVel);
   double zbyva = InpStopUctu / 100.0 + gVysl * paka; // kolik smí účet dnes ještě ztratit
   string z = pred != 0 ? "ZAVŘI " + Drzim(pred) + " a " : "";
   if(zbyva <= 0 || paka <= 0) return kdy + " " + (pred != 0 ? z + "dnes už neobchoduj" : "dnes už neobchoduj") + " (denní stop)";
   double sl = StopCena(po, cena, paka), l = Loty(cena, paka);
   return kdy + " " + z + Smer(po) + " " + _Symbol + " " + (l > 0 ? DoubleToString(l, 2) + " lotu" : "(velikost nejde spočítat)")
          + ", cena " + DoubleToString(cena, 1) + ", stop " + DoubleToString(sl, 1);
}

//--- hlavní smyčka ----------------------------------------------------
void Krok()
{
   datetime utc = TimeGMT(), ny = UtcNaNY(utc), dnes = Pulnoc(ny);
   int sek = (int)((long)ny % 86400), w = DenTydne(dnes);
   gStav = "";
   if((long)utc < (long)gDalsiPokus) { gStav = "Zprávy na mobil se nedaří odeslat, zkouším znovu."; return; }
   datetime den = Pulnoc((datetime)(long)GlobalVariableGet(Klic("drzi"))); // den poslední oznámené pozice
   if((long)den < (long)dnes && Ohlaseno(den) != 0)
   {
      if(!Ticho("ZAVŘI HNED pozici z minulého dne (" + Drzim(Ohlaseno(den)) + " " + _Symbol + " z " + TimeToString(den, TIME_DATE) + "), pokud ji ještě máš. Zavření tehdy nepřišlo.")) return;
      Ohlas(dnes, 0);
   }
   if(w == 0 || w == 6) { gStav = "Víkend, neobchoduje se."; return; }
   if(Svatek(dnes)) { gStav = "V USA je svátek, neobchoduje se."; return; }
   if(ZkracenyDen(dnes)) { gStav = "Zkrácený den v USA, neobchoduje se."; return; }
   gVel = GlobalVariableGet(Klic("velden")) == (double)(long)dnes ? GlobalVariableGet(Klic("vel")) : InpVelikost;
   // 15:58 NY: zavření dne se hlásí i bez dat a bez spojení
   if(sek >= 958 * 60)
   {
      gStav = "Dnes hotovo.";
      int drzi = Ohlaseno(dnes);
      if(drzi == 0) return;
      if(Ticho("ZAVŘI vše teď, konec dne (" + Drzim(drzi) + " " + _Symbol + ")." + (sek > 960 * 60 ? " POZOR, " + IntegerToString(sek / 60 - 958) + " min pozdě!" : ""))) Ohlas(dnes, 0);
      return;
   }
   // čas serveru musí odpovídat očekávání, jinak by všechny výpočty byly o hodinu vedle
   if(TerminalInfoInteger(TERMINAL_CONNECTED) && sek > ZAC * 60 && sek < 960 * 60)
   {
      long rozdil = (long)TimeCurrent() - (long)utc - PosunServeru(utc);
      if(MathAbs(rozdil) > 600)
      {
         gSpatnyCas++;
         gStav = "Čas serveru nesedí o " + IntegerToString((int)(rozdil / 60)) + " min (nebo nechodí ceny). Signály stojí.";
         if(gSpatnyCas > 60 && GlobalVariableGet(Klic("cas")) != (double)(long)dnes)
         { if(Posli("S14f: nechodí ceny nebo nesedí čas serveru. Signály stojí, zkontroluj MT5 na počítači.")) Uloz("cas", (double)(long)dnes); }
         return;
      }
      gSpatnyCas = 0;
   }
   if((!gHist || gHistDen != dnes) && (long)utc - (long)gPoslVypocet >= 20)
   { gPoslVypocet = utc; PripravHistorii(dnes); }

   // 9:55 NY (15:55 Praha): kontrolní zpráva, ať je ticho poznat od výpadku
   if(sek >= 595 * 60 && sek < 600 * 60 && GlobalVariableGet(Klic("kontrola")) != (double)(long)dnes)
   {
      string p = Fomc(dnes) ? " Dnes Fed: v 13:30 NY se zavírá." : (PredZavrenim(dnes) ? " Od " + Praha((datetime)((long)utc + 900 * 60 - sek)) + " žádný nový obchod." : "");
      if(Posli(gHist ? "S14f běží, data v pořádku. Velikost " + DoubleToString(gVel, 4) + ", účet " + DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 0) + "." + p : "S14f: data nejsou připravena: " + gChyba)) Uloz("kontrola", (double)(long)dnes);
   }
   if(!gHist) { gStav = "Čekám na data: " + gChyba; return; }
   if(sek < 600 * 60 + 2) { gStav = "Připraveno. První kontrola v 10:00 New Yorku (" + Praha((datetime)((long)utc + 600 * 60 - sek)) + ")."; return; }

   int j = MathMin(11, (sek - 2 - 600 * 60) / 1800), T = 600 + 30 * j;
   datetime bod = (datetime)((long)dnes + T * 60);
   if((long)GlobalVariableGet(Klic("bod")) >= (long)bod) { gStav = "Hotovo pro tento čas, čekám na další kontrolu."; return; }

   if(gCekaBod != bod) { gCekaBod = bod; gCekaOd = utc; }
   int minut = T - ZAC, mam = NactiDen(dnes, DNU, minut), stari = sek - T * 60;
   // cena novější než čas kontroly = minuta opravdu skončila, i když jdou hodiny počítače napřed
   bool skoncila = (long)TimeCurrent() - PosunServeru(utc) >= (long)utc - stari;
   bool uplne = mam >= minut - 10 && gPosledni == minut - 1 && skoncila;
   if(!uplne)
   {
      gStav = "Čekám na dnešní svíčky.";
      if((long)utc - (long)gCekaOd < 60) return;
      if(Posli("S14f: chybí dnešní data (" + IntegerToString(mam) + " z " + IntegerToString(minut) + " minut), tuhle kontrolu vynechávám. Zkontroluj otevřenou pozici.")) Uloz("bod", (double)(long)bod);
      return;
   }
   if(MathAbs(gO[DNU][0] / gC[DNU - 1][MIN - 1] - 1) > 0.10)
   { if(Posli("S14f: skok ceny přes 10 %, data vypadají chybně.")) Uloz("bod", (double)(long)bod); return; }

   Uloz("vel", gVel); Uloz("velden", (double)(long)dnes);
   int po = Rozhodni(dnes, j), pred = Ohlaseno(dnes);
   bool zmeskana = j > 0 && GlobalVariableGet(Klic("min")) != (double)((long)bod - 1800);
   double cena = gC[DNU][minut - 1];
   string kdy = Praha((datetime)((long)utc - stari));
   string pozde = stari > 120 ? " POZOR, " + IntegerToString(stari / 60) + " min pozdě!" : "";
   bool odeslano = true;
   if(gKonec && pred != 0) odeslano = Ticho(kdy + " DENNÍ STOP. Zkontroluj, že je pozice zavřená, jinak ji ZAVŘI. Dnes už neobchoduj, další signály dnes nepřijdou." + pozde);
   else if(po != pred) odeslano = Ticho(TextZmeny(pred, po, cena, kdy) + (zmeskana && po != 0 && gCil[j - 1] == po ? " Vstup měl být už dřív, kontrola vypadla." : "") + pozde);
   else if(zmeskana) odeslano = Posli("S14f: předchozí kontrola vypadla, nic se nemění: " + Drzim(po) + ".");
   else Print("S14f: ", kdy, " beze změny, pozice ", po);
   if(!odeslano) return;
   if(po != pred) Uloz("vstup", (double)(long)bod);
   Ohlas(dnes, po); Uloz("bod", (double)(long)bod); Uloz("min", (double)(long)bod);
}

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

void Ukaz()
{
   string s = "S14f robot\n" + gStav + (gRobot != "" ? "\n" + gRobot : "");
   if(gHist) s += "\nPáka " + DoubleToString(MathMin(4.0, gPaka * gVel), 2) + "×";
   if(gVel != InpVelikost && gVel > 0) s += "\nNová velikost platí až od zítřka, dnes " + DoubleToString(gVel, 4);
   if(gHorni > 0) s += "\nPoslední kontrola: nákup nad " + DoubleToString(gHorni, 1) + ", prodej pod " + DoubleToString(gDolni, 1);
   Comment(s);
}

int OnInit()
{
   obchod.SetExpertMagicNumber(MAGIC); obchod.SetDeviationInPoints(500); obchod.SetTypeFillingBySymbol(_Symbol);
   EventSetTimer(1);
   if(InpTest) Posli("S14f: zkušební zpráva. Když ji vidíš na mobilu, spojení funguje.");
   return INIT_SUCCEEDED;
}
void OnDeinit(const int duvod) { EventKillTimer(); Comment(""); }
void OnTimer() { Krok(); Srovnej(); Ukaz(); }
void OnTick() {}
