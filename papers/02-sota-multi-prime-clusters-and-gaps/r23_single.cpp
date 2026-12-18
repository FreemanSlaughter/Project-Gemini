// g++ -std=c++17 -O3 r23_single.cpp -o many && ./many
// No external files. Each successful modulus has an explicit omitted class.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
using I=int64_t;
constexpr I M=100280245065LL;
constexpr int ps[]={3,5,7,11,13,17,19,23,29,31};
vector<I> ts;
// a marks positions of the odd progression still awaiting a divisor.
// t is the current representative modulo step. Add one congruence at a time.
void rec(uint64_t a,int i,I t,I step){
 if(__builtin_popcountll(a)<=1){ts.push_back(t);return;}
 if(i==10)return;
 int ct=__builtin_popcountll(a),maxloss=1;
 for(int j=i;j<10;j++)maxloss+=1+(63-__builtin_clzll(a)-__builtin_ctzll(a))/ps[j];
 if(ct>maxloss)return;
 uint64_t mask[31]={};
 for(uint64_t u=a;u;u&=u-1){int j=__builtin_ctzll(u);mask[j%ps[i]]|=1ULL<<j;}
 for(int j=0;j<ps[i];j++)if(mask[j]){
   I s=t;while((s+2*j)%ps[i])s+=step;
   rec(a^mask[j],i+1,s,step*ps[i]);
 }
}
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

constexpr I V=176499999999LL,B=(V+3234846615LL)/23,A=V/33;
struct Trial{uint64_t t,ratio;int j;};
vector<Trial> trials[33];
void generate(){
 I product=1;
 for(int p:ps)product*=p;
 if(product!=M)throw logic_error("wheel");
 for(int w=32;w>=26;w--){
    ts.clear();rec((1ULL<<w)-1,0,1,2);
    for(I t:ts){
       if(t%2==0)throw logic_error("parity");
       int gap=-1;
       for(int j=0;j<w;j++)if(gcd(t+2*j,M)==1){
           if(gap!=-1)throw logic_error("second gap");
           gap=j;
       }
       trials[w].push_back({uint64_t(t),uint64_t((__uint128_t(t)<<64)/(2*M)),gap});
    }
    cout<<"templates "<<w<<" "<<ts.size()<<endl;
 }
}
inline bool small(I n){
 return n%37==0 || n%41==0 || n%43==0 || n%47==0 || n%53==0 || n%59==0 || n%61==0 || n%67==0 || n%71==0 || n%73==0 || n%79==0 || n%83==0 || n%89==0
    || n%97==0 || n%101==0 || n%103==0 || n%107==0 || n%109==0 || n%113==0 || n%127==0 || n%131==0 || n%137==0 || n%139==0 || n%149==0 || n%151==0
    || n%157==0 || n%163==0 || n%167==0 || n%173==0 || n%179==0 || n%181==0 || n%191==0 || n%193==0 || n%197==0 || n%199==0;
}
int good(I q){
 int w0=max(26,int(V/q));
 for(int w=w0;w<=min(32,w0+1);++w){
  for(auto [t,ratio,j]:trials[w]){
    // floor(q*ratio/2^64) undercounts floor(q*t/(2M)) by at most one.
    // Undo the product modulo 2^64: the true difference is in [0,4M).
    uint64_t u=(__uint128_t(q)*ratio)>>64;
    I c=uint64_t(q)*t-u*(2*M)+V;
    if(c>=4*M)c-=4*M;
    if(c>=2*M)c-=2*M;
    if(c>=2*q || c+2*q*w<=2*V)continue;
    if(j==-1 || small(c-V+2*q*j))return w;
  }
 }
 return 0;
}
I countbad(){
 vector<int>primes;
 for(int p=3;I(p)*p<=B;p+=2){
    bool prime=true;
    for(int r:primes){if(r*r>p)break;if(p%r==0){prime=false;break;}}
    if(prime)primes.push_back(p);
 }
 I total=0,h[33]={};
 constexpr I b=1<<19;
 for(I start=(A+1)|1; start<=B;start+=2*b){
    vector<char> live(b,1);
    for(I p:primes){
        I first=((start+p-1)/p)*p;if(first%2==0)first+=p;
        for(I i=(first-start)/2;i<b;i+=p)live[i]=0;
    }
    for(I i=0;i<b&&start+2*i<=B;i++)if(live[i]){
        ++total;++h[good(start+2*i)];
    }
 }
 for(int w=26;w<=32;w++)cout<<w<<" "<<h[w]<<endl;
 cout<<"A B total bad "<<A<<" "<<B<<" "<<total<<" "<<h[0]<<endl;
 if(total!=pi(B)-pi(A))throw logic_error("prime count");
 return h[0];
}
int main(){
 constexpr I u=175528342747LL,k=13600000000LL;
 const int rs[]={0,3,0,5,4,2,1,10,11};
 for(int j=0;j<22;j++){
    bool hit=false;
    for(int i=0;i<9;i++)if(j%ps[i]==rs[i])hit=true;
    if(!hit)throw logic_error("short cover");
 }
 if(!(B>M/31 && 23*(B+1)>V+M/31 && A<B && B<u && u<=V))
    throw logic_error("threshold");
 generate();
 I bad=countbad(),x=pi(u),y=pi(A),red=pi(u-1);
 if(bad!=13814544 || x!=7064349521LL || y!=250534977 ||
    2*(x-y-bad)!=k || 2*(red-y-bad)!=k-2)throw logic_error("endpoint");
 cout<<"U diameter piU piA red "<<u<<" "<<2*u<<" "<<x<<" "<<y<<" "<<red<<endl;
}
