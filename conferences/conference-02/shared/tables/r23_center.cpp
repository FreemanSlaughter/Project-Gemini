#include <iostream>
#include <vector>
#include <cmath>
#include <cstdint>
using namespace std;
using I=int64_t;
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
#include <numeric>
#include <stdexcept>
void check(bool b){if(!b)throw logic_error("center certificate failed");}
int main(){
  constexpr I U=9848806238143LL,A=331636216106LL,M=100280245065LL,t=112964474383LL;
  check(M==3LL*5*7*11*13*17*19*23*29*31 && M<A && A<U);
  check(t%2==1 && 30*A<=U+M && 30*(A+1)>U+M);
  for(int j=-14;j<=14;++j)check((gcd(t+2*j,M)==1)==(j==0));
  I u=pi(U),a=pi(A),red=pi(U-1);
  check(u==341013264019LL && a==13013264019LL && red==u-1);
  check(2*(u-a)==656000000000LL && 2*(red-a)==655999999998LL);
  cout<<u<<" "<<a<<" "<<red<<" "<<2*(u-a)<<" "<<2*U<<endl;
}
