// Find a small prime divisor of every possible interior offset where feasible.
#include <vector>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
int main(int argc,char**argv){
 if(argc!=5)return 1;
 unsigned n=atoi(argv[1]),a=atoi(argv[2]),b=atoi(argv[3]),bound=atoi(argv[4]);
 std::vector<unsigned> f(a+b+1);
 std::vector<bool> c(bound/2+1);
 for(unsigned p=3;p*p<=bound;p+=2)if(!c[p/2])
  for(unsigned j=p*p;j<=bound;j+=2*p)c[j/2]=1;
 for(unsigned i=a%2;i<a+b+1;i+=2)f[i]=2;
 unsigned count=1;
 for(unsigned p=3;p<=bound;p+=2)if(!c[p/2]){
   count++;uint64_t h=1,t=10;
   for(unsigned k=n;k;k>>=1){if(k&1)h=h*t%p;t=t*t%p;}
   for(uint64_t j=(a+p-h)%p;j<=a+b;j+=p)if(!f[j])f[j]=p;
 }
 if(f[0]||f.back())return 2;
 int remaining=0;
 for(unsigned i=1;i<a+b;i++){
   printf("%d %u\n",int(i)-int(a),f[i]);
   if(!f[i])remaining++;
 }
 fprintf(stderr,"n=%u, bound=%u, primes=%u, gap=%u, survivors=%d\n",n,bound,count,a+b,remaining);
}
