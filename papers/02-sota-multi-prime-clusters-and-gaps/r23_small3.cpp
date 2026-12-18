// C++17. For every nonzero cubic local character combination through 73,
// try the three targets on intervals of odd numbers 2j+1, then greedily
// discard one least-populated class at each prime through 47.
#include <iostream>
#include <algorithm>
#include <array>
#include <numeric>
#include <stdexcept>
#include <cstdlib>
using namespace std;
constexpr int ps[]={3,7,13,19,31,37,43,61,67,73};
constexpr int mods[]={9,7,13,19,31,37,43,61,67,73};
constexpr int primes[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47};
constexpr int R=20000;
int gen[10],lab[10][73];
unsigned char u[10][R],s[11][R];
long long cases=0,tries=0;
int worst=0,worstCode=0,worstTarget=0;
int L=445;
void check(bool b){if(!b)throw logic_error("witness failure");}
void local(){
 for(int i=0;i<10;i++){
  int q=mods[i],phi=q-q/ps[i];
  for(int a=2;a<q;a++){
   if(gcd(a,q)>1)continue;
   fill_n(lab[i],q,-1);int v=1,d=0;
   do{lab[i][v]=d++%3;v=v*a%q;}while(v!=1);
   if(d==phi){gen[i]=a;break;}
  }
  check(gen[i]>0);
  for(int j=0;j<R;j++){
   int b=lab[i][(2*j+1)%q];
   u[i][j]=b<0?32:b;
  }
 }
}
bool findtuple(int code,int target,int start){
 int x[512],n=0;
 auto a=s[10];
 for(int j=start;j<start+L;j++)if(a[j]<32&&a[j]%3==target)x[n++]=2*j+1;
 for(int p:primes){
  if(n<50)return false;
  int c[48]={};
  for(int i=0;i<n;i++)++c[x[i]%p];
  int r=min_element(c,c+p)-c;
  if(!c[r])continue;
  int m=0;
  for(int i=0;i<n;i++)if(x[i]%p!=r)x[m++]=x[i];
  n=m;
 }
 if(n<50)return false;
 check(x[49]-x[0]<=2*(L-1));
 for(int i=0;i<50;i++){
  if(i)check(x[i]>x[i-1]);
  int z=code,b=0;
  for(int l=0;l<10;l++,z/=3)if(z%3){
   int h=lab[l][x[i]%mods[l]];check(h>=0);b+=h*(z%3);
  }
  check(b%3==target);
 }
 for(int p:primes){
  bool hit[48]={};for(int i=0;i<50;i++)hit[x[i]%p]=1;
  check(count(hit,hit+p,true)<p);
 }
 return true;
}
void walk(int i,int code,int place){
 if(i==10){
  if(!code)return;
  for(int g=0;g<3;g++){
   int j=0;
   for(;j+L<=R;j+=37){
    ++tries;
    if(findtuple(code,g,j))break;
   }
   if(j+L>R){cerr<<"fail "<<code<<" "<<g<<endl;exit(1);}
   if(j>worst){worst=j;worstCode=code;worstTarget=g;}
   ++cases;
  }
  return;
 }
 for(int e=0;e<=(code?2:1);e++){
  for(int j=0;j<R;j++)s[i+1][j]=min(32,int(s[i][j])+e*u[i][j]);
  walk(i+1,code+e*place,3*place);
 }
}
int main(int argc,char**argv){
 if(argc>1)L=atoi(argv[1]);check(L>=50&&L<=512);
 local();walk(0,0,1);
 check(cases==88572);
 if(L==445)check(tries==108302&&worst==1702&&worstCode==58885&&worstTarget==1);
 cout<<cases<<" "<<tries<<" "<<worst<<" "<<worstCode<<" "<<worstTarget<<endl;
}
