// Zjednodušený makléř pro test robota: účet, pozice, stop, odmítnuté příkazy. 1 lot US100 = 1 USD za bod.

enum{ACCOUNT_LOGIN=100,ACCOUNT_TRADE_MODE,ACCOUNT_TRADE_MODE_DEMO,ACCOUNT_EQUITY,ACCOUNT_MARGIN_FREE,TERMINAL_TRADE_ALLOWED,MQL_TRADE_ALLOWED,POSITION_SYMBOL,POSITION_MAGIC,POSITION_TYPE,POSITION_TYPE_BUY,POSITION_TYPE_SELL,POSITION_VOLUME,SYMBOL_VOLUME_MAX,SYMBOL_ASK,SYMBOL_BID,ORDER_TYPE_BUY,ORDER_TYPE_SELL,TRADE_RETCODE_DONE=10009,TRADE_RETCODE_PLACED=10008,TRADE_RETCODE_DONE_PARTIAL=10010};
typedef unsigned __int128 dummy128; typedef uint64_t ulong;
#define MathRound round
struct Poz{ll id,magic;int smer;double l,cena,sl;};static vector<Poz> P;static int VYB=0,ODMITNI=0,PRIKAZU=0,STOPU=0;static ll IDN=1,UCET=777,DEMO=1,ALGO=1;static double CENA=0,PAKAU=20;const double SP=1.45;
struct Obchod{datetime t;int smer;double l,cena,sl;};static vector<Obchod> OB;
inline double bid(){return CENA;}inline double ask(){return CENA+SP;}
inline double ekv(){double e=BAL;for(auto&p:P)e+=p.smer*p.l*((p.smer>0?bid():ask())-p.cena);return e;}
inline double ROBdbl(int k){if(k==ACCOUNT_EQUITY)return ekv();if(k==ACCOUNT_MARGIN_FREE){double m=0;for(auto&p:P)m+=p.l*p.cena/PAKAU;return ekv()-m;}return BAL;}
inline ll AccountInfoInteger(int k){return k==ACCOUNT_LOGIN?UCET:(DEMO?ACCOUNT_TRADE_MODE_DEMO:0);}
inline int MQLInfoInteger(int){return ALGO;}inline int PositionsTotal(){return P.size();}
inline ulong PositionGetTicket(int i){VYB=i;return P[i].id;}inline string PositionGetString(int){return _Symbol;}
inline ll PositionGetInteger(int k){return k==POSITION_MAGIC?P[VYB].magic:(P[VYB].smer>0?POSITION_TYPE_BUY:POSITION_TYPE_SELL);}
inline double PositionGetDouble(int){return P[VYB].l;}
inline bool OrderCalcMargin(int,string,double l,double c,double&m){m=l*c/PAKAU;return true;}
inline void zavriP(int i,double c){auto&p=P[i];BAL+=p.smer*p.l*(c-p.cena);P.erase(P.begin()+i);}
struct CTrade{int rc=0;double px=0;void SetExpertMagicNumber(ll){}void SetDeviationInPoints(int){}void SetTypeFillingBySymbol(string){}
 int ResultRetcode(){return rc;}double ResultPrice(){return px;}string ResultRetcodeDescription(){return "odmítnuto";}
 bool ne(){PRIKAZU++;if(ODMITNI>0){ODMITNI--;rc=10004;return true;}rc=TRADE_RETCODE_DONE;return false;}
 bool PositionClose(ulong t){if(ne())return false;for(int i=0;i<P.size();i++)if(P[i].id==(ll)t){px=P[i].smer>0?bid():ask();zavriP(i,px);return true;}return false;}
 bool dej(int s,double l,double sl){if(ne())return false;px=s>0?ask():bid();P.push_back({IDN++,140600,s,l,px,sl});OB.push_back({NOW,s,l,px,sl});return true;}
 bool Buy(double l,string,double,double sl,double,string){return dej(1,l,sl);}bool Sell(double l,string,double,double sl,double,string){return dej(-1,l,sl);}};
