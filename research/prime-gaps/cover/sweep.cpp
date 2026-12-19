#include <algorithm>
#include <iostream>
#include <vector>
#include <numeric>
#include <cstdlib>
using namespace std;
int main(int argc,char **argv){
 if(argc<4){cerr<<"Usage: sweep N P Dmax\n"; return 1;}
 int n=atoi(argv[1]),p=atoi(argv[2]),dmax=atoi(argv[3]);
 vector<int> ps;
 for(int i=2;i<=p;i++){bool good=true;for(int q:ps)if(i%q==0)good=false;if(good)ps.push_back(i);}
 int best=n;
 vector<int> y, y2;
 vector<char> raw(2*n+1),cop;
 for(int d=2;d<=dmax;d+=2){
   int rem=d;
   for(int q:ps)if(rem%q==0)rem/=q;
   if(rem!=1)continue;
   fill(raw.begin(),raw.end(),1);cop.assign(d,1);
   for(int q:ps)if(d%q){
     for(int k=n%q;k<=2*n;k+=q)raw[k]=0;
   }else for(int k=0;k<d;k+=q)cop[k]=0;
   y.clear();for(int i=0;i<=2*n;i++)if(raw[i])y.push_back(i);
   vector<char> lookup(2*n+d+1);for(int i=0;i<=2*n+d;i++)lookup[i]=cop[((i-n)%d+d)%d];
   for(int a=1;a<=d/2;a+=2)if(cop[a]){
     y2.clear();for(int i:y)if(lookup[i+a])y2.push_back(i);
     int j=0;
     for(int ix=-1;;ix++){
       int first=ix<0?0:y2[ix]+1;
       if(first>n)break;
       j=max(j,ix+1);while(j<(int)y2.size()&&y2[j]<first+n)j++;
       int now=j-ix-1;
       if(now<best){
         best=now;cout<<now;
         for(int q:ps)cout<<' '<<((n-first-(d%q==0?a:0))%q+q)%q;
         cout<<endl;cerr<<now<<" n="<<n<<" p="<<p<<" d="<<d<<" a="<<a<<" center="<<n-first<<endl;
       }
       if(ix+1>=(int)y2.size())break;
     }
   }
 }
}
