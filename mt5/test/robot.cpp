// Robot na minutových datech 2019–2026: drží vždy to, co strategie, a poruchy ho nesmí rozbít.
#include <cstdint>
#include "shim.h"
datetime NOW=0;double BAL=100000;vector<MqlRates>R;vector<pair<datetime,string>>MSG;int SRV=7200;
#include "makler.h"
inline double robSym(string,int k){return k==SYMBOL_ASK?ask():k==SYMBOL_BID?bid():k==SYMBOL_VOLUME_MAX?1000:0.01;}
#define AccountInfoDouble ROBdbl
#define SymbolInfoDouble robSym
#include "rob.inc"
datetime D;int chyb=0;
void over(bool ok,const char*co){if(!ok&&chyb++<12)printf("CHYBA %s %s\n",TimeToString(D,TIME_DATE).c_str(),co);}
const MqlRates*svicka(datetime s){auto i=lower_bound(R.begin(),R.end(),s,[](const MqlRates&r,datetime t){return r.time<t;});return i!=R.end()&&i->time==s?&*i:nullptr;}
void restart(){gHist=false;gHistDen=0;gPoslVypocet=0;gDalsiPokus=0;gCekaBod=0;gCekaOd=0;gSpatnyCas=0;gKonec=false;gVel=0;gDalsiPrikaz=0;gPoslChyba=0;memset(gCil,0,sizeof gCil);}
void cas(ll s){datetime n=D+s,u=n+(LetniUSA(n+18000)?4:5)*3600;NOW=u;SRV=PosunServeru(u);}
void tik(){Krok();Srovnej();}
// minuta po minutě: otevření (robot běží 3., 5. a 7. s), pak stopy podle svíčky
void minuta(int m,bool bezi=true){cas(m*60);auto*b=svicka(NOW+SRV);if(b)CENA=b->open;
 if(bezi)for(int s:{3,5,7,20}){cas(m*60+s);tik();}
 if(b){for(int i=P.size()-1;i>=0;i--){auto p=P[i];if(p.smer>0?b->low<=p.sl:b->high+SP>=p.sl){zavriP(i,p.smer>0?min(p.sl,b->open):max(p.sl,b->open+SP));STOPU++;}}CENA=b->close;}}
int drzi(){return P.empty()?0:P[0].smer;}
void cisty(){GV.clear();P.clear();MSG.clear();OB.clear();BAL=100000;PRIKAZU=STOPU=0;ODMITNI=0;PUSH=true;UCET=777;DEMO=ALGO=1;PAKAU=20;HIDE=1LL<<60;restart();}
bool obchodni(datetime d){int w=DenTydne(d);return w&&w!=6&&!Svatek(d)&&!ZkracenyDen(d);}
int main(){FILE*f=fopen("bars.bin","rb");double b[5];while(fread(b,8,5,f)==5){MqlRates r;r.time=(ll)b[0];r.time+=PosunServeru(r.time);r.open=b[1];r.high=b[2];r.low=b[3];r.close=b[4];R.push_back(r);}
 InpUcet=777;gNutnyVcerejsek=false;int dnu=0,ob=0,st=0,shoda=0;double nej=0;FILE*o=fopen("robot.csv","w");vector<datetime> SD;
 // 1) celá historie, každý den čistý účet 100 000
 for(D=Datum(2019,1,25);D<=Datum(2026,11,30);D+=86400){if(!obchodni(D))continue;cisty();bool st0=false;
  for(int m=594;m<960;m++){minuta(m);over(P.size()<=1,"víc pozic");if(!P.empty())over(P[0].sl>0,"bez stopu");
   if(m>=600&&m<958&&(m-600)%30==0&&gHist&&!STOPU&&!CtiU("denstop"))over(drzi()==Ohlaseno(D),"pozice nesedí se signálem");}
  over(P.empty(),"pozice přes noc");if(!gHist||GlobalVariableGet(Klic("min"))!=(double)(D+930*60))continue;
  dnu++;ob+=OB.size();st+=STOPU;if(STOPU)SD.push_back(D);nej=min(nej,BAL/1000-100);fprintf(o,"%s,%.5f,%d,%d\n",TimeToString(D,TIME_DATE).c_str(),BAL/100000-1,(int)OB.size(),STOPU);}
 fclose(o);printf("historie: dnů %d, obchodů %d, stopů %d, nejhorší den %.2f %%, chyb %d\n",dnu,ob,st,nej,chyb);
 // 2) poruchy, na 250 dnech
 int p0=chyb,n=0;
 for(D=Datum(2025,11,1);D<=Datum(2026,11,13);D+=86400){if(!obchodni(D))continue;n++;
  auto den=[&](auto pred,const char*co,bool presne){cisty();for(int m=594;m<960;m++){pred(m);minuta(m);over(P.size()<=1,co);}over(P.empty(),co);};
  cisty();for(int m=594;m<960;m++)minuta(m);if(!gHist)continue;auto vzor=OB;double bal=BAL;
  auto stejne=[&](const char*co){bool ok=OB.size()==vzor.size();for(size_t i=0;ok&&i<OB.size();i++)ok=OB[i].smer==vzor[i].smer&&llabs(OB[i].t-vzor[i].t)<400;over(ok,co);};
  den([&](int m){if(m%30==0)restart();},"restart u každé kontroly",1);stejne("restart u každé kontroly");
  den([&](int m){PUSH=false;},"mobil nedostupný",1);stejne("mobil nedostupný");
  den([&](int m){if(m%30==0)ODMITNI=3;},"odmítnuté příkazy",1);stejne("odmítnuté příkazy");
  den([&](int m){UCET=778;},"cizí účet",0);over(PRIKAZU==0,"cizí účet: poslal příkaz");
  den([&](int m){DEMO=0;},"ostrý účet",0);over(PRIKAZU==0,"ostrý účet: poslal příkaz");
  den([&](int m){ALGO=0;},"Algo vypnuté",0);over(PRIKAZU==0,"Algo vypnuté: poslal příkaz");
  // počítač spí 6 minut přes kontrolu: starý vstup se už neotevře
  cisty();for(int m=594;m<960;m++)minuta(m,!(m>=600&&m<607));over(P.empty(),"spánek");for(auto&x:OB)over((x.t%1800)<320,"pozdní vstup");
  // počítač spí od 15:31 NY do dalšího rána: pozice se zavře hned po probuzení
  cisty();for(int m=594;m<960;m++)minuta(m,m<931);{auto d0=D;do D+=86400;while(!obchodni(D));restart();for(int m=570;m<573;m++)minuta(m);over(P.empty(),"po noci nezavřel");D=d0;}
  // ruční zavření uživatelem: dnes už nic neotevře
  cisty();{int k=-1;for(int m=594;m<960;m++){minuta(m);if(k<0&&!P.empty()){zavriP(0,CENA);k=OB.size();}}if(k>0)over((int)OB.size()==k,"po ručním zavření otevřel");}
  // ruční obchod uživatele robot nechá být
  cisty();P.push_back({999,0,1,.01,20000,0});for(int m=594;m<960;m++)minuta(m);over(P.size()==1&&P[0].id==999,"sáhl na ruční obchod");
  // malá marže: menší lot, ne chyba
  cisty();PAKAU=1;for(int m=594;m<960;m++)minuta(m);for(auto&x:OB)over(x.l*x.cena<=BAL*1.02,"marže");
  // limity účtu
  for(auto q:vector<pair<const char*,double>>{{"tydstart",104500},{"start",107000},{"vrchol",116000}}){cisty();cas(594*60);Limity(D);UlozU(q.first,q.second);for(int m=594;m<960;m++)minuta(m);over(OB.empty(),q.first);}
 }
 printf("poruchy: dnů %d, chyb %d\n",n,chyb-p0);return chyb>0;}
