// Exact-length target score for centred windows with two endpoints.
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#include <bits/stdc++.h>
using namespace std;
constexpr int R=5100;
double weights[33][2000],covar[2*R+1],pavg,frac=1,ln=0,phi=1;
int eligible[R+1],P,H,W,smallest=R;
vector<int> primes;
using Row=vector<int>;
void setup(){
  double correction=1;
  fill_n(covar,2*R+1,1.);
  for(int p=2;p<=7000;p++){
    bool ok=1;for(int q=2;q*q<=p;q++)if(p%q==0){ok=0;break;}
    if(!ok)continue;
    if(p<=P){ln+=log(p);phi*=double(p)/(p-1);primes.push_back(p);}
    else {
      frac*=1-1./p;
      correction*=1-1./((p-1.)*(p-1.));
      for(int i=p;i<=2*R;i+=p)covar[i]*=double(p-1)/(p-2);
    }
  }
  for(int i=1;i<=2*R;i++)covar[i]=frac*frac*(covar[i]*correction-1);
  covar[0]=frac*(1-frac);
  for(int j=0;j<32;j++){
    double rate=phi/(ln+log(1e6+(2*j+1)*8e6));
    pavg+=rate/32;
    double w=rate*rate/32;
    for(int i=0;i<2000;i++,w*=1-rate)weights[j+1][i]=weights[j][i]+w;
  }
  ifstream file("targets."+to_string(P));int g,n;
  while(file>>g>>n){eligible[g]=n;smallest=min(smallest,g);}
  assert(smallest<W);
}
double cdf(double z){return .5*erfc(-z/sqrt(2.));}
struct Result{double rank=0,full=0,selected=0,fraction=0,sd=0;int cut=0,c=0,k=0;};
Result score(const Row&r,bool detailed=false,ostream* report=nullptr){
  char blocked[2*R+1]={};
  for(int i=0;i<int(r.size());i++){
    int q=primes[i];
    for(int j=(r[i]+W)%q;j<=2*W;j+=q)blocked[j]=1;
  }
  int pos[2*R+1],before[2*R+2],n=0;
  for(int i=0;i<=2*W;i++){
    before[i]=n;
    if(!blocked[i])pos[n++]=i;
  }
  int l=before[W-H],m=before[W],h=before[W+H],c=h-l;
  assert(n<2000);
  double sieve=P==97?105.*c/280:155.*c/355;
  double fermat=P==97?400.:710.;
  double mu=c*frac,sd=sqrt(c*.2),tilt=-log(1-pavg/frac);
  double rho[2000]={},prefix[2001]={};
  if(detailed){
    for(int i=0;i<n;i++){
      for(int j=l;j<h;j++)rho[i]+=covar[abs(pos[i]-pos[j])];
      prefix[i+1]=prefix[i]+rho[i];
    }
    sd=sqrt(prefix[h]-prefix[l]);
  }
  Result best;
  vector<int> depths=detailed ? vector<int>{7,9,11,13,15,17,19} : vector<int>{P==97?11:15};
  for(int k:depths){
    int skip=round(k/frac);
    double hist[401]={},total=0;
    double prob[401]={};
    for(int t=0;t<=400;t++)prob[t]=cdf((t-100)*.01-1.8);
    for(int i=0;i<m-skip;i++){
      int u=pos[i]+smallest;
      for(int j=max(m+skip,before[u]);j<n && pos[j]-pos[i]<=W;j++){
        int gap=pos[j]-pos[i];const int count=eligible[gap];if(!count)continue;
        double w=weights[count][j-i-1];
        double delta;
        if(detailed)delta=(tilt*(prefix[j]-prefix[i+1])-(rho[i]+rho[j])/frac)/sd;
        else delta=(tilt*(min(j,h)-max(l,i+1))-((i>=l)+(j<h))/frac)*sd/c;
        int t=clamp(int(round(delta*100))+100,0,400);
        total+=w;hist[t]+=w;
      }
    }
    double tests=(1+pow(1-pavg/frac,2*k))*frac/pavg;
    for(int cut=int(mu-(detailed?3.2:1.8)*sd);cut<=int(mu-(detailed?1.:1.8)*sd);cut++){
      double z=(cut+.5-mu)/sd,selected=0;
      for(int t=0;t<=400;t++)if(hist[t])selected+=hist[t]*(detailed?cdf(z+(t-100)*.01):prob[t]);
      double fraction=cdf(detailed?z:-1.8);
      double rank=1e9*selected/(sieve+fermat*tests*fraction);
      if(rank>best.rank)best={rank,total,selected,fraction,sd,cut,c,k};
    }
  }
  if(report){
    double z=(best.cut+.5-mu)/sd;
    int skip=round(best.k/frac);
    map<int,pair<int,double>> data;
    for(int i=0;i<m-skip;i++)
      for(int j=max(m+skip,before[pos[i]+smallest]);j<n && pos[j]-pos[i]<=W;j++){
        int gap=pos[j]-pos[i],count=eligible[gap];if(!count)continue;
        double delta=(tilt*(prefix[j]-prefix[i+1])-(rho[i]+rho[j])/frac)/sd;
        auto &q=data[gap];q.first++;q.second+=weights[count][j-i-1]*cdf(z+round(100*delta)*.01);
      }
    vector<pair<double,int>> sorted;
    for(auto& [g,t]:data)sorted.emplace_back(t.second,g);
    sort(sorted.rbegin(),sorted.rend());
    for(int i=0;i<12;i++){
      auto [mass,g]=sorted[i];
      *report<<g<<' '<<eligible[g]<<' '<<data[g].first<<' '<<mass<<' '<<mass/best.selected<<'\n';
    }
  }
  return best;
}
void output(Row r,const Result& d){
  cout<<setprecision(9)<<d.rank<<' '<<d.full<<' '<<d.selected<<' '<<d.fraction<<' '<<d.sd<<' '<<d.cut<<' '<<d.k<<' '<<d.c;
  for(int i=0;i<int(r.size());i++)cout<<' '<<(r[i]+H)%primes[i];
  cout<<'\n';
}
int main(int argc,char**argv){
  P=atoi(argv[1]);H=atoi(argv[2])/2;W=P==97?3700:5000;setup();
  if(argc>3){
    Row r(primes.size());int c;
    while(cin>>c){
      for(int i=0;i<int(r.size());i++){int q=primes[i];cin>>r[i];r[i]=(r[i]+q*4096-H)%q;}
      auto d=score(r,true,&cout);assert(d.c==c);
    }
    return 0;
  }
  vector<pair<double,Row>> v;
  for(int den:{30,210,42,6}){
    for(int a=1;a<=den/2;a++)if(gcd(den,a)==1){
      Row b;
      for(int q:primes)b.push_back(den%q?0:(q-a%q)%q);
      vector<pair<double,Row>> cand;
      for(int i=10;i<int(b.size());i++)for(int off=1;off<primes[i];off++){
        auto row=b;row[i]=off;
        auto d=score(row);cand.emplace_back(-d.rank,row);
      }
      sort(cand.begin(),cand.end());v.insert(v.end(),cand.begin(),cand.begin()+15);
    }
  }
  sort(v.begin(),v.end());v.resize(180);
  for(auto &[w,b]:v){
    Row orig=b;double old=w;
    for(int dx=-400;dx<=400;dx+=40){
      auto r=orig;for(int i=0;i<int(r.size());i++)r[i]=(r[i]+dx+4096*primes[i])%primes[i];
      double f=-score(r).rank;
      if(f<old){b=r;old=f;}
    }
    output(b,score(b,true));
  }
  cerr<<P<<" completed in "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
