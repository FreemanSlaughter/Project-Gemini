// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "sparse.cpp"
#include <gmpxx.h>
#include <random>
using namespace sparse;
int main() {
    const U first=U(63)<<61,last=U(64)<<61;
    std::mt19937_64 rng(1854067);
    L n=0,passes=0,fast=0;
    auto trial=[&](const U (&x)[8]){
        auto result=fermat(x);
        if(result!=original_fermat(x))throw std::runtime_error("original mismatch");
        for(int j=0;j<8;j++) {
            mpz_class m(decimal(x[j])),d=m-1,a=2;
            mpz_powm(a.get_mpz_t(),a.get_mpz_t(),d.get_mpz_t(),m.get_mpz_t());
            if((a==1)!=bool((result>>j)&1))throw std::runtime_error("GMP mismatch");
            n++;passes+=a==1;fast+=x[j]>first+1&&x[j]<last;
        }
    };
    U x[8];
    // Specialization boundaries and exact low limb wrap points.
    for(U p:{first,last,parse("147000004000000000000"),parse("147000024000000000000"),
             U(32640)<<52,U(32641)<<52}) {
        for(int a=-4096;a<4096;a+=16) {
            for(int j=0;j<8;j++)x[j]=p+a+2*j+1;
            trial(x);
        }
    }
    for(int k=0;k<8192;k++) {
        U p=first+3+(rng()%((1ull<<61)-16777216));
        for(U &e:x)e=(p+rng()%8388608)|1;
        trial(x);
    }
    for(int k=0;k<2048;k++) {
        U p=parse("147000004000000000000")+rng()%20000000000000ull;
        for(U &e:x)e=(p+rng()%8388608)|1;
        trial(x);
    }
    // Carmichael numbers of the form (6t+1)(12t+1)(18t+1).
    std::array<L,10> factors={2896087,2896357,2900641,2900857,2901211,2902327,2903041,2904487,2905477,2905621};
    for(U a:factors) {
        U p=a*(2*a-1)*(3*a-2);
        if(p<=first+1||p>=last)throw std::runtime_error("bad trap");
        for(int j=0;j<8;j++)x[j]=p+2*j;
        trial(x);
        if(!(fermat(x)&1))throw std::runtime_error("missed pseudoprime");
    }
    std::cout<<"Matched original and GMP on "<<n<<" odd integers, "<<passes
             <<" Fermat positives including "<<factors.size()<<" explicit composites\n";
    std::cout<<"Individual moduli inside specialization interval "<<fast<<"\n";
}
