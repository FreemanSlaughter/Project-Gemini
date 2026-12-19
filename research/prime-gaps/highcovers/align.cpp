#define main optimize_main
#include "optimize.cpp"
#undef main
#include <set>
int main(){
  init();
  ofstream out("aligned.txt");
  set<Cover> seeds;
  for(auto fn:{"base.txt","perturb.txt"}){
    ifstream f(fn); Candidate c;
    while(f>>c.est.rank>>c.est.total>>c.est.sel>>c.est.len){
      for(auto &x:c.r)f>>x;
      if(c.est.rank>9.0e-17)seeds.insert(c.r);
    }
  }
  cerr<<seeds.size()<<" alignments\n";
  for(auto &r:seeds){
    Candidate best{r,score(r)};
    int center=H;
    for(int dx=-825;dx<=825;dx+=25){
      auto b=r;
      for(int i=0;i<k;i++)b[i]=(r[i]+primes[i]*500+dx)%primes[i];
      Candidate c{b,score(b)};
      if(c.est.len>575)continue;
      if(best.est.len>575 || c<best){best=c;center=H+dx;}
    }
    if(best.est.len<=575){out<<center<<' ';write(out,best);}
  }
  cerr<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
}
