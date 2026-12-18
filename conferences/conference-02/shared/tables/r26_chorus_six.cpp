#include<iostream>
#include<algorithm>
#include<cstdint>
using namespace std;
using I=int64_t;
const I scale=10000000000;
I up(I a,I b){return (a+b-1)/b;}
int main(){
 const int H=72;
 I best=0;
 for(int t=H;t<3*H;t++)
 for(int q=10*H/3;q<5*H&&q+t<7*H;q++){
 int T=15*H-t-q,lo=max(H,8*H-q-t-2),hi=7*H-q;I mass=0;
 for(int x=lo;x<hi&&4*x<=T;++x)
 for(int y=max(x,8*H-q-x-3);y<hi&&3*y+x<=T;++y)
 for(int z=y; z<hi&&2*z+x+y<=T;++z){
 int w=T-x-y-z;
 if(w-5>=hi)continue;
 mass+=up(scale*T,I(x)*y*z*max(z,w-5));
 }
 best=max(best,mass);
 }
 cout<<best<<" ";
 const int G=192;
 best=0;
 for(int t=G;3*t<7*G;++t){
 int T=15*G-3*t,lo=max(G,8*G-3*t-3),hi=7*G-2*t;I mass=0;
 for(int x=lo;x<hi&&2*x<7*G-t;++x)
 for(int y=max(x,8*G-2*t-x-4);y<hi&&x+y<7*G-t;++y){
 int q=T-x-y;
 mass+=up(scale*T,I(x)*y*max(10*G/3,q-5));
 }
 best=max(best,mass);
 }
 cout<<best<<endl;
}
