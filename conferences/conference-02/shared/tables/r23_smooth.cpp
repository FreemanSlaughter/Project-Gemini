// g++ -O3 -std=c++17 r23_smooth.cpp -o smooth && ./smooth
// Direct quadratic sign tests for all nonempty even characters of odd conductor
// supported on primes 3..23. The signs are evaluated at the shift 2*j.
#include <stdexcept>
#include <algorithm>
#include <vector>
#include <iostream>
#include <fstream>
#include <cstdint>
using namespace std;
void run(int k,int upper,int cut,int target){
 const int maxprime=23;
 vector<int>ps;vector<bool>prime(k+1,true);
 for(int i=2;i<=k/i;i++)if(prime[i])for(int j=i*i;j<=k;j+=i)prime[j]=false;
 for(int p=3;p<=k;p+=2)if(prime[p])ps.push_back(p);
 int b=upper_bound(ps.begin(),ps.end(),maxprime)-ps.begin();
 vector<vector<int>> chi;
 for(int p:ps){
    if(p>maxprime)break;
    vector<int> arr(p,-1);arr[0]=0;
    for(int j=1;j<p;j++)arr[j*j%p]=1;
    chi.push_back(arr);
 }
 int worst=0,cases=0;
 for(int a=1;a<(1<<b);a++){
   int s=1;
   for(int j=0;j<b;j++)if(a>>j&1)s*=ps[j];
   if(s%4!=1)continue;
   cases++;
   int n=upper+1,left=-n/2;
   vector<uint8_t>v(n,1);
   for(int p:ps){
    if(p>cut)break;
    for(int j=(-left)%p;j<n;j+=p)v[j]=0;
   }
   for(int j=0;j<n;j++)if(v[j]){
      int prod=1;
      for(int l=0;l<b;l++)if(a>>l&1)prod*=chi[l][((2*(j+left))%ps[l]+ps[l])%ps[l]];
      if(prod!=1)v[j]=0;
   }
   int used=0;
   for(int p:ps){
     if(p<=cut)continue;
     int c=n+1,r=0;
     for(int i=0;i<min(p,2048)&&c;i++){
         int cost=0;
         for(int j=i;j<n&&cost<c;j+=p)cost+=v[j];
         if(cost<c){c=cost;r=i;}
     }
     for(int j=r;j<n;j+=p)v[j]=0;
     used+=c;
   }
   vector<int> u;for(int j=0;j<n;j++)if(v[j])u.push_back(j+left);
   int best=upper+1,pos=-1;
   for(int j=k-1;j<(int)u.size();j++)if(u[j]-u[j+1-k]<best){best=u[j]-u[j+1-k];pos=j;}
   if(pos<k-1 || (pos>=k && u[pos]-u[pos-k]<=best))throw logic_error("window");
   // Keeping the left endpoint and shortening by one discards the last point.
   int left_index=u[pos+1-k];
   if(lower_bound(u.begin(),u.end(),left_index+best)-lower_bound(u.begin(),u.end(),left_index)!=k-1)throw logic_error("red control");
   worst=max(best,worst);
   cout<<s<<" "<<u.size()<<" "<<used<<" "<<best<<endl;
 }
 if(cases!=127 || worst!=target)throw logic_error("certificate mismatch");
 cerr<<"k "<<k<<" cases "<<cases<<" worst span "<<2*worst<<endl;
}

int main(){
 run(455,3749,80,3636);
 run(209000,3049000,18000,2824604);
}
