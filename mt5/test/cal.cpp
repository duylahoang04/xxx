#include "shim.h"
datetime NOW=0;double BAL=200000;vector<MqlRates>R;vector<pair<datetime,string>>MSG;int SRV=7200;
#include "ind.inc"
int main(){for(int y=2026;y<=2028;y++){printf("%d svatky:",y);for(datetime d=Datum(y,1,1);d<Datum(y+1,1,1);d+=86400)if(Svatek(d))printf(" %s",TimeToString(d,TIME_DATE).c_str()+5);printf(" | zkracene:");for(datetime d=Datum(y,1,1);d<Datum(y+1,1,1);d+=86400)if(ZkracenyDen(d))printf(" %s",TimeToString(d,TIME_DATE).c_str()+5);puts("");}
FILE*g=fopen("dst.csv","w");for(datetime u=Datum(2026,1,1);u<Datum(2029,1,1);u+=3600)fprintf(g,"%lld,%d,%d\n",u,(int)LetniUSA(u),(int)LetniEU(u));fclose(g);
FILE*f=fopen("bars.bin","rb");double b[5];while(fread(b,8,5,f)==5){MqlRates r;ll t=(ll)b[0]; if(t<Datum(2025,12,1))continue; ll ny=t-(LetniUSA(t)?4:5)*3600+364LL*86400; t=ny+(LetniUSA(ny+18000)?4:5)*3600; r.time=t+PosunServeru(t);r.open=b[1];r.high=b[2];r.low=b[3];r.close=b[4];R.push_back(r);}
int nz=0;for(datetime d=Datum(2027,1,4);d<Datum(2027,11,20);d+=86400)if(Fomc(d)){NOW=d+86400;bool h=PripravHistorii(d);int m=NactiDen(d,DNU,360);if(h&&m>300){Rozhodni(d,11);printf("%s:",TimeToString(d,TIME_DATE).c_str());for(int q=0;q<12;q++)printf(" %d",gCil[q]);puts("");}else printf("%s data %d %s\n",TimeToString(d,TIME_DATE).c_str(),m,gChyba.c_str());}}
