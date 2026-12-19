#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int N=5900,H=N/2,W=6080,K=6,words=2*W/64;
constexpr int primes[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137};
constexpr int k=size(primes);
using Cover=array<int,k>;
using Mask=array<uint64_t,words>;
vector<Mask> masks[k];
double invphi=1,logP=0,survival=1;
struct Model {
  int threshold;
  double p,fn[4096];
  double retained[2][701][701];
  void prepare(double m) {
    double ln=logP+log(m);
    threshold=floor(42.541*ln)+1;
    p=invphi/ln;
    fn[0]=1;
    for(int i=1;i<4096;i++)fn[i]=fn[i-1]*(1-p);
    double tilt=-log(1-p/survival);
    for(int c=490;c<=700;c++)for(int u=0;u<=c;u++)for(int b=0;b<=1;b++){
      double var=.193*c;
      double shift=(tilt*u-b/survival)*sqrt(var)/c;
      retained[b][c][u]=.5*erfc((2.10-shift)/sqrt(2.));
    }
  }
} model[K];
void init(){
  for(int i=0;i<k;i++){
    int q=primes[i];invphi*=q/(q-1.);logP+=log(q);
    masks[i].resize(q);
    for(int j=0;j<2*W;j++)masks[i][(j-W+H+q*4096)%q][j/64]|=1ULL<<(j%64);
  }
  for(int q=138;q<=7000;q++){
    bool prime=true;for(int p:primes)if(q%p==0)prime=false;
    if(prime)survival*=1-1./q;
  }
  for(int i=0;i<K;i++)model[i].prepare(15000000+(i+.5)*(711320000-15000000)/K);
}
struct Result {
  double rank=0,total=0,sel=0;
  int len=0;
};
struct Candidate {
  Cover r;
  Result est;
  bool operator<(const Candidate&o)const{
    if(est.rank!=o.est.rank)return est.rank>o.est.rank;
    return r<o.r;
  }
};
Result score(const Cover &r) {
  Mask comp={};
  for(int i=0;i<k;i++){
    auto &m=masks[i][r[i]];
    for(int j=0;j<words;j++)comp[j]|=m[j];
  }
  int n=0;short y[2*W],before[2*W+1];
  for(int j=0;j<words;j++){
    before[j]=n;
    auto mask=~comp[j];while(mask){
      y[n++]=j*64+__builtin_ctzll(mask);mask&=mask-1;
    }
  }
  if(n>=4096)return {};
  auto cnt=[&](int x){return int(before[x/64])+__builtin_popcountll((~comp[x/64])&((1ULL<<(x%64))-1));};
  int mid=cnt(W),left=cnt(W-H),right=cnt(W+H),c=right-left;
  if(c<490||c>700)return {};
  double total=0,sel=0;
  for(auto &d:model){
    int g=d.threshold,lo=cnt(W-g+1);
    double tail=d.fn[mid-lo];
    double p=tail,s=tail*d.retained[0][c][mid-left];
    for(int i=lo;i<mid;i++){
      int j=cnt(y[i]+g);
      int u=min(j,right)-max(i+1,left);
      double w=d.fn[j-i-1]*d.p;
      p+=w;s+=w*d.retained[i>=left][c][u];
    }
    total+=p;sel+=s;
  }
  return {sel/(.5+.5*c/566.)/K,total/K,sel/K,c};
}
Cover make(int a,int d){
  Cover r;for(int i=0;i<k;i++){int q=primes[i];r[i]=(H+q*8192-(d%q?0:a))%q;}return r;
}
void reduce(vector<Candidate>&v,int limit){
  sort(v.begin(),v.end());
  v.erase(unique(v.begin(),v.end(),[](auto&a,auto&b){return a.r==b.r;}),v.end());
  if((int)v.size()>limit)v.resize(limit);
}
void write(ostream& f,const Candidate &a){
  auto &v=a.est;
  f<<setprecision(11)<<v.rank<<' '<<v.total<<' '<<v.sel<<' '<<v.len;
  for(auto x:a.r)f<<' '<<x;
  f<<'\n';
}
void single(){
  ofstream out("base.txt");
  vector<Candidate> base;
  for(int d:{2,6,10,14,30,42,66,70,78,102,114,130,210,330,390,510,570,690,870,2310,2730,3570,3990,4290,4830,5610,6090,30030}){
    vector<Candidate> v;
    for(int a=1;a<=d/2;a++)if(gcd(a,d)==1){
      auto r=make(a,d);v.push_back({r,score(r)});
    }
    reduce(v,20);
    for(auto &a:v){base.push_back(a);write(out,a);}
    cerr<<d<<" total "<<v[0].est.total<<" selected "<<v[0].est.sel<<" count "<<v[0].est.len<<'\n';
  }
  reduce(base,48);
  ofstream mods("perturb.txt");
  for(auto &b:base){
    vector<Candidate> next;
    for(int i=3;i<32;i++)for(int a=0;a<primes[i];a++)if(a!=b.r[i]){
      auto r=b.r;r[i]=a;next.push_back({r,score(r)});
    }
    reduce(next,96);
    for(auto &a:next)write(mods,a);
  }
  cerr<<"CPU seconds "<<double(clock())/CLOCKS_PER_SEC<<'\n';
}
int main(){init();single();return 0;}
