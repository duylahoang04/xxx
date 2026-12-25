#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
using namespace std; typedef long long ll; typedef ll datetime;
#define long ll
struct MqlDateTime{int year,mon,day,hour,min,sec,day_of_week,day_of_year;};
struct MqlRates{datetime time;double open,high,low,close;};
template<class T>void ZeroMemory(T&t){memset(&t,0,sizeof t);}
inline ll civ(int y,int m,int d){y-=m<=2;ll e=y/400;int o=y-e*400,a=(153*(m+(m>2?-3:9))+2)/5+d-1;return e*146097+o*365+o/4-o/100+a-719468;}
inline datetime StructToTime(MqlDateTime&t){return civ(t.year,t.mon,t.day)*86400+t.hour*3600+t.min*60+t.sec;}
inline void TimeToStruct(datetime x,MqlDateTime&t){ll z=x/86400;t.day_of_week=(z+4)%7;ll s=x%86400;t.hour=s/3600;t.min=s%3600/60;t.sec=s%60;z+=719468;ll e=z/146097;int o=z-e*146097,y=(o-o/1460+o/36524-o/146096)/365;int dy=o-(365*y+y/4-y/100),mp=(5*dy+2)/153;t.day=dy-(153*mp+2)/5+1;t.mon=mp<10?mp+3:mp-9;t.year=y+e*400+(t.mon<=2);}
static ll HIDE=1LL<<60;
enum{TIME_DATE,TIME_MINUTES,PERIOD_M1,SYMBOL_TRADE_TICK_VALUE,SYMBOL_TRADE_TICK_SIZE,SYMBOL_VOLUME_STEP,SYMBOL_VOLUME_MIN,ACCOUNT_BALANCE,TERMINAL_CONNECTED,INIT_SUCCEEDED};
inline string TimeToString(datetime x,int f){MqlDateTime t;TimeToStruct(x,t);char b[32];if(f==TIME_DATE)sprintf(b,"%04d.%02d.%02d",t.year,t.mon,t.day);else sprintf(b,"%02d:%02d",t.hour,t.min);return b;}
inline int StringFind(string a,string b){auto p=a.find(b);return p==string::npos?-1:(int)p;}
inline int StringLen(string a){return a.size();} inline string StringSubstr(string a,int i,int n){return a.substr(i,n);}
inline string IntegerToString(ll x){return to_string(x);} inline string DoubleToString(double x,int d){char b[64];sprintf(b,"%.*f",d,x);return b;}
#define MathAbs(x) fabs((double)(x))
#define MathSqrt sqrt
#define MathFloor floor
template<class A,class B>auto MathMax(A a,B b)->decltype(a+b){return a>b?a:b;} template<class A,class B>auto MathMin(A a,B b)->decltype(a+b){return a<b?a:b;}
extern datetime NOW; extern double BAL; extern vector<MqlRates> R; extern vector<pair<datetime,string>> MSG; extern int SRV; 
string _Symbol="US100.cash"; map<string,double> GV;
inline double GlobalVariableGet(string k){return GV.count(k)?GV[k]:0;} inline void GlobalVariableSet(string k,double v){GV[k]=v;}
static int HODINY=0; /* o kolik s jdou hodiny PC napřed */ inline void GlobalVariablesFlush(){} inline datetime TimeGMT(){return NOW;} inline datetime TimeCurrent(){return NOW-HODINY+SRV;}
inline int GetLastError(){return 0;} inline void Comment(string){} inline void EventSetTimer(int){} inline void EventKillTimer(){}
template<class...A>void Print(A...){} static bool PUSH=true; inline bool SendNotification(string s){if(!PUSH)return false;MSG.push_back({NOW,s});return true;}
inline double SymbolInfoDouble(string,int k){return k==SYMBOL_TRADE_TICK_VALUE?0.01:k==SYMBOL_TRADE_TICK_SIZE?0.01:0.01;}
inline double AccountInfoDouble(int){return BAL;} inline int TerminalInfoInteger(int){return 1;}
inline int CopyRates(string,int,datetime a,datetime b,vector<MqlRates>&o){o.clear();datetime sn=NOW-HODINY+SRV;
 auto i=lower_bound(R.begin(),R.end(),a,[](const MqlRates&r,datetime t){return r.time<t;});for(;i!=R.end()&&i->time<=b&&i->time<=sn&&i->time<HIDE;++i)o.push_back(*i);return o.size();}
#define input static
