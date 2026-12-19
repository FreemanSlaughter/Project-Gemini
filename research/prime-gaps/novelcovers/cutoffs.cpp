// Cost model for existing patterns. No primality tests or new residue searches.
#include <cmath>
#include <iostream>
#include <iomanip>
#include <fstream>
#include <algorithm>
#include <vector>
#include <numeric>
#include <string>
using namespace std;
constexpr int W=5300,K=32;
double recorded[W+1], weight[K+1][1600];
double cdf(double z){return .5*erfc(-z/sqrt(2.));}
void model(string path,string tag,int P,int bits,double sieve,double fermat,double tests,int skip=0,int rows=100){
 const int h=P==137?1975:1425;
 double rowlen=0,ph=1,s=1,base=1;
 vector<int> ps;
 double cv[2*W+1]; fill_n(cv,2*W+1,1.);
 for(int p=2;p<=7000;p++){
    bool prime=true;for(int q=2;q*q<=p;q++)if(p%q==0){prime=false;break;}
    if(!prime)continue;
    if(p<=P){ps.push_back(p);rowlen+=log(p);ph*=double(p)/(p-1);continue;}
    s*=1-1./p;
    base*=1-1./((p-1.)*(p-1.));
    for(int j=p;j<=2*W;j+=p)cv[j]*=(p-1.)/(p-2.);
 }
 cv[0]=s*(1-s);for(int i=1;i<=2*W;i++)cv[i]=s*s*(base*cv[i]-1);
 double ln[K],avg=0;
 for(int i=0;i<K;i++){
    double m= P==137?15000000+(i+.5)*(711320000-15000000)/K:
       exp(log(2.)*bits-rowlen)*(.5+.5*(i+.5)/K);
    ln[i]=log(m)+rowlen;
    double p=ph/ln[i],w=p*p/K;avg+=p/K;
    for(int t=0;t<1600;t++){weight[i+1][t]=weight[i][t]+w;w*=1-p;}
 }
 int minGap=W,ok[W+1]={};
 for(int g=2;g<=W;g+=2)if(recorded[g]>0){
    ok[g]=lower_bound(ln,ln+K,g/(recorded[g]+.00005))-ln;
    if(ok[g])minGap=min(minGap,g);
 }
 ifstream f(path);int c,row=0;
 string unused;while(skip-->0)getline(f,unused);
 while(row<rows&&f>>c){
    char blocked[2*W+1]={};
    for(int p:ps){int a;f>>a;for(int j=(a+W-h)%p;j<=2*W;j+=p)blocked[j]=1;}
    vector<int> x;
    for(int i=0;i<=2*W;i++)if(!blocked[i])x.push_back(i-W);
    auto index=[&](int t){return int(lower_bound(x.begin(),x.end(),t)-x.begin());};
    int left=index(-h),right=index(h),mid=index(0);
    if(right-left!=c)abort();
    vector<double> cov(x.size()),prefix(x.size()+1);
    for(int i=0;i<int(x.size());i++){
      for(int j=left;j<right;j++)cov[i]+=cv[abs(x[i]-x[j])];
      prefix[i+1]=prefix[i]+cov[i];
    }
    double mu=c*s,sd=sqrt(prefix[right]-prefix[left]),tilt=-log(1-avg/s);
    double total=0,sumShift=0;
    double hist[600]={}; // signed shift in units 0.01 sd
    for(int i=0;i<mid;i++)for(int j=max(mid,index(x[i]+minGap));j<(int)x.size()&&x[j]-x[i]<=W;j++){
      int gap=x[j]-x[i];
      double w=weight[ok[gap]][j-i-1];
      if(!w)continue;
      double shift=(tilt*(prefix[j]-prefix[i+1])-(cov[i]+cov[j])/s)/sd;
      total+=w;sumShift+=shift*w;
      hist[clamp(int(round(shift*100))+200,0,599)]+=w;
    }
    double best=0,select=0,keep=0,score[512]={}; int bestcut=0;
    for(int k=int(mu-4*sd);k<mu;k++){
      double z=(k+.5-mu)/sd,tail=cdf(z),hit=0;
      for(int h=0;h<600;h++)if(hist[h]>0)hit+=cdf(z+(h-200)*.01)*hist[h];
      score[k]=1e9*hit/(sieve+fermat*tests*tail);
      if(score[k]>best){best=score[k];bestcut=k;select=tail;keep=hit/total;}
    }
    int original=round((P==137?179:131)+(c-(P==137?350:277))*s);
    cout<<setprecision(6)<<tag<<' '<<++row<<' '<<bits<<' '<<c<<' '<<mu<<' '<<sd<<' '<<sumShift/total<<' '<<total<<' '<<bestcut<<' '<<select<<' '<<keep<<' '<<best<<' '<<original<<' '<<score[original]/best<<' '<<score[original-3]/best<<' '<<score[original+2]/best<<'\n';
 }
}
int main(){
 ifstream f("../records/merits.txt");int g;double m;string line;
 while(f>>g>>m){if(g>W)break;recorded[g]=m;getline(f,line);}
 cout<<"set row bits c mean sd shift raw cut fraction retention hits_per_cpu_s original rel rel_minus3 rel_plus2\n";
 for(string label:{"double","single","triple","other"})
    model(label+".3950.137",label,137,205,100,800,17);
 model("prior.txt","prior",137,205,100,800,17,12,8);
 for(int bits:{130,135,140,145,148,149,150}){
    model("prior.txt","simple97",97,bits,75,400,13,0,12);
    model("prior.txt","mut97",97,bits,75,400,13,42,16);
    model("prior.txt","random97",97,bits,75,400,13,20,6);
 }
}
