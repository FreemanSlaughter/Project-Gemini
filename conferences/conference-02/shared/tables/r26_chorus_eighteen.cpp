#include<iostream>
#include<algorithm>
#include<cstdint>
using namespace std;
using I=int64_t;
const I scale=10000000000;
I up(I a,I b){return (a+b-1)/b;}
const int G=192;
I a[4*G],b[4*G],c[4*G];
void joint(){
 for(int t=G;3*t<7*G;++t){
 int T=15*G-3*t,lo=max(G,8*G-3*t-3),hi=7*G-2*t;I mass=0;
 for(int x=lo;x<hi&&2*x<7*G-t;++x)
 for(int y=max(x,8*G-2*t-x-4);y<hi&&x+y<7*G-t;++y){
 int q=T-x-y;
 mass+=up(scale*T,I(x)*y*max(10*G/3,q-5));
 }
 a[t]=mass;
 for(int x=G;x<7*G-3*t&&2*x<7*G-2*t;x++)
 for(int y=max(x,8*G-3*t-x-5);y<7*G-3*t&&x+y<7*G-2*t;y++){
 int q=T-x-y;
 b[t]+=up(scale*T,I(x)*y*max(25*G/4,q-5));
 }
 if(t>=2*G || 2*t+2<=3*G)continue;
 for(int x=11*G/4;x<7*G-2*t&&3*x<=T;++x)
 for(int y=x;y<7*G-2*t&&x+2*y<=T;++y){
 int z=T-x-y;
 if(z-5+2*t>=7*G||z-5+y>=7*G)continue;
 c[t]+=up(scale*T,I(x)*y*max(y,z-5));
 }
 }
 I best=0,r=0;
 for(int t=G;t<3*G;++t){
 I s=670*a[t]+185*b[t]+1997*c[t];
 if(s>best){best=s;r=t;}
 }
 cout<<best<<" "<<r<<" "<<a[r]<<" "<<b[r]<<" "<<c[r]<<" "<<*max_element(c,c+3*G)<<endl;
}
void mixed(){
 I best=0,r=0,o=0,h=0;
 for(int t=G;t<2*G;t++)
 for(int w=11*G/4;w<7*G-2*t&&w*5<19*G;w++){
 int T=15*G-2*t-w;
 I cost=0;
 for(int x=G;2*x<5*G&&x+t+w<7*G;++x)
 for(int y=11*G/4;2*y+x<=T&&y+w<7*G;++y){
 int z=T-x-y;
 if(z-5+max(y,w)>=7*G||max(z-5,w)+t+max(x,t)>=7*G)continue;
 cost+=up(scale*T,I(x)*y*max(y,z-5));
 }
 h=max(h,cost);
 I first=0,second=0;
 if(w<3*G && w+G<2*t+2){
 for(int x=G;x<7*G-t-w;++x)
 for(int y=max(x,8*G-2*t-x-4);y<7*G-t-w&&x+y<7*G-w;++y)
 first+=up(scale*T,I(x)*y*max(10*G/3,T-x-y-5));
 }
 for(int x=G;x<7*G-2*t-w;++x)
 for(int y=max(x,8*G-2*t-w-x-5);y<7*G-2*t-w&&x+y<7*G-t-w;++y)
 second+=up(scale*T,I(x)*y*max(25*G/4,T-x-y-5));
 I s=360*cost+37*second+134*first;
 if(s>best){best=s;r=t;o=w;}
 }
 cout<<best<<" "<<r<<" "<<o<<" "<<h<<endl;
}
void one(){
 I best=0,pos=0;
 for(int x=G;2*x<5*G;x++){
  I cost=0;
  for(int y=G;2*y<5*G&&x+y<4*G;y++)
  for(int z=y;2*z<5*G&&x+z<4*G&&y+z<4*G;z++){
    int j=(x+y+z)/3;
    cost+=up(max(c[j],c[j+1]),I(y)*z);
  }
  if(cost>best)best=cost,pos=x;
 }
 cout<<best<<" "<<pos<<endl;
}
int main(){joint();mixed();one();}
