#define main optimize_main
#include "optimize.cpp"
#undef main
int main(){
  init();
  ifstream f("perturb.txt");
  ofstream out("aligned.txt");
  Candidate a;vector<Candidate> base;
  while(f>>a.est.rank>>a.est.total>>a.est.sel>>a.est.len){
    for(auto &x:a.r)f>>x;
    base.push_back(a);
  }
  reduce(base,1152);
  for(auto &b:base){
    int center=0;
    double best=-1;
    Candidate top;
    Result t30;
    for(int dx=-800;dx<=800;dx+=40){
      auto r=b.r;
      for(int i=0;i<k;i++)r[i]=(r[i]+primes[i]*500+dx)%primes[i];
      auto high=score(r);
      if(high.len==0)continue;
      for(auto &z:model)z.threshold=floor(30*invphi/z.p)+1;
      auto low=score(r);
      for(auto &z:model)z.threshold=floor(42.541*invphi/z.p)+1;
      double value=high.rank*pow(low.rank,0.18);
      if(value>best){best=value;center=H+dx;top={r,high};t30=low;}
    }
    out<<setprecision(11)<<center<<' '<<best<<' '<<t30.total<<' '<<t30.sel<<' ';write(out,top);
  }
  cerr<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
}
