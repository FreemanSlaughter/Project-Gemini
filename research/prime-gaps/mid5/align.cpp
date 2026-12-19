#define main optimize_main
#include "optimize.cpp"
#undef main
int main(){
  ifstream f("candidates.txt");
  Candidate c;
  init();
  ofstream out("aligned.txt");
  while(f>>c.est.rank>>c.est.total>>c.est.sel>>c.est.lower>>c.est.len){
    for(auto &x:c.r)f>>x;
    for(H=2200;H<=3000;H+=100){
      Candidate top{c.r,{}};
      int center=-1;
      for(int dx=-600;dx<=600;dx+=30){
        auto b=c.r;
        for(int i=0;i<k;i++)b[i]=(b[i]+primes[i]*1000+dx)%primes[i];
        Candidate z{b,score(b)};
        if(z<top){top=z;center=H+dx;}
      }
      for(int i=0;i<k;i++)top.r[i]=(top.r[i]+primes[i]*1000+H-2600)%primes[i];
      out<<H*2<<' '<<center<<' ';write(out,top);
    }
  }
  cerr<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds"<<endl;
  return 0;
}
