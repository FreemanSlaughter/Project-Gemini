#include <gmpxx.h>
#include <cstdio>
#include <vector>
#include <cmath>
#include <ctime>
#include "gwnum.h"
// Strong probable prime test of b^n+c to small base a.
// Sentinels b=0 and b=1 denote n! and n# respectively.
int main(){
 int b,n,a;long c;
 while(scanf("%d %d %ld %d",&b,&n,&c,&a)==4){
  double t=clock();
  mpz_class m,e,r;
  if(b==0)mpz_fac_ui(m.get_mpz_t(),n);
  else if(b==1)mpz_primorial_ui(m.get_mpz_t(),n);
  else mpz_ui_pow_ui(m.get_mpz_t(),b,n);
  m+=c;e=m-1;
  int s=mpz_scan1(e.get_mpz_t(),0);e>>=s;
  int l=mpz_sizeinbase(e.get_mpz_t(),2);
  if(!s||l<10||a<2||a>255)return 1;
  gwhandle h;
  gwinit(&h);gwset_maxmulbyconst(&h,a);
  int err=b<=1?gwsetup_general_mod_64(&h,mpz_limbs_read(m.get_mpz_t()),mpz_size(m.get_mpz_t())):gwsetup(&h,1,b,n,c);
  if(err){fprintf(stderr,"gwsetup error %d\n",err);return 1;}
  gwerror_checking(&h,1);
  gwset_carefully_count(&h,-1); gwsetmulbyconst(&h,a);
  gwnum x=gwalloc(&h);dbltogw(&h,a,x);
  for(int i=l-2;i>=0;i--){
   int flags=(mpz_tstbit(e.get_mpz_t(),i)?GWMUL_MULBYCONST:0)|(i?GWMUL_STARTNEXTFFT:0);
   gwsquare2(&h,x,x,flags);
  }
  std::vector<uint32_t> buf((l+s)/32+100);
  auto k=gwtobinary(&h,x,buf.data(),buf.size());
  double maxerr=gw_get_maxerr(&h);
  if(k<0||gw_test_for_error(&h)||!(maxerr<0.4)){fprintf(stderr,"gw error k=%ld maxerr=%g\n",k,maxerr);return 2;}
  mpz_import(r.get_mpz_t(),k,-1,4,0,0,buf.data());r%=m;
  int pass=r==1;
  for(int i=0;i<s&&!pass;i++){
   if(r==m-1)pass=1;
   else r=r*r%m;
  }
  printf("%d^%d%+ld base=%d pass=%d FFT=%lu maxerr=%.6f last64=%016lx time=%.2fs\n",b,n,c,a,pass,(long)gwfftlen(&h),maxerr,r.get_ui(),(clock()-t)/CLOCKS_PER_SEC);
  fflush(stdout);
  gwfree(&h,x);gwdone(&h);
  if(b<=1&&c<0&&pass)break;
 }
}
