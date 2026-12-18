#include <cmath>
// Sieve q in eight classes mod 30. The two translates have the same class.
// A survivor is a prime triple. Multiples of 2,3,5 and all larger prime
// factors through sqrt(B+4M) are tested.
#include <algorithm>
#include <iostream>
#include <vector>
#include <numeric>
#include <cstdint>
using namespace std;
using I=int64_t;
constexpr I M=100280245065LL,A=276000000000LL,V=9799999999999LL,B=(V+M)/30;
I triples(I L,I R){
  I total=0;
  constexpr int S=1<<18;
  vector<char> bit(S);
  vector<int> ps;
  for(int p=7;I(p)*p<=R+4*M;p+=2){
    if(gcd(p,30)>1)continue;
    bool ok=true;
    for(int h:ps){if(h*h>p)break;if(p%h==0){ok=false;break;}}
    if(ok)ps.push_back(p);
  }
  for(int r=1;r<30;r++)if(gcd(r,30)==1){
    I q0=L+1+(r+30-(L+1)%30)%30;
    struct Stride{int p,next;};
    vector<Stride> marks;
    for(I p:ps){
      I inv=1;
      while((inv*p+1)%30)++inv;
      inv=(inv*p+1)/30;
      for(int j=0;j<(M%p==0?1:3);j++){
        I z=q0+2*j*M;
        int first=((p-z%p)*inv)%p;
        if((z+30LL*first)%p)throw logic_error("bad offset");
        marks.push_back({int(p),first});
      }
    }
    I count=0;
    for(I q=q0;q<=R;q+=30*S){
      int size=min<I>(S,1+(R-q)/30);
      fill(bit.begin(),bit.begin()+size,1);
      for(auto &m:marks){
        int j=m.next;
        for(;j<size;j+=m.p)bit[j]=0;
        m.next=j-size;
      }
      count+=accumulate(bit.begin(),bit.begin()+size,0);
    }
    total+=count;
    cout<<r<<" "<<count<<" "<<total<<endl;
  }
  return total;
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
void check(bool b){if(!b)throw logic_error("triple certificate failed");}
int main(){
 constexpr I U=9789343391167LL,t=112964474383LL;
 check(M==3LL*5*7*11*13*17*19*23*29*31 && M<A && A<B && B<U && U<=V);
 check(30*(B+1)>V+M && t%2==1);
 for(int j=-14;j<=14;j++)if(j)check(gcd(t+2*j,M)>1);
 // For v=q-2*i*M only j=-1,0 are left.
 for(int i=1;i<=2;i++){
  check(A+1-2*i*M>=-A && B-2*i*M<=A && 37*(A+1)-2*i*M>V);
  check(2*i*M+B<U);
 }
 for(int j=-18;j<=17;j++)if(j && j!=-1)check(gcd(1+2*j,M)>1);
 I u=pi(U),a=pi(A),red=pi(U-1);
 cout<<u<<" "<<a<<" "<<red<<endl;
 check(a==10908860892LL && u==339025541324LL && red==u-1);
 I n=triples(A,B);
 check(n==116680432 && 2*(u-a-n)==656000000000LL && 2*(red-a-n)==655999999998LL);
 cout<<"diameter "<<2*U<<endl;
}
