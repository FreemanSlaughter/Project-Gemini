// Explore centers congruent to a / (210*r) times 401#, with one more
// changed strike favored by a trapezoidal weight on the survivor offsets.
#include "base.h"
int main(){
  init();
  vector<Candidate> keep;
  for(int r : {11,13,17,19,23,29,31,37,41}){
    for(int a=1;a<105*r;++a)if(gcd(a,210*r)==1){
      auto base=make(a,210*r);
      keep.push_back({base,score(base)});
      constexpr int R=10800;
      vector<int> mult(2*R+1);
      for(int i=0;i<k;i++){
        int q=primes[i];
        for(int j=(base[i]+R-H)%q;j<=2*R;j+=q)++mult[j];
      }
      auto weight=[](int j){return min(4096,R-abs(j-R));};
      vector<int> available;
      for(int j=0;j<=2*R;j++)if(!mult[j])available.push_back(j);
      vector<array<int,3>> options;
      for(int i=4;i<k;i++){
        int q=primes[i];
        if(q==r)continue;
        int old=0;
        for(int j=(base[i]+R-H)%q;j<=2*R;j+=q)if(mult[j]==1)old+=weight(j);
        int hit[401]={};
        for(int j:available)hit[(j+H-R+1000*q)%q]+=weight(j);
        int best=max_element(hit,hit+q)-hit;
        options.push_back({old-hit[best],i,best});
      }
      sort(options.begin(),options.end());
      for(int h=0;h<10;h++){
        auto c=base;
        c[options[h][1]]=options[h][2];
        keep.push_back({c,score(c)});
      }
    }
  }
  reduce(keep,768);
  for(auto& b:keep){
    Candidate top=b;
    int offset=0;
    auto move=[&](int dx){
      auto r=b.r;
      for(int i=0;i<k;i++)r[i]=(r[i]+dx+primes[i]*1000)%primes[i];
      Candidate cur{r,score(r)};
      if(cur<top){top=cur;offset=dx;}
    };
    for(int dx=-1500;dx<=1500;dx+=75)move(dx);
    int best=offset;
    for(int dx=best-70;dx<=best+70;dx+=5)move(dx);
    cout<<H+offset<<" ";
    write(cout,top);
  }
}
