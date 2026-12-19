#include <bits/stdc++.h>
using namespace std;
int main(){
 vector<int>primes;double ln=0,inv=1;
 for(int p=2;p<3000;p++){
  bool prime=true;for(int q:primes){if(q*q>p)break;if(p%q==0)prime=false;}
  if(!prime)continue;
  primes.push_back(p);ln+=log(p);inv*=p/(p-1.);
  if(p<300||p%25>=6)continue;
  double L=ln+18.;
  int G=floor(42.5402*L)+1, H=G/2;
  double prob=inv/L;
  vector<double> wt(2*G+2,1);for(int i=1;i<(int)wt.size();i++)wt[i]=wt[i-1]*(1-prob);
  for(int D:{30,210,2310,30030}){
    vector<char>free(2*G+1,1);
    for(int q:primes)if(D%q)for(int i=0;i<=G;i+=q)free[G-i]=free[G+i]=0;
    vector<int> possible;for(int x=-G;x<=G;x++)if(free[x+G])possible.push_back(x);
    vector<unsigned char> ok(D);for(int r=0;r<D;r++)ok[r]=gcd(r,D)==1;
    double best=0;int bu=0,bc=0;
    vector<int> v;
    for(int u=1;u<=D/2;u+=2)if(ok[u]){
     if(D>2310&&u>150)break;
     v.clear();for(int x:possible)if(ok[(x+u+D*(1+G/D))%D])v.push_back(x);
     int mid=lower_bound(v.begin(),v.end(),0)-v.begin();
     int c=lower_bound(v.begin(),v.end(),H)-lower_bound(v.begin(),v.end(),-H);
     double score=wt[mid];int j=mid;
     for(int i=0;i<mid;i++){while(j<int(v.size())&&v[j]<v[i]+G)j++;score+=prob*wt[j-i-1];}
     if(score>best)best=score,bu=u,bc=c;
    }
    cout<<p<<' '<<L<<' '<<D<<' '<<bu<<' '<<bc<<' '<<best<<' '<<best/(L/330.)<<' '<<best/pow((L/330.),3)<<'\n';
  }
 }
}
