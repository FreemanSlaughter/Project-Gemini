#include <string>
// g++ -O3 -std=c++17 r23_large_check.cpp -o large_check
// ./large_check 4  or  ./large_check 5
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using I = int64_t;
void check(bool b){if(!b) throw runtime_error("certificate mismatch");}

void four(){
    constexpr int k=6600000,u=28300000,a=300000,n=2*u+1;
    vector<char> alive(n,1);
    vector<bool> prime(k+1,true);
    for(int i=2;i<=k/i;++i)if(prime[i])
        for(int j=i*i;j<=k;j+=i)prime[j]=false;
    // The entry of index j is 2*(j-u).
    for(int p=3;p<=a;p+=2)if(prime[p])
        for(int j=u%p;j<n;j+=p)alive[j]=0;
    check(count(alive.begin(),alive.end(),1)==6940774);
    int used=0;
    for(int p=a+1;p<=k;++p)if(prime[p]){
        int best=n,r=-1;
        for(int i=0;i<8192 && best;++i){
            int cost=0;
            for(int j=i;j<n && cost<best;j+=p)cost+=alive[j];
            if(cost<best){best=cost;r=i;}
        }
        check(r>=0);
        if(best>0)++used;
        for(int j=r;j<n;j+=p)alive[j]=0;
    }
    check(used==46212 && count(alive.begin(),alive.end(),1)==6783175);
    constexpr int left=-56581936,right=left+110096744;
    int hits=0;
    for(int j=0;j<n;++j)
        if(alive[j] && left<=2*(j-u) && 2*(j-u)<=right) ++hits;
    check(hits==k && alive[u+left/2] && alive[u+right/2]);
    check(hits-alive[u+right/2]<k); // fixed left endpoint, delete the rightmost point
    cout<<"K "<<hits<<" interval "<<left<<" "<<right<<" diameter "<<right-left<<endl;
}

void five(){
    constexpr I k=320000000,a=48000000,u=3550000001LL;
    // Composite flags for odd integers 2i+1.
    vector<bool> c(u/2+1,false);
    c[0]=true;
    for(I p=3;p<=u/p;p+=2)if(!c[p/2])
        for(I j=p*p/2;j<=u/2;j+=p)c[j]=true;
    auto present=[&](I x){return a<x && x<=u && !c[x/2];};
    I raw=0,loss=0,tested=0;
    for(I s=a+1;s<=u;s+=2)if(present(s))raw+=2;
    check(raw==333332612);
    cout<<"Initial size "<<raw<<endl;
    for(I q=a+1;q<=k;q+=2)if(present(q)){
        ++tested;
        bool found=false;
        for(I r=2;r<=1024 && !found;r+=2){
            bool hit=false;
            // Test r against the entire original symmetric set.
            for(I v=q;v<=u+r;v+=2*q){
                if(present(v-r)||present(v+r)){hit=true;break;}
            }
            found=!hit;
        }
        if(!found)loss+=2;  // delete +/-q, leaving class 0 vacant
    }
    check(tested==14387062 && loss==1524136 && raw-loss>=k);
    constexpr I end=3420303629LL;
    I outside=0;
    for(I p=end+2;p<=u;p+=2)if(present(p))outside+=2;
    // Every deleted pair lies strictly inside [-end,end].
    check(k<end && present(end) && raw-loss-outside==k);
    check(raw-loss-outside-2<k); // next smaller symmetric window
    cout<<"K "<<k<<" survivors "<<raw-loss<<" trim "<<outside<<" diameter "<<2*end<<endl;
}
int main(int argc,char**argv){
    if(argc==2 && string(argv[1])=="4")four();
    else if(argc==2 && string(argv[1])=="5")five();
    else return 1;
}
