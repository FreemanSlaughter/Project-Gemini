#include <string>
// g++ -O3 -std=c++17 r23_wheel_large.cpp -o large_check
// ./large_check 4  or  ./large_check 5  or  ./large_check 6
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using I = int64_t;
void check(bool b){if(!b) throw runtime_error("certificate mismatch");}

void four(){
    constexpr int k=5660000,u=23800000,a=230000,n=2*u+1;
    vector<char> alive(n,1);
    vector<bool> prime(k+1,true);
    for(int i=2;i<=k/i;++i)if(prime[i])
        for(int j=i*i;j<=k;j+=i)prime[j]=false;
    // The entry of index j is 2*(j-u).
    for(int p=3;p<=a;p+=2)if(prime[p])
        for(int j=u%p;j<n;j+=p)alive[j]=0;
    check(count(alive.begin(),alive.end(),1)==5927496);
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
    check(used==42002 && count(alive.begin(),alive.end(),1)==5768633);
    constexpr int left=-47570108,right=left+93366706;
    int hits=0;
    for(int j=0;j<n;++j)
        if(alive[j] && left<=2*(j-u) && 2*(j-u)<=right) ++hits;
    check(hits==k && alive[u+left/2] && alive[u+right/2]);
    check(hits-alive[u+right/2]<k); // fixed left endpoint, delete the rightmost point
    cout<<"K "<<hits<<" interval "<<left<<" "<<right<<" diameter "<<right-left<<endl;
}

void five(){
    constexpr I k=268000000,a=38000000,u=2860000001LL;
    // Composite flags for odd integers 2i+1.
    vector<bool> c(u/2+1,false);
    c[0]=true;
    for(I p=3;p<=u/p;p+=2)if(!c[p/2])
        for(I j=p*p/2;j<=u/2;j+=p)c[j]=true;
    auto present=[&](I x){return a<x && x<=u && !c[x/2];};
    I raw=0,loss=0,tested=0;
    for(I s=a+1;s<=u;s+=2)if(present(s))raw+=2;
    check(raw==271417282);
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
    check(tested==12289482 && loss==1375734 && raw-loss>=k);
    constexpr I end=2837778959LL;
    I outside=0;
    for(I p=end+2;p<=u;p+=2)if(present(p))outside+=2;
    // Every deleted pair lies strictly inside [-end,end].
    check(k<end && present(end) && raw-loss-outside==k);
    check(raw-loss-outside-2<k); // next smaller symmetric window
    cout<<"K "<<k<<" survivors "<<raw-loss<<" trim "<<outside<<" diameter "<<2*end<<endl;
}
#include <cmath>
I pi(I n){
    I r=sqrtl(n);
    while((r+1)*(r+1)<=n)++r;
    while(r*r>n)--r;
    vector<I> small(r+1),large(r+1);
    for(I j=1;j<=r;j++)small[j]=j-1,large[j]=n/j-1;
    for(I p=2;p<=r;p++)if(small[p]>small[p-1]){
        I fix=small[p-1],e=min(r,n/(p*p)),cut=min(e,r/p);
        for(I j=1;j<=cut;j++)large[j]-=large[j*p]-fix;
        for(I j=cut+1;j<=e;j++)large[j]-=small[n/(j*p)]-fix;
        for(I j=r;j>=p*p;j--)small[j]-=small[j/p]-fix;
    }
    return large[1];
}
void six(){
    constexpr I u=178074168917LL,a=7883000675LL,k=13600000000LL;
    int ps[]={3,5,7,11,13,17,19,23,29},rs[]={0,3,0,5,4,2,1,10,11};
    I M=1;
    for(int i=0;i<9;i++)M*=ps[i];
    for(int j=0;j<22;j++){
        bool hit=false;
        for(int i=0;i<9;i++)if(j%ps[i]==rs[i])hit=true;
        check(hit);
    }
    check(M==3234846615LL && a>M && 23*(a+1)>u+M && 23*a<=u+M);
    I high=pi(u),low=pi(a),red=pi(u-1);
    check(high==7162650057LL && low==362650057 && red==high-1);
    check(2*(high-low)==k && 2*(red-low)<k);
    cout<<"K "<<k<<" diameter "<<2*u<<" at cover modulus "<<M<<endl;
}
int main(int argc,char**argv){
    if(argc==2 && string(argv[1])=="4")four();
    else if(argc==2 && string(argv[1])=="5")five();
    else if(argc==2 && string(argv[1])=="6")six();
    else return 1;
}
