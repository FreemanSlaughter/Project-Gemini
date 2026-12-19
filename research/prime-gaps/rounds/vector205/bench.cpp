#include <gmpxx.h>
#include <random>
#include <chrono>
#include <cstring>
#include <ctime>
#include <cstdio>
#include <iostream>
#include "test.h"
int main(int argc,char** argv){
 int count=argc>1?atoi(argv[1]):3000;
 std::mt19937_64 r(99);
 alignas(64) uint64_t input[8][4];
 mpz_class n,t,two=2,m;
 long passed=0;
 for(int i=0; i<count;i++){
   unsigned ok=0;
   for(int j=0;j<8;j++) {
     int b=2+r()%204;
     if(i%3==0)b=205;
     if(i%3==1)b=198+r()%8;
     n=0;
     for(int k=0;k<4;k++)n=(n<<64)+r();
     n=(n% (mpz_class(1)<<b))|1;
     if(n==1)n=3;
     if(i%5==0) {mpz_nextprime(t.get_mpz_t(),n.get_mpz_t()); if(mpz_sizeinbase(t.get_mpz_t(),2)<=205)n=t;}
     if(i%17==0)n=(mpz_class(1)<<(b-1)) + 1;
     if(i%31==0)n=(mpz_class(1)<<b) - 1;
     if(i%47==0)n=mpz_class(1)+(mpz_class(1)<<(64*(1+j%3)));
     memset(input[j],0,sizeof(input[j]));
     mpz_export(input[j],nullptr,-1,8,0,0,n.get_mpz_t());
     m=n-1;
     mpz_powm(t.get_mpz_t(),two.get_mpz_t(),m.get_mpz_t(),n.get_mpz_t());
     if(t==1){ok|=1<<j;passed++;}
   }
   unsigned v=fermat8(input);
   if(v!=ok){std::cerr<<"Mismatch mask "<<v<<" expected "<<ok<<" test "<<i<<std::endl;
      for(int j=0;j<8;j++)if((ok^v)&(1<<j)) {mpz_import(n.get_mpz_t(),4,-1,8,0,0,input[j]);std::cerr<<j<<" "<<n<<std::endl;}
      return 1;
   }
 }
 std::cout<<"GMP cross-check: "<<count*8<<" inputs; "<<passed<<" passes.\n";
 for(int b:{198,205}) {
    for(auto& in:input) {in[0]=r()|1; in[1]=r(); in[2]=r();in[3]=(1ULL<<(b-192))-1;}
    auto cpu=std::clock();
    auto st=std::chrono::steady_clock::now();
    int yes=0;
    int k=30000;
    for(int i=0;i<k;i++){input[i%8][0]+=2;yes+=__builtin_popcount(fermat8(input));}
    double ns=std::chrono::duration<double,std::nano>(std::chrono::steady_clock::now()-st).count();
    std::cout<<b<<" bits "<<ns/k/8<<" ns wall, "<<(1e9*(std::clock()-cpu)/CLOCKS_PER_SEC/k/8)<<" ns CPU per candidate ("<<yes<<" passes)\n";
 }
}
