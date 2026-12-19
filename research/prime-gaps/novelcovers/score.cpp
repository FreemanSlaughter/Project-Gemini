#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;

// Rank covering classes only. No integer primality searches.
constexpr int N=3950,H=N/2, W=5100, MAXG=4800, MINC=321, MAXC=383, K=12;
constexpr int ps[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137};
using Pattern=array<int,size(ps)>;
struct Score {
  double raw=0,sel=0,eff=0;
  int count=0,cut=0;
};
struct Candidate {
  Pattern r;
  Score val;
  bool operator<(const Candidate& o) const {
    return val.eff!=o.val.eff?val.eff>o.val.eff:r<o.r;
  }
};
double pph=1, logP=0, sv=1;
int minimum=W;
int pass[W+1];
double weight[K+1][1400], passcut[MAXC+1][MAXC+1][3];
int cutoff[MAXC+1];
void init(const char* path){
  for(int q:ps){pph*=double(q)/(q-1);logP+=log(q);}
  for(int a=138;a<=7000;a++){
    bool ok=true;for(int q:ps)if(a%q==0)ok=false;
    if(ok)sv*=1-1./a;
  }
  double ln[K],avg=0;
  for(int j=0;j<K;j++){
    double m=976000+(j+.5)*(672720000-976000)/K;
    ln[j]=logP+log(m);
    double p=pph/ln[j];
    avg+=p/K;
    double w=p*p/K;
    for(int x=0;x<1400;x++){weight[j+1][x]=weight[j][x]+w;w*=1-p;}
  }
  int g; double merit;string line;
  ifstream f(path);if(!f){cerr<<"missing merits file\n";exit(1);}
  while(f>>g>>merit){
    getline(f,line);if(g>W)break;
    // Rounded catalogue values are treated conservatively.
    pass[g]=lower_bound(ln,ln+K,g/(merit+0.00005))-ln;
    if(pass[g])minimum=min(minimum,g);
  }
  if(minimum<3300||minimum>3900){cerr<<"unexpected gap range\n";exit(1);}
  double t=(sv-avg)/(1-avg);
  for(int c=MINC;c<=MAXC;c++){
    cutoff[c]=round(179+(c-350)*sv);
    for(int b=0;b<=2;b++)for(int u=0;u<=c-b;u++){
      double mu=b+u*t+(c-u-b)*sv;
      double var=u*t*(1-t)+(c-u-b)*sv*(1-sv);
      passcut[c][u][b]=.5*erfc((mu-cutoff[c]-.5)/sqrt(2*var));
    }
  }
  cerr<<"sieve fraction "<<sv<<" minimum gap "<<minimum<<'\n';
}
Score score(const Pattern& r, int limit=MAXG) {
  int8_t composite[2*W+1]={};
  for(int i=0;i<(int)size(ps);i++)
    for(int j=(r[i]+W-H)%ps[i];j<=2*W;j+=ps[i])composite[j]=1;
  int y[2*W+1],n=0;
  for(int i=0;i<=2*W;i++)if(!composite[i])y[n++]=i-W;
  int mid=lower_bound(y,y+n,0)-y;
  int left=lower_bound(y,y+n,-H)-y;
  int right=lower_bound(y,y+n,H)-y;
  int c=right-left;
  if(c<MINC||c>MAXC||n>=1400)return {};
  double raw=0,sel=0;
  int j=mid,k=mid;
  for(int i=lower_bound(y,y+mid,-limit)-y;i<mid;i++){
    while(j<n&&y[j]-y[i]<minimum)j++;
    while(k<n&&y[k]-y[i]<=limit)k++;
    int il=max(i+1,left),ib=i>=left;
    for(int z=j;z<k;z++){
      double w=weight[pass[y[z]-y[i]]][z-i-1];
      raw+=w;
      sel+=w*passcut[c][min(z,right)-il][ib+(z<right)];
    }
  }
  // Match approximately equal primality-screening cost across classes.
  double tail=.5*erfc((c*sv-cutoff[c]-.5)/sqrt(2*c*sv*(1-sv)));
  return {raw,sel,sel/(.5*c/350.+.5*tail/.027),c,cutoff[c]};
}
Pattern seed(int a,int d=30){
  Pattern r;
  for(int i=0;i<(int)size(ps);i++)r[i]=(H-(d%ps[i]==0?a:0))%ps[i];
  return r;
}
void emit(ostream &f,const Candidate &a){
  auto &v=a.val;
  f<<setprecision(12)<<v.eff<<' '<<v.raw<<' '<<v.sel<<' '<<v.cut<<' '<<v.count;
  for(int x:a.r)f<<' '<<x;f<<'\n';
}
void prune(vector<Candidate> &v,int maximum) {
  sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end(),[](auto&a,auto&b){return a.r==b.r;}),v.end());
  if((int)v.size()>maximum)v.resize(maximum);
}
int main(int argc,char**argv){
  if(argc<2)return 1;
  init(argv[1]);ofstream mainfile("ranked.txt");
  vector<Candidate> best;
  for(int d:{30,42}){
    for(int a=1;a<=d/2;a++)if(gcd(a,d)==1){
      auto orig=seed(a,d);
      vector<Candidate> one,two;
      for(int i=4;i<32;i++)for(int t=1;t<ps[i];t++){
        auto r=orig;r[i]=(H-t)%ps[i];
        one.push_back({r,score(r)});
      }
      prune(one,180);
      for(auto &cand:one)emit(mainfile,cand);
      for(int u=0;u<60;u++)for(int v=u+1;v<180;v++){
        Pattern r=one[u].r;bool overlap=false;
        for(int i=4;i<32;i++)if(one[v].r[i]!=orig[i]){
          if(r[i]!=orig[i])overlap=true;
          r[i]=one[v].r[i];
        }
        if(overlap)continue;
        two.push_back({r,score(r)});
      }
      prune(two,120);
      for(auto &cand:two)emit(mainfile,cand);
      mainfile.flush();
      cerr<<d<<"/"<<a<<" single "<<one[0].val.sel<<" double "<<two[0].val.sel<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
    }
  }
  return 0;
}
