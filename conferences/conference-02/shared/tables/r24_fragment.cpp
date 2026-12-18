#include <algorithm>
#include <array>
#include <iostream>
#include <cstdlib>
using namespace std;
using LL=long long;
// Only a frozen pair with both entries >= 3.1 forces the cheaper coefficient.
bool bump=true;
constexpr LL D=1000000000;
int r,H,v[5],sx;
LL L,U,low,up;array<int,3> loat,upat;
void integrate(int i,int s,LL den,int b,int h){
 if(i==4){
  int j=15*H-s;
  if(j<v[3]||j<=H||j>=7*H+4)return;
  int last=max({H,j-4,v[3]});
  for(int a=0;a<4;a++){
    int other=s-v[a];
    if(other+3<=8*H && other>=7*H)return;
    if(other<7*H){b++;if(a>=r)h++;}
  }
  int f=b<3?(bump && (r==2&&10*v[0]>=31*H)?12:23):(b==4?-10:0);
  int K=r==3?-1:r==2?h-1:3-b;
  int g=f*K;
  if(g==0)return;
  den*=last;
  LL d=((15LL*H-sx)*abs(g)*D+den-1)/den;
  if(g>0)U+=d;else L+=d;
  return;
 }
 for(int z=i==r?H:v[i-1]; z<7*H && s+(5-i)*z<=15*H;z++){
  int B=b,A=h;
  bool ok=true;
  for(int a=0;a<i;a++){
    int q=z+v[a];
    if(q>=7*H && q+2<=8*H){ok=false;break;}
    if(q+2>8*H){B++;if(a>=r)A++;}
  }
  if(ok){
   v[i]=z;
   integrate(i+1,s+z,den*z,B,A);
  }
 }
}
void test(int i,int s){
 if(i<r){
   for(int z=i?v[i-1]:H;s+(r-i)*z<7*H;z++){
    v[i]=z;test(i+1,s+z);
   }
   return;
 }
 sx=s;L=U=0;
 integrate(r,s,1,0,0);
 if(L>low){low=L;copy(v,v+3,loat.begin());}
 if(U>up){up=U;copy(v,v+3,upat.begin());}
}
int main(int argc,char**){
 H=40;bump=argc==1;for(r=1;r<=3;r++){
   low=up=0;test(0,0);
   cout<<H<<" "<<r<<" neg "<<low<<" pos "<<up<<" at ";
   for(int i=0;i<r;i++)cout<<loat[i]<<" ";
   cout<<" / ";
   for(int i=0;i<r;i++)cout<<upat[i]<<" ";
   cout<<endl;
   if(low>=10*D||up>=(r==1?10:30)*D)return 1;
 }
}
