#include "base.h"

// Use exact unconditional sieve moments, then approximate the conditional
// distribution by a first-order normal tilt. This is a model only.
double cov[2*W+1];
double cdf(double z){return .5*erfc(-z/sqrt(2.));}
int main(int argc,char **argv){
  double target=argc>1?atof(argv[1]):42.541;
  int width=argc>3?atoi(argv[3]):N, old=argc>4?atoi(argv[4]):N;
  if(target<10||target>42.541||width<2||width>2*W||width%2||old<2||old>2*W||old%2)return 1;
  init();fill_n(cov,2*W+1,1.);
  double base=1;
  for(int q=337;q<=16384;q++){
    bool prime=true;for(int p:primes)if(q%p==0)prime=false;
    if(!prime)continue;
    base*=1-1./((q-1.)*(q-1.));
    for(int j=q;j<=2*W;j+=q)cov[j]*=double(q-1)/(q-2);
  }
  for(int j=1;j<=2*W;j++)cov[j]=survival*survival*(base*cov[j]-1);
  cov[0]=survival*(1-survival);
  ifstream f(argc>2?argv[2]:"cover/custom.12000.331");
  int row=0,c;
  cout<<"row survivors mean sd shift raw cut002 fraction002 retained002 selected002 cut003 fraction003 retained003 selected003\n";
  while(f>>c){
    char blocked[2*W+1]={};
    for(int q:primes){
      int a;f>>a;
      for(int j=(a+W-old/2)%q;j<=2*W;j+=q)blocked[j]=1;
    }
    vector<int>x;
    for(int i=0;i<=2*W;i++)if(!blocked[i])x.push_back(i-W);
    auto index=[&](int z){return int(lower_bound(x.begin(),x.end(),z)-x.begin());};
    int mid=index(0),left=index(-width/2),right=index(width/2);
    if(index(old/2)-index(-old/2)!=c)abort();
    c=right-left;
    vector<double> rho(x.size()),prefix(x.size()+1);
    for(int i=0;i<(int)x.size();i++){
      for(int j=left;j<right;j++)rho[i]+=cov[abs(x[i]-x[j])];
      prefix[i+1]=prefix[i]+rho[i];
    }
    double mean=survival*c,sd=sqrt(prefix[right]-prefix[left]);
    double total=0,avgshift=0,hist[600]={};
    auto contribute=[&](double w,double delta){
      total+=w;avgshift+=w*delta;
      hist[clamp(int(round(delta*100))+200,0,599)]+=w;
    };
    constexpr int samples=40;
    for(int m=0;m<samples;m++){
      double ln=logP+log(2500000000.+(m+.5)*200000000./samples);
      int gap=floor(target*ln)+1;
      double p=invphi/ln,tilt=-log(1-p/survival);
      vector<double>w(x.size()+1,1./samples);
      for(int j=1;j<(int)w.size();j++)w[j]=w[j-1]*(1-p);
      int lo=index(1-gap);
      contribute(w[mid-lo],tilt*(prefix[mid]-prefix[lo])/sd);
      for(int i=lo;i<mid;i++){
        int j=index(x[i]+gap);
        double delta=(tilt*(prefix[j]-prefix[i+1])-rho[i]/survival)/sd;
        contribute(w[j-i-1]*p,delta);
      }
    }
    cout<<setprecision(8)<<++row<<" "<<c<<" "<<mean<<" "<<sd<<" "<<avgshift/total<<" "<<total;
    for(double z:{-2.878161739095483,-2.7477813854449926}){
      int cut=round(mean+sd*z-.5);
      z=(cut+.5-mean)/sd;
      double tail=cdf(z),hit=0;
      for(int j=0;j<600;j++)hit+=hist[j]*cdf(z+(j-200)*.01);
      cout<<' '<<cut<<' '<<tail<<' '<<hit/total<<' '<<hit;
    }
    cout<<endl;
  }
}
