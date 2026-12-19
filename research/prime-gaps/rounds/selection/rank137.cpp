#include <algorithm>
#include <iostream>
#include <array>
#include <vector>
#include <cmath>
#include <numeric>
using namespace std;
constexpr int N=3950,H=1975,A=4000;
constexpr int ps[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137};
using Pattern=array<int,33>;
double survival=1,invphi=1,len=0;
struct Dist {
  double p,q,p0[1201],prsel[384][385][2];
  int gap;
  void init(double mu){
    double l=len+mu;
    gap=(int)(l*27.7)+1;
    p=invphi/l;
    q=(survival-p)/(1-p);
    p0[0]=1;
    for(int j=1;j<=1200;j++)p0[j]=p0[j-1]*(1-p);
    for(int c=321;c<384;c++)for(int b=0;b<=1;b++){
      int cut=round(c*survival-17);
      for(int a=0;a<=c-b;a++){
        double x=(cut+.5-b-a*q-(c-b-a)*survival)/sqrt(a*q*(1-q)+(c-b-a)*survival*(1-survival));
        prsel[c][a][b]=.5*erfc(-x/sqrt(2));
      }
    }
  }
} profile[4];
void emit(Pattern r,int a,int q,int t,int center){
  char composite[2*A+1]={};
  for(int i=0;i<33;i++)for(int j=(r[i]+A-H)%ps[i];j<=2*A;j+=ps[i])composite[j]=1;
  int count[2*A+2]={};
  for(int i=0;i<=2*A;i++)count[i+1]=count[i]+!composite[i];
  int c=count[A+H]-count[A-H];
  if(c<=320 || c>=384)return;
  double prob=0,sel=0;
  for(auto &dist:profile){
    int g=dist.gap;
    double p=dist.p,sup=dist.p0[count[A]-count[A-g+1]];
    double f=sup,fs=sup*dist.prsel[c][count[A]-count[A-H]][0];
    for(int i=A-g+1;i<A;i++)if(!composite[i]){
      int j=i+g;
      int u=count[min(j,A+H)]-count[max(i+1,A-H)];
      double t=p*dist.p0[count[j]-count[i+1]];
      f+=t;fs+=t*dist.prsel[c][u][i>=A-H];
    }
    prob+=f;sel+=fs;
  }
  if(prob/4<8e-10)return;
  int cut=round(c*survival-17);
  cout<<sel/4<<' '<<prob/4<<' '<<a<<' '<<q<<' '<<t<<' '<<center<<' '<<cut<<' '<<c;
  for(int i:r)cout<<' '<<i;cout<<'\n';
}
int main(){
  for(int p:ps){invphi*=double(p)/(p-1);len+=log(p);}
  for(int j=138;j<=7000;j++){bool ok=true;for(int p:ps)if(j%p==0){ok=false;break;}if(ok)survival*=1-1./j;}
  cerr<<len<<" "<<invphi<<" "<<survival<<"\n";
  for(int i=0;i<4;i++)profile[i].init(18.5+i*1.85/3);
  for(int a:{1,7,11,13})for(int x=H-300;x<=H+300;x+=50){
    Pattern r;
    for(int j=0;j<33;j++){int q=ps[j];r[j]=(x-(30%q==0?a:0))%q;}
    emit(r,a,0,0,x);
    for(int i=3;i<32;i++){
      int q=ps[i];
      for(int t=1;t<q;t++){
        r[i]=(x-t)%q;
        emit(r,a,q,t,x);
      }
      r[i]=x%q;
    }
  }
  return 0;
}
