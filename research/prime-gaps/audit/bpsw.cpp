#include <gmpxx.h>
#include <cstdio>
#include <ctime>
int main(){
  unsigned base,n; long a,b;
  printf("GMP %s, mpz_probab_prime_p(reps=24)\n",gmp_version);
  while(scanf("%u %u %ld %ld",&base,&n,&a,&b)==4){
    mpz_class p;
    if(!base)mpz_fac_ui(p.get_mpz_t(),n);else if(base==1)mpz_primorial_ui(p.get_mpz_t(),n);else mpz_ui_pow_ui(p.get_mpz_t(),base,n);
    for (long x: {a,b}){
      double t=clock();
      mpz_class m=p+x;
      int res=mpz_probab_prime_p(m.get_mpz_t(),24);
      printf("%u^%u%+ld\tgap=%ld\tstatus=%d\t%.2fs\n",base,n,x,b-a,res,(clock()-t)/CLOCKS_PER_SEC);
      fflush(stdout);
    }
  }
}
