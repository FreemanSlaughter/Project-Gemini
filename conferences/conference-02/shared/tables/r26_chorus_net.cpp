#include<iostream>
#include<algorithm>
#include<cstdint>
using namespace std;
using I=int64_t;
const I scale=10000000000;
I up(I a,I b){return (a+b-1)/b;}
void joint(){
 const int G=192;
 I best=0,l=0,m=0;
 for(int t=G;3*t<7*G;++t){
 int T=15*G-3*t,lo=max(G,8*G-3*t-3),hi=7*G-2*t;I mass=0;
 for(int x=lo;x<hi&&2*x<7*G-t;++x)
 for(int y=max(x,8*G-2*t-x-4);y<hi&&x+y<7*G-t;++y){
 int q=T-x-y;
 mass+=up(scale*T,I(x)*y*max(10*G/3,q-5));
 }
 I c=0;
 for(int x=G;x<7*G-3*t&&2*x<7*G-2*t;x++)
 for(int y=max(x,8*G-3*t-x-5);y<7*G-3*t&&x+y<7*G-2*t;y++){
 int q=T-x-y;
 c+=up(scale*T,I(x)*y*max(25*G/4,q-5));
 }
 l=max(l,mass);m=max(m,c);
 best=max(best,mass*134+c*37);
 }
 cout<<best<<" "<<l<<" "<<m<<endl;
}
int main(){joint();{
 const int H=140;
 I best=0;
 for(int t=H;t<7*H;t++){
 I m=0;
 for(int x=H;t+3*x<=15*H;x++)
 for(int y=x;t+x+2*y<=15*H;y++){
 int z=15*H-t-x-y;
 if(z-3>=7*H)continue;
 int c=0,d=0;
 for(int i:{x,y,z-3}){
  if(i+t<7*H){++c;}
  else if(i+t+((i==z-3)?4:2)<=8*H){d=1;break;}
 }
 if(!d&&c>1)m+=up(scale*(15*H-t)*(c-1),I(x)*y*max(y,z-3));
 }
 best=max(best,m);
 }
 cout<<best<<endl;
}}
