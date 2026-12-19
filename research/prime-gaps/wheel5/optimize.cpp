#include "base.h"
int main(){
 init();
 vector<Candidate> groups;
 for(int a=1;a<=105;a++)if(gcd(a,210)==1){
   Cover base=make(a,210);
   vector<Candidate> singles;
   for(int i=4;i<k;i++)for(int j=0;j<primes[i];j++)if(j!=base[i]){
     Cover r=base; r[i]=j;
     singles.push_back({r,score(r)});
   }
   reduce(singles,48);
   groups.insert(groups.end(),singles.begin(),singles.end());
   vector<Candidate> pairs;
   for(auto& first:singles)for(auto& second:singles){
     if(first.r>=second.r)continue;
     auto r=first.r;
     bool ok=true;
     for(int i=4;i<k;i++)if(second.r[i]!=base[i]){
       if(r[i]!=base[i])ok=false;
       r[i]=second.r[i];
     }
     if(ok)pairs.push_back({r,score(r)});
   }
   reduce(pairs,24);
   groups.insert(groups.end(),pairs.begin(),pairs.end());
 }
 reduce(groups,1000);
 for(auto& b:groups){
   Candidate top=b;
   int offset=0;
   auto move=[&](int dx){
     auto r=b.r;
     for(int i=0;i<k;i++)r[i]=(r[i]+dx+primes[i]*1000)%primes[i];
     Candidate cur{r,score(r)};
     if(cur<top){top=cur;offset=dx;}
   };
   for(int dx=-900;dx<=900;dx+=60)move(dx);
   int best=offset;
   for(int dx=best-59;dx<=best+59;dx++)move(dx);
   cout<<H+offset<<" ";
   write(cout,top);
 }
}
