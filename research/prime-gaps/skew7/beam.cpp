// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Beam search by the marginal loss from one more candidate prime.
#include "base.h"
#include <set>
#include <string>
constexpr int gap=15000,width=13400,S=2*gap;
constexpr double target=42.540184521014;
int cnt[S+1], prefix[S+1];
double mass[S], prob[S+1], p;
struct State {
  Cover residue;
  double raw;
  bool operator<(const State &b)const{
    return raw==b.raw ? residue<b.residue : raw>b.raw;
  }
};
int mod(int a,int q){return ((a%q)+q)%q;}
void load(const Cover &a){
 fill_n(cnt,S,0);
 for(int i=0;i<k;i++)for(int x=(gap+a[i])%primes[i];x<S;x+=primes[i])cnt[x]++;
 for(int x=0;x<S;x++)prefix[x+1]=prefix[x]+!cnt[x];
}
double value(){
 double v=prob[prefix[gap]-prefix[1]];
 for(int x=1;x<gap;x++)if(!cnt[x])v+=p*prob[prefix[x+gap]-prefix[x+1]];
 return v;
}
void weights(){
 // For each j, sum over possible primes i on the other side within gap.
 double v=0;
 for(int j=S-1;j>=gap;j--){
   int x=j-gap+1;
   if(x<gap && !cnt[x])v+=p*prob[prefix[x+gap]-prefix[x+1]];
   mass[j]=v*p;
 }
 v=0;
 for(int j=0;j<gap;j++){
   int x=j+gap-1;
   if(x>=gap && !cnt[x])v+=p*prob[prefix[x]-prefix[x+1-gap]];
   mass[j]=v*p;
 }
}
void expand(const State &s,vector<State> &next){
 auto r=s.residue;
 load(r);weights();
 vector<pair<double,pair<int,int>>> bids;
 vector<int> free;
 for(int x=0;x<S;x++)if(!cnt[x])free.push_back(x);
 for(int i=0;i<k;i++){
   double loss=0,gain[359]={};
   int q=primes[i];
   for(int x=(gap+r[i])%q;x<S;x+=q)if(cnt[x]==1)loss+=mass[x];
   for(int x:free)gain[x%q]+=mass[x];
   for(int t=0;t<q;t++)if(t!=r[i]){
     double v=gain[(gap+t)%q]/(1-p)-loss;
     bids.push_back({-v,{i,t}});
   }
 }
 int limit=16;
 partial_sort(bids.begin(),bids.begin()+limit,bids.end());
 for(int h=0;h<limit;h++){
    auto [i,t]=bids[h].second;
    auto a=r; a[i]=t;
    load(a);
    next.push_back({a,value()});
 }
}
void trim(vector<State>&v,int m){
 sort(v.begin(),v.end());
 v.erase(unique(v.begin(),v.end(),[](auto&a,auto&b){return a.residue==b.residue;}),v.end());
 if(int(v.size())>m)v.resize(m);
}
// Toggle individual survivors and compare each recomputed change with its
// predicted marginal effect. This check is separate from the beam search.
void check(){
 int added=0,removed=0;
 for(int a:{0,19,53,71,103}){
   Cover r={};
   for(int i=0;i<4;i++)r[i]=a%primes[i];
   load(r);weights();
   double raw=value();
   for(int j=1;j<S;j+=97){
     bool present=cnt[j]==0;
     int change=present?-1:1;
     if(present)removed++;else added++;
     int previous=cnt[j];
     cnt[j]=present?1:0;
     for(int i=j+1;i<=S;i++)prefix[i]+=change;
     double expect=present?raw+mass[j]/(1-p):raw-mass[j];
     if(abs(expect-value())>raw*5e-12)abort();
     cnt[j]=previous;
     for(int i=j+1;i<=S;i++)prefix[i]-=change;
   }
 }
 cout<<"Single-offset probability checks passed: "<<added<<" additions, "<<removed<<" removals.\n";
}
int main(int argc,char**argv){
 for(auto q:primes)invphi*=q/(q-1.);
 p=invphi*target/gap;
 prob[0]=1;
 for(int j=1;j<=S;j++)prob[j]=prob[j-1]*(1-p);
 if(argc==2 && string(argv[1])=="--check"){check();return 0;}
 vector<State> layer,all;
 set<Cover> seen;
 for(int a=0;a<=105;a++){
   Cover r={};
   for(int i=0;i<4;i++)r[i]=a%primes[i];
   load(r);layer.push_back({r,value()});
   seen.insert(r);
 }
 for(int step=0;step<5;step++){
   vector<State> next;
   for(const auto&s:layer)expand(s,next);
   trim(next,100000);
   layer.clear();
   for(auto&s:next)if(seen.insert(s.residue).second){
     all.push_back(s);
     if(layer.size()<48)layer.push_back(s);
   }
 }
 trim(all,180);
 cout<<setprecision(12);
 for(auto&s:all){
   load(s.residue);
   for(int shift=-900;shift<=900;shift+=100){
     int c=prefix[gap+width/2-shift]-prefix[gap-width/2-shift];
     cout<<shift<<" "<<s.raw<<" "<<c;
     for(int i=0;i<k;i++)cout<<" "<<mod(s.residue[i]+width/2+shift,primes[i]);
     cout<<"\n";
   }
 }
}
