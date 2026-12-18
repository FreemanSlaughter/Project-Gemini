// g++ -O3 -std=c++17 r23_shifts.cpp -o shifts && ./shifts
// No data files needed. All classes are tested against the interval [-V,V].
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>
#include <array>
using namespace std;
using I=int64_t;
constexpr I M=111546435;
constexpr int ps[]={3,5,7,11,13,17,19,23};
vector<I> ts;
int best;
// Search for short templates with few remaining holes. The proof requires
// no optimality of this search: generate() directly reconstructs the holes.
void rec(uint64_t a,int i,I t,I step){
 int ct=__builtin_popcountll(a);
 if(i==8||ct==0){
  if(ct<best){best=ct;ts.clear();}
  if(ct==best)ts.push_back(t);
  return;
 }
 int maxloss=best;
 for(int j=i;j<8;j++)maxloss+=1+(63-__builtin_clzll(a)-__builtin_ctzll(a))/ps[j];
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


constexpr I V=174999999999LL,B=(V+3234846615LL)/23,A=V/40;
using Word=uint64_t;
struct Trial{I t;vector<int> gaps;};
vector<Trial> trials[41];
template<int p> struct Mask{
 array<Word,p> table{};
 Mask(){
   for(int n=0;n<64;n++)table[(V-2*M*n)%p]|=1ULL<<n;
   for(int x=0;x<p;x++)for(int n=0;n<64;n++)
       if(bool((table[x]>>n)&1)!=((x-V+2*M*n)%p==0))
           throw logic_error("mask");
 }
 Word operator()(Word x)const{return table[x%p];}
};

const Mask<29> m29{};
const Mask<31> m31{};
const Mask<37> m37{};
const Mask<41> m41{};
const Mask<43> m43{};
const Mask<47> m47{};
const Mask<53> m53{};
const Mask<59> m59{};
const Mask<61> m61{};
const Mask<67> m67{};
const Mask<71> m71{};
const Mask<73> m73{};
const Mask<79> m79{};
const Mask<83> m83{};
const Mask<89> m89{};
const Mask<97> m97{};
const Mask<101> m101{};
const Mask<103> m103{};
const Mask<107> m107{};
const Mask<109> m109{};
const Mask<113> m113{};
const Mask<127> m127{};
const Mask<131> m131{};
const Mask<137> m137{};
const Mask<139> m139{};
const Mask<149> m149{};
const Mask<151> m151{};
const Mask<157> m157{};
const Mask<163> m163{};
const Mask<167> m167{};
const Mask<173> m173{};
const Mask<179> m179{};
const Mask<181> m181{};
const Mask<191> m191{};
const Mask<193> m193{};
const Mask<197> m197{};
const Mask<199> m199{};
// Intersect keep with the union of shifts where x-V+2*M*n has
// a prime divisor in [29,199]. Early return only if all kept shifts pass.
inline Word solve(Word x,Word keep){
 Word z0=(m29(x)|m31(x)|m37(x)|m41(x)|m43(x)|m47(x)|m53(x)|m59(x)|m61(x)|m67(x))&keep;
 if(z0==keep)return keep;
 Word z10=(m71(x)|m73(x)|m79(x)|m83(x)|m89(x)|m97(x)|m101(x)|m103(x)|m107(x)|m109(x))&keep;
 if(z10==keep)return keep;
 Word z20=(m113(x)|m127(x)|m131(x)|m137(x)|m139(x)|m149(x)|m151(x)|m157(x)|m163(x)|m167(x))&keep;
 if(z20==keep)return keep;
 Word z30=(m173(x)|m179(x)|m181(x)|m191(x)|m193(x)|m197(x)|m199(x))&keep;
 return z0|z10|z20|z30;
}

void generate(){
 I product=1;
 for(int p:ps)product*=p;
 if(product!=M)throw logic_error("wheel");
 for(int w=23;w<=40;w++){
    ts.clear();best=w;rec((1ULL<<w)-1,0,1,2);
    for(I t:ts){
       if(t%2==0)throw logic_error("parity");
       vector<int> gaps;
       for(int j=0;j<w;j++)if(gcd(t+2*j,M)==1)gaps.push_back(j);
       trials[w].push_back({t,gaps});
       if(trials[w].size()==12)break;
    }
 }
}
int good(I q){
 int w0=V/q+1;
 for(int w=w0;w<=min(40,w0+1);++w){
  for(auto &tr:trials[w]){
    I c=(q*tr.t+V)%(2*M);
    int num=min(I(64),1+(2*q-1-c)/(2*M));
    if(num<=0 || c<0 || c+2*M*(num-1)>=2*q || c+2*q*w<=2*V)
        throw logic_error("range");
    Word keep=~Word(0)>>(64-num);
    for(int j:tr.gaps){
       keep=solve(c+2*q*j,keep);
       if(!keep)break;
    }
    if(keep)return w;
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
 I total=0,h[41]={};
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
 for(int w=23;w<=40;w++)cout<<w<<" "<<h[w]<<endl;
 cout<<"A B total bad "<<A<<" "<<B<<" "<<total<<" "<<h[0]<<endl;
 if(total!=pi(B)-pi(A))throw logic_error("prime count");
 return h[0];
}
int main(){
 constexpr I u=174220687229LL,k=13600000000LL;
 const int rs[]={0,3,0,5,4,2,1,10,11};
 for(int j=0;j<22;j++){
    bool hit=false;
    for(int i=0;i<9;i++)if(j%(i==8?29:ps[i])==rs[i])hit=true;
    if(!hit)throw logic_error("short cover");
 }
 if(!(B>3234846615LL && 23*(B+1)>V+3234846615LL && A<B && B<u && u<=V))
    throw logic_error("threshold");
 generate();

 I bad=countbad(),x=pi(u),y=pi(A),red=pi(u-1);
 if(bad!=6946323 || x!=7013834076LL || y!=206887753 ||
    2*(x-y-bad)!=k || 2*(red-y-bad)!=k-2)throw logic_error("endpoint");
 cout<<"U diameter piU piA red "<<u<<" "<<2*u<<" "<<x<<" "<<y<<" "<<red<<endl;
}
