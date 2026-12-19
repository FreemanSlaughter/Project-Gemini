// Enumerate every divisor of 17# and every invertible numerator up to reflection.
// H marks the origin. At H put a mod 17# and 0 modulo all the larger primes.
#include "base.h"
#include <map>
#include <set>
int main(){
  init();
  constexpr int M=510510;
  using Entry=pair<Candidate,int>;
  map<int,vector<Entry>> buckets;
  for(int a=0;a<=M/2;++a){
    int d=M/gcd(a,M);
    Cover r;
    for(int i=0;i<k;++i){
      int q=primes[i];
      r[i]=(H+M-(q<=17?a:0))%q;
      if(q>17)r[i]=H%q;
    }
    buckets[d].push_back({{r,score(r)},a});
  }
  vector<Entry> best;
  for(auto& [d,rows]:buckets){
    sort(rows.begin(),rows.end());
    cerr<<d<<' '<<rows.size()<<' '<<rows[0].second<<' '<<setprecision(11)<<rows[0].first.est.rank<<' '<<rows[0].first.est.len<<'\n';
    for(int i=0;i<min(16,int(rows.size()));++i)best.push_back(rows[i]);
  }
  for(auto& [b,a]:best){
    Candidate top=b;
    int delta=0;
    auto align=[&](int diff){
      auto r=b.r;
      for(int i=0;i<k;i++)r[i]=(r[i]+diff+1000*primes[i])%primes[i];
      Candidate cur{r,score(r)};
      if(cur<top){top=cur;delta=diff;}
    };
    for(int dx=-1400;dx<=1400;dx+=70)align(dx);
    int coarse=delta;
    for(int dx=coarse-65;dx<=coarse+65;dx+=5)align(dx);
    if(top.est.rank>0){
      cout<<M/gcd(a,M)<<' '<<a<<' '<<H+delta<<' ';
      write(cout,top);
    }
  }
}
