// Conditional covariance approximation, adding an early-stop band and
// optimizing the actual cutoff used to select windows.
#include "base.h"
double corr[2*W+1];
double cdf(double z){return erfc(-z/sqrt(2.))/2;}
int main(int argc,char**argv){
 if(argc!=6&&argc!=7){
   cerr<<"eval WIDTH SOURCE_WIDTH PREFIX MERIT COVER [FIXED_CUTOFF]\n";
   return 1;
 }
 int n=atoi(argv[1]),old=atoi(argv[2]),prefix=atoi(argv[3]);
 double target=atof(argv[4]);
 if(n%2||old%2||n<4000||old<4000||n>2*W||old>2*W||prefix<0||prefix>64||target>42.541||target<24)return 1;
 for(int q:primes){invphi*=q/(q-1.);logP+=log(q);}
 // A pair survives q with probability 1-1/q if q divides its
 // separation, 1-2/q otherwise. Multiply the ratios to (1-1/q)^2.
 fill_n(corr,2*W+1,1.);
 double base=1.;
 for(int q=367;q<=16384;q++){
   bool prime=true;for(int v:primes)if(q%v==0)prime=false;
   if(!prime)continue;
   survival*=1-1./q;
   base*=1-1./((q-1.)*(q-1.));
   for(int d=q;d<=2*W;d+=q)corr[d]*=double(q-1)/(q-2);
 }
 for(int j=1;j<=2*W;j++)corr[j]=survival*survival*(base*corr[j]-1);
 corr[0]=survival*(1-survival);
 ifstream f(argv[5]);int c,row=0;
 if(!f)return 2;
 cout<<setprecision(10)<<"row width offsets mean sd raw cutoff fraction kept predicted rate\n";
 while(f>>c){
  vector<bool> blocked(2*W+1);
  for(int q:primes){
   int a; if(!(f>>a)||a<0||a>=q)return 2;
   for(int j=(a+W-old/2)%q;j<=2*W;j+=q)blocked[j]=true;
  }
  vector<int> x;
  for(int j=0;j<=2*W;j++)if(!blocked[j])x.push_back(j-W);
  auto loc=[&](int u){return int(lower_bound(x.begin(),x.end(),u)-x.begin());};
  if(loc(old/2)-loc(-old/2)!=c)abort();
  int left=loc(-n/2),right=loc(n/2),mid=loc(0);
  c=right-left;
  // rho[i] is Cov(survival at x[i], total survivor count).
  vector<double> rho(x.size()),pre(x.size()+1);
  for(int i=0;i<(int)x.size();i++){
    double r=0;
    for(int j=left;j<right;j++)r+=corr[abs(x[i]-x[j])];
    pre[i+1]=pre[i]+(rho[i]=r);
  }
  double mean=survival*c,sd=sqrt(pre[right]-pre[left]);
  // Translate the first K post-sieve candidates to K / survival
  // original candidates. This approximation is for design only.
  int k=int(round(prefix/survival));
  if(mid-k<left||mid+k>right)abort();
  double total=0,hist[600]={},screens=0;
  constexpr int samples=16;
  for(int z=0;z<samples;z++){
    double ln=logP+log(3000000000.+(z+.5)*200000000./samples);
    int g=floor(ln*target)+1;
    double p=invphi/ln,r=p/survival,tilt=-log1p(-r);
    screens+=(1.+pow(1-r,2*prefix))/(r*samples);
    vector<double> prob(x.size()+1,1./samples);
    for(int i=1;i<(int)prob.size();i++)prob[i]=prob[i-1]*(1-p);
    auto emit=[&](double w,double delta){
      hist[clamp(int(round(delta*100))+200,0,599)]+=w;
    };
    int lo=loc(1-g);
    // No left prime closer than g, then all possible nearer left endpoints.
    total+=prob[mid-lo];
    emit(prob[mid+k-lo],tilt*(pre[mid+k]-pre[lo])/sd);
    for(int i=lo;i<mid;i++){
      int j=loc(x[i]+g);
      total+=prob[j-i-1]*p;
      if(i>=mid-k)continue;
      j=max(j,mid+k);
      // Condition on a prime at i and no primes at i+1,...,j-1.
      double shift=(tilt*(pre[j]-pre[i+1])-rho[i]/survival)/sd;
      emit(prob[j-i-1]*p,shift);
    }
  }
  double best=0,hit=0,frac=0;
  int cut=0;
  int low=floor(mean-3.7*sd),high=floor(mean-1.65*sd);
  if(argc==7)low=high=atoi(argv[6]);
  for(int v=low;v<=high;v++){
    double z=(v+.5-mean)/sd;
    double h=0;
    for(int j=0;j<600;j++)if(hist[j])h+=hist[j]*cdf(z+(j-200)*.01);
    double s=cdf(z),cost=.555*c/1098.+s*screens*8.1;
    if(h/cost>best){best=h/cost;hit=h;cut=v;frac=s;}
  }
  cout<<++row<<' '<<n<<' '<<c<<' '<<mean<<' '<<sd<<' '<<total<<' '<<cut<<' '<<frac<<' '<<hit/total<<' '<<hit<<' '<<best*1e6<<'\n';
 }
}
