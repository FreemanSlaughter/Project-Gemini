// g++ -std=c++17 -O3 r23_many.cpp -o many && ./many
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
void rec(unsigned a,int i,I t,I step){
 if(!a){ts.push_back(t);return;}
 if(i==10)return;
 int ct=__builtin_popcount(a),maxloss=0;
 for(int j=i;j<10;j++)maxloss+=1+(31-__builtin_clz(a)-__builtin_ctz(a))/ps[j];
 if(ct>maxloss)return;
 unsigned mask[31]={};
 for(unsigned u=a;u;u&=u-1){int j=__builtin_ctz(u);mask[j%ps[i]]|=1u<<j;}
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
constexpr I V=177500000001LL,B=(V+3234846615LL)/23,A=V/28;
vector<pair<I,int>> trials;
void generate(){
 I product=1;
 for(int p:ps)product*=p;
 if(product!=M)throw logic_error("wheel");
 for(int w=28;w>=23;w--){
    ts.clear();rec((1u<<w)-1,0,1,2);
    for(I t:ts){
       if(t%2==0)throw logic_error("parity");
       for(int j=0;j<w;j++)if(gcd(t+2*j,M)==1)throw logic_error("gap");
       trials.emplace_back(t,w);
    }
 }
}
int good(I q){
  for(auto [t,w]:trials){
    if((w+1)*q<=V)break;
    // -V+c is odd, has predecessor below -V, and w-th successor above V.
    I c=((__uint128_t)q*t+V)%(2*M);
    if(c<2*q && c+2*q*w>2*V)return w;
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
 I total=0,h[29]={};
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
 for(int w=23;w<=28;w++)cout<<w<<" "<<h[w]<<endl;
 cout<<"A B total bad "<<A<<" "<<B<<" "<<total<<" "<<h[0]<<endl;
 if(total!=pi(B)-pi(A))throw logic_error("prime count");
 return h[0];
}
int main(){
 constexpr I u=176560851787LL,k=13600000000LL;
 const int rs[]={0,3,0,5,4,2,1,10,11};
 for(int j=0;j<22;j++){
    bool hit=false;
    for(int i=0;i<9;i++)if(j%ps[i]==rs[i])hit=true;
    if(!hit)throw logic_error("short cover");
 }
 if(!(B>M/31 && 23*(B+1)>V+M/31 && A<B && B<u && u<=V))
    throw logic_error("threshold");
 generate();
 if(trials.size()!=3990)throw logic_error("cover count");
 I bad=countbad(),x=pi(u),y=pi(A),red=pi(u-1);
 if(bad!=9624779 || x!=7104221403LL || y!=294596624 ||
    2*(x-y-bad)!=k || 2*(red-y-bad)!=k-2)throw logic_error("endpoint");
 cout<<"U diameter piU piA red "<<u<<" "<<2*u<<" "<<x<<" "<<y<<" "<<red<<endl;
}
