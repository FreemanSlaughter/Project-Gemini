// Produce a divisor for every offset x where 34913#+x has a factor <= bound.
#include <gmpxx.h>
#include <vector>
#include <cstdio>
#include <cstdlib>
int main(int argc,char**argv){
  if(argc!=4)return 1;
  const long a=atol(argv[1]), b=atol(argv[2]), bound=atol(argv[3]);
  if(a<=0||b<=0||bound<2||bound>1000000000)return 1;
  std::vector<unsigned> f(a+b+1);
  mpz_class m;
  mpz_primorial_ui(m.get_mpz_t(),34913);
  std::vector<bool> c(bound/2+1);
  for(long p=3;p*p<=bound;p+=2)if(!c[p/2])
    for(long j=p*p;j<=bound;j+=2*p)c[j/2]=1;
  for(long i=a%2;i<=a+b;i+=2)f[i]=2;
  unsigned count=1;
  for(long p=3;p<=bound;p+=2)if(!c[p/2]){
    count++;
    long residue=mpz_fdiv_ui(m.get_mpz_t(),p);
    for(long j=(a+p-residue)%p;j<=a+b;j+=p)if(!f[j])f[j]=p;
  }
  if(f[0]||f.back())return 2;
  long neg=0,pos=0;
  for(long i=1;i<a+b;i++){
    printf("%ld %u\n",i-a,f[i]);
    if(!f[i])++(i<a?neg:pos);
  }
  fprintf(stderr,"bound=%ld primes=%u gap=%ld left=%ld right=%ld\n",bound,count,a+b,neg,pos);
}
