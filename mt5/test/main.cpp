#include "shim.h"
datetime NOW=0;double BAL=200000;vector<MqlRates>R;vector<pair<datetime,string>>MSG;int SRV=7200;
#include "ind.inc"
int main(int c,char**v){FILE*f=fopen("bars.bin","rb");double b[5];while(fread(b,8,5,f)==5){MqlRates r;r.time=(ll)b[0];r.time+=PosunServeru(r.time);r.open=b[1];r.high=b[2];r.low=b[3];r.close=b[4];R.push_back(r);}
 FILE*o=fopen("out.csv","w"),*m=fopen("msg.txt","w");gNutnyVcerejsek=false;OnInit();
 for(datetime d=Datum(2019,1,1);d<=Datum(2026,11,30);d+=86400){int w=DenTydne(d);if(w==0||w==6)continue;
  bool any=false;auto step=[&](datetime ny){datetime u=ny+(LetniUSA(ny+18000)?4:5)*3600;NOW=u;SRV=PosunServeru(u);Krok();};
  gHist=false;gHistDen=0;step(d+594*60);step(d+596*60);
  for(int j=0;j<12;j++){step(d+(600+30*j)*60+1);step(d+(600+30*j)*60+3);step(d+(600+30*j)*60+70);}
  step(d+958*60+3);step(d+970*60);
  if(gHist&&gHistDen==d&&!Svatek(d)&&!ZkracenyDen(d)&&GlobalVariableGet(Klic("min"))==(double)(d+930*60)){fprintf(o,"%s,%.8f",TimeToString(d,TIME_DATE).c_str(),gPaka);for(int q=0;q<12;q++)fprintf(o,",%d",gCil[q]);fprintf(o,"\n");}
  for(auto&x:MSG)fprintf(m,"%s %s | %s\n",TimeToString(x.first,TIME_DATE).c_str(),TimeToString(x.first,TIME_MINUTES).c_str(),x.second.c_str());MSG.clear();}
}
