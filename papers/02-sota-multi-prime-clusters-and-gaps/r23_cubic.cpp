// C++17. Compile with assertions enabled. Inputs are fixed.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
#include <numeric>
#include <cstdint>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
constexpr int T[]={0,4,10,12,24,34,36,40,42,46,52,60,64,66,76,82,84,90,96,102,106,112,120,124,130,132,136,144,150,154,162,172,174,180,186,192,196,202,210,214,216,220,232,234,244,246,250,264,274,276,280,286,294,300,304,306,312,316,322,330,340,342,346,354,364,370,372,376,382,384,396,400,406,414,420,426,430,432,442,444,454,456,460,466,472,474,480,484,486};
constexpr int cap=17251*17251,lim=16384;
int small[lim],sgn[1024][1024],v[lim];
int leg(int a,int q){
 long long x=a,w=1;
 for(int b=(q-1)/2;b;b/=2,x=x*x%q)if(b%2)w=w*x%q;
 return w==1?1:w==0?0:-1;
}
int main(){
 assert(size(T)==89&&T[0]==0&&T[88]==486);
 for(int i=1;i<89;i++)assert(T[i-1]<T[i]);
 v[1]=1;
 for(int p=2;p<lim;p++)if(!small[p]){
  for(int j=p;j<lim;j+=p)small[j]=p;
  if(p<=47){
   bool occupied[50]={};
   for(int t:T)occupied[t%p]=true;
   assert(count(occupied,occupied+p,false)>0);
  }
  if(p>2&&p<1024)for(int i=0;i<p;i++)sgn[p][i]=leg(i,p);
 }
 vector<uint8_t> composite(cap/4+1);
 for(int j=3;j*j<=cap;j+=2){
  int n=j*j/4;
  for(;n<=cap/4;n+=j)composite[n]=1;
 }
 // Every 4n+1 composite is struck by some odd j <= sqrt(4n+1).
 int done=0,maxa=0,worst=0,miss=0,slow=0;
 for(int i=547/4+1;i<=cap/4;i++)if(!composite[i]){
  const int q=4*i+1;
  v[2]=q%8==1?1:-1;
  int signs=0;
  // Short blocks, with reciprocity at odd primes and complete multiplicativity.
  for(int j=3;j<lim;j++){
   if(j==1024)slow++;
   int p=small[j];
   v[j]=(p==j?(p<1024?sgn[p][q%p]:leg(q%p,p)):v[p]*v[j/p]);
   if(j<487)continue;
   int a=j-486;
   int x=0; for(int t:T)x+=v[t+a];
   if(x>=11)signs|=1;
   if(x<=-11)signs|=2;
   // A zero can cost one count, but +/-11 still gives >=50 of that sign.
   if(signs==3){
    if(a>maxa)maxa=a,worst=q;
    break;
   }
  }
  if(signs!=3){
   printf("miss %d %d\n",q,signs);
   miss++;
  }
  done++;
 }
 printf("end %d done %d maxa %d q %d miss %d slow %d\n",cap,done,maxa,worst,miss,slow);
 assert(!miss);
}
