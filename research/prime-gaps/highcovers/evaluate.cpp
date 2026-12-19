#define main optimize_main
#include "optimize.cpp"
#undef main

// Use exact unconditional sieve moments, then approximate the conditional
// distribution by a first-order normal tilt. This is a model only.
double cov[2*W+1];
double cdf(double z){return .5*erfc(-z/sqrt(2.));}
int main(int argc,char **argv){
  double sieve=argc>1?atof(argv[1]):220.;
  double test=argc>2?atof(argv[2]):800.;
  double target=argc>3?atof(argv[3]):42.541;
  if(target<10||target>42.541)return 1;
  init();fill_n(cov,2*W+1,1.);
  double base=1;
  for(int q=138;q<=7000;q++){
    bool prime=true;for(int p:primes)if(q%p==0)prime=false;
    if(!prime)continue;
    base*=1-1./((q-1.)*(q-1.));
    for(int j=q;j<=2*W;j+=q)cov[j]*=double(q-1)/(q-2);
  }
  for(int j=1;j<=2*W;j++)cov[j]=survival*survival*(base*cov[j]-1);
  cov[0]=survival*(1-survival);
  ifstream f(argc>4?argv[4]:"cover/custom.5900.137");
  int row=0,c;
  cout<<"row survivors mean sd shift raw cutoff fraction hit_retention cpu_hits_per_second rel_minus2 rel_plus2\n";
  while(f>>c){
    char blocked[2*W+1]={};
    for(int q:primes){
      int a;f>>a;
      for(int j=(a+W-H)%q;j<=2*W;j+=q)blocked[j]=1;
    }
    vector<int>x;
    for(int i=0;i<=2*W;i++)if(!blocked[i])x.push_back(i-W);
    auto index=[&](int z){return int(lower_bound(x.begin(),x.end(),z)-x.begin());};
    int mid=index(0),left=index(-H),right=index(H);
    if(right-left!=c)abort();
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
      double ln=logP+log(15000000+(m+.5)*(711320000.-15000000)/samples);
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
    double best=0,sel=0,keep=0,rate[700]={};
    int top=0;
    for(int cut=int(mean-4*sd);cut<=mean;cut++){
      double z=(cut+.5-mean)/sd;
      double tail=cdf(z),hit=0;
      for(int j=0;j<600;j++)hit+=hist[j]*cdf(z+(j-200)*.01);
      rate[cut]=1e9*hit/(sieve+17.7*test*tail);
      if(rate[cut]>best){best=rate[cut];sel=tail;keep=hit/total;top=cut;}
    }
    cout<<setprecision(7)<<++row<<" "<<c<<" "<<mean<<" "<<sd<<" "<<avgshift/total<<" "<<total<<" "<<top<<" "<<sel<<" "<<keep<<" "<<best<<" "<<rate[top-2]/best<<" "<<rate[top+2]/best<<'\n';
  }
}
