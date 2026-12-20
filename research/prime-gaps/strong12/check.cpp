// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "sparse.cpp"
#include <gmpxx.h>
#include <random>
using namespace sparse;

mpz_class integer(U x) {
    mpz_class v(L(x>>64)); v<<=64; v+=L(x); return v;
}

int main(){
    std::mt19937_64 gen(1204147);
    int count=0,single=0;
    constexpr int rounds=16384;
    for(int j=0;j<rounds;++j){
        U n[8],x[8];
        alignas(64) L low[8],high[8],base[8],upper[8];
        auto rnd=[&](){return U(gen())<<64|gen();};
        for(int i=0;i<8;++i){
            switch((j+i)%8){
                case 0:n[i]=cap-(2*L(j)+1);break;
                case 1:n[i]=41+2*L(j);break;
                case 2:n[i]=(U(1)<<(6+j%64))+1;break;
                case 3:n[i]=(U(1)<<(6+j%64))-1;break;
                case 4:n[i]=(U(147000004)*1000000000000ULL+gen()%20000000000000ULL)|1;break;
                default:n[i]=(41+rnd()%(cap-41))|1;
            }
            if(j%2==0)n[i]=n[0];
            switch((j/8+i)%8){
                case 0:x[i]=0;break;
                case 1:x[i]=1;break;
                case 2:x[i]=n[i];break;
                case 3:x[i]=n[i]-1;break;
                case 4:x[i]=74*n[i]-1;break;
                case 5:x[i]=rnd()%(74*n[i])&~U(mask);break;
                default:x[i]=rnd()%(74*n[i]);
            }
            low[i]=L(n[i])&mask;high[i]=L(n[i]>>52);
            base[i]=L(x[i])&mask;upper[i]=L(x[i]>>52);
        }
        StrongMod m(_mm512_load_si512(low),_mm512_load_si512(high));
        Pair p{_mm512_load_si512(base),_mm512_load_si512(upper)};
        Pair q=m.square(p);
        if(!(j%2)){
            Pair test=StrongMod(n[0]).square(p);
            if(_mm512_cmpneq_epi64_mask(test.x,q.x)||_mm512_cmpneq_epi64_mask(test.y,q.y))
                throw std::logic_error("modulus constructors disagree");
            single+=8;
        }
        _mm512_store_si512(low,q.x);_mm512_store_si512(high,q.y);
        for(int i=0;i<8;i++){
            U y=U(high[i])<<52|low[i];
            mpz_class a=integer(x[i]), b=integer(y), c=integer(n[i]);
            if(low[i]>mask||y>=2*n[i]||((b<<104)-a*a)%c!=0)
                throw std::logic_error("GMP mismatch at "+decimal(n[i]));
            count++;
        }
    }
    std::cout<<"GMP square checks "<<count<<" shared-modulus comparisons "<<single<<"\n";
}
