#include <bits/stdc++.h>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using B=__uint128_t;
int pc(B x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int main(){
 int t[97];for(int&j:t)assert(scanf("%d",&j)==1);
 constexpr int n=97,K=42000;
 int low=1e9,worst=0,count=0;
 for(int p=659;p<=K;p+=2){
  bool ok=true;for(int j=3;j*j<=p;j+=2)if(p%j==0)ok=false;
  if(!ok)continue;
  vector<int> c(p,-1);
  c[0]=0;for(int j=1;j<p;j++)c[j*j%p]=1;
  vector<B> bit(p),mask(p);vector<int>b(p);
  int v0=97,v1=97;
  for(int a=0;a<p;a++){
   B y=0,m=0;
   for(int j:t){
    int z=c[(a+j)%p];
    y=2*y+(z<0);m=2*m+(z!=0);
   }
   mask[a]=m;bit[a]=y;
   b[a]=98-pc(m);
   int s=pc(m)-2*pc(y);
   v0=min(v0,n+b[a]-s);v1=min(v1,n+b[a]+s);
  }
  int v=max(v0,v1),M=0;
  for(int i=0;i<p;i++){
   int d=n;
   for(int j=0;j<p;j++){
    B m=mask[i]&mask[j];
    int x=pc(m)-2*pc((bit[i]^bit[j])&m);
    d=min(d,n+b[j]+x);
    if((n-d)*p>v*v+n*d+2*n)break;
   }
   M=max(M,d);
  }
  int margin=(n-M)*p-v*v-n*M-2*n;
  if(margin<low)low=margin,worst=p;
  count++;
  if(margin<=0)printf("miss %d %d %d %d\n",p,M,v,margin);
 }
 printf("nprimes %d margin %d p %d\n",count,low,worst);
}
