// Výpadky Macu: kdo poslouchá zprávy doslova, musí po každé další kontrole držet to, co strategie.
#include "shim.h"
datetime NOW=0;double BAL=100000;vector<MqlRates>R;vector<pair<datetime,string>>MSG;int SRV=7200;
#include "ind.inc"
datetime D;int chyb=0;
void krok(ll s){datetime n=D+s,u=n+(LetniUSA(n+18000)?4:5)*3600;NOW=u;SRV=PosunServeru(u);Krok();}
void rano(){GV.clear();MSG.clear();gHist=false;gHistDen=0;gPoslVypocet=0;gNeposlano="";gCekaBod=0;HIDE=1LL<<60;PUSH=true;krok(595*60);}
void kontrola(int j){krok((600+30*j)*60+3);}
int drzim(){int p=0;for(auto&x:MSG){const string&s=x.second;auto ma=[&](const char*t){return s.find(t)!=string::npos;};
  if(ma("ZAVŘI")||ma("DENNÍ STOP")){if(!p&&!ma("DENNÍ STOP"))return 9;p=0;}
  int n=ma(" KUP ")?1:ma("PRODEJ ")?-1:0;if(n){if(p)return 9;p=n;}}return p;} // 9 = zdvojený obchod nebo zavření ničeho
void over(bool ok,const char*co){if(!ok){if(chyb++<5)printf("CHYBA %s %s\n",TimeToString(D,TIME_DATE).c_str(),co);}}
int main(){FILE*f=fopen("bars.bin","rb");double b[5];while(fread(b,8,5,f)==5){MqlRates r;r.time=(ll)b[0];r.time+=PosunServeru(r.time);r.open=b[1];r.high=b[2];r.low=b[3];r.close=b[4];R.push_back(r);}
 int dnu=0,stopy=0;
 for(D=Datum(2019,1,25);D<=Datum(2026,11,30);D+=86400){int w=DenTydne(D);if(w==0||w==6||Svatek(D)||ZkracenyDen(D))continue;
  InpVelikost=0.8564;rano();for(int j=0;j<12;j++)kontrola(j);if(!gHist||GlobalVariableGet(Klic("min"))!=(double)(D+930*60))continue;
  int c[12];memcpy(c,gCil,sizeof c);dnu++;stopy+=gKonec;over(drzim()==c[11],"bez výpadku");
  krok(958*60+3);over(drzim()==0,"konec dne");
  for(int m=0;m<12;m++){rano();for(int j=0;j<12;j++){if(j!=m)kontrola(j);if(j>m)over(drzim()==c[j],"zmeškaná kontrola");}
   krok(958*60+3);over(drzim()==0,"konec dne po výpadku");}
  // Mac spí 15:20–16:00 a svíčky nedorazí
  rano();for(int j=0;j<11;j++)kontrola(j);HIDE=NOW+SRV;krok(960*60+30);over(drzim()==0,"zavření bez dat");
  // Mac spí přes kontrolu 11:00, svíčky dorazí 5 s po probuzení
  rano();kontrola(0);kontrola(1);HIDE=NOW+SRV;krok(667*60);HIDE=1LL<<60;krok(667*60+5);over(drzim()==c[2],"probuzení");
  // mobil dvě minuty nedostupný
  rano();PUSH=false;kontrola(0);krok(601*60);PUSH=true;krok(602*60);over(drzim()==c[0],"opakované odeslání");
  // změna velikosti během dne
  for(double v:{0.8564,0.4282}){InpVelikost=v;rano();for(int j=0;j<12;j++){if(j==5)InpVelikost=1.2846-v;kontrola(j);if(v>0.5)over(drzim()==c[j],"změna velikosti");}krok(958*60+3);over(drzim()==0,"změna velikosti, konec");}
 }
 printf("výpadky: dnů %d, z toho se stopem %d, chyb %d\n",dnu,stopy,chyb);return chyb>0;}
