#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
 int maxp=atoi(argv[1]);
 vector<int> ps, divisors{6,30,210,42,330,390,510,570,690,870,2310};
 vector<double> logs(200001);
 int g;double mer;string line;
 while(cin>>g>>mer){getline(cin,line);if(g<200001)logs[g]=g/mer;}
 double l=0,s=1;
 for(int p=2;p<=maxp;p++){
  bool good=true;for(int q:ps)if(p%q==0)good=false;
  if(!good)continue;
  ps.push_back(p);
  l+=log(p);s*=double(p)/(p-1);
  if(p<59)continue;
  for(int mu:{18,22,26}){
   double ln=l+mu;
   int hi=int(ln*35),lo=1700;
   while(lo<=hi&&logs[lo]<=ln)lo+=2;
   double pr=s/ln;
   vector<double> weight(hi+2,pr*pr);
   for(int j=1;j<=hi+1;j++)weight[j]=weight[j-1]*(1-pr);
   double winner=0;int bestd=0,besta=0;
   for(int d:divisors){
    vector<char> ok(hi+1,1),cop(d,1);
    for(int q:ps){
     if(d%q)for(int i=0;i<=hi;i+=q)ok[i]=0;
     else for(int i=0;i<d;i+=q)cop[i]=0;
    }
    vector<int> y;
    for(int i=1;i<=hi;i++)if(ok[i])y.push_back(i);
    double sum=0,peak=0;int count=0;
    for(int a=1;a<d/2;a+=2)if(cop[a]){
     vector<int> x1,x2;
     for(int i:y){if(cop[(i+a)%d])x1.push_back(i);if(cop[(i+d-a)%d])x2.push_back(i);}
     double prob=0;
     int j=x2.size();
     for(int i=0;i<x1.size();i++){
      while(j>0&&x1[i]+x2[j-1]>=lo)j--;
      for(int k=j;k<x2.size();k++){
       int gap=x1[i]+x2[k];
       if(gap>hi)break;
       if(logs[gap]>ln)prob+=weight[i+k];
      }
     }
     if(prob>winner){winner=prob;bestd=d;besta=a;}
     count++;sum+=prob;peak=max(peak,prob);
    }
    if(d==30||d==210)
      cout<<p<<" "<<mu<<" "<<ln<<" "<<d<<" "<<sum/count<<" "<<peak<<" "<<lo<<endl;
   }
   cout<<p<<" "<<mu<<" "<<ln<<" "<<0<<" "<<winner<<" "<<bestd<<" "<<besta<<endl;
  }
 }
}
