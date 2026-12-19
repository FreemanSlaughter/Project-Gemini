#include <bits/stdc++.h>
using namespace std;
constexpr int N=2850,H=N/2,A=3100;
constexpr int ps[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
using Pattern=array<int,25>;
int n=0;
double survival,invphi=1,len=0;
struct Dist {
  double p,q,p0[1201],prsel[320][321][2];
  int gap;
  void init(int mu){
    double l=len+mu;
    gap=(int)(l*28)+1;
    p=invphi/l;
    q=(survival-p)/(1-p);
    p0[0]=1;
    for(int j=1;j<=1200;j++)p0[j]=p0[j-1]*(1-p);
    for(int c=257;c<320;c++)for(int b=0;b<=1;b++){
      int cut=round(131+(c-277)*survival);
      // Approximate the survivor count distribution by a normal with continuity correction.
      for(int a=0;a<=c-b;a++){
        double x=(cut+.5-b-a*q-(c-b-a)*survival)/sqrt(a*q*(1-q)+(c-b-a)*survival*(1-survival));
        prsel[c][a][b]=.5*erfc(-x/sqrt(2));
      }
    }
  }
} profile[3];
void emit(Pattern r,string lab){
  char composite[2*A+1]={};
  for(int i=0;i<25;i++)for(int j=(r[i]+A-H)%ps[i];j<=2*A;j+=ps[i])composite[j]=1;
  int count[2*A+2]={};
  for(int i=0;i<=2*A;i++)count[i+1]=count[i]+!composite[i];
  int c=count[A+H]-count[A-H];
  if(c<=256 || c>=320)return;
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
  cout<<setprecision(8)<<sel/3<<' '<<prob/3<<' '<<lab<<' '<<c;
  for(int i:r)cout<<' '<<i;cout<<'\n';
}
int main(int argc,char**argv){
  for(int p:ps){invphi*=double(p)/(p-1);len+=log(p);}
  survival=1;
  for(int j=98;j<=7000;j++){bool ok=true;for(int p:ps)if(j%p==0){ok=false;break;}if(ok)survival*=1-1./j;}
  cerr<<len<<" "<<invphi<<" "<<survival<<"\n";
  for(int i=0;i<3;i++)profile[i].init(20+i);
  for(int j=1;j<argc;j++){
    ifstream f(argv[j]); int z;Pattern r;
    while(f>>z){for(auto &x:r)f>>x;emit(r,to_string(j));}
  }
  for(int d:{2,6,10,14,30,42,66,70,78,210,330,390,510,570,690,870,2310})for(int a=1;a<=d/2;a++)if(gcd(a,d)==1){
    for(int x=H-350;x<=H+350;x+=d<100?10:50){
      Pattern r;
      for(int j=0;j<25;j++){int q=ps[j];r[j]=(x-(d%q==0?a:0)+q*3000)%q;}
      emit(r,to_string(d)+"/"+to_string(a));
    }
  }
}
