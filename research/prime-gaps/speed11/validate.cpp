// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "sparse.cpp"
#include <gmpxx.h>
#include <random>
using sparse::U;
using sparse::L;
static constexpr int bases[]={2,3,5,7,11,13,17,19,23,29,31,37};
static U integer(const mpz_class &n){
    return sparse::parse(n.get_str().c_str());
}
static bool strong(const mpz_class &n){
    mpz_class m=n-1, d=m, t;
    while(mpz_even_p(d.get_mpz_t()))d/=2;
    for(int a:bases){
        t=a;
        mpz_powm(t.get_mpz_t(),t.get_mpz_t(),d.get_mpz_t(),n.get_mpz_t());
        if(t==1||t==m)continue;
        bool ok=false;
        for(mpz_class j=d*2;j<=m/2;j*=2){
            t=t*t%n;
            if(t==m){ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
static bool fermat2(const mpz_class &n){
    mpz_class exponent=n-1,t=2;
    mpz_powm(t.get_mpz_t(),t.get_mpz_t(),exponent.get_mpz_t(),n.get_mpz_t());
    return t==1;
}
static int check(){
    L count=0,positive=0,fermat=0,trap=0;
    std::mt19937_64 rng(1470001854);
    auto trial=[&](const U (&batch)[8]){
        auto f=sparse::fermat(batch);
        for(int i=0;i<8;i++){
            mpz_class n(sparse::decimal(batch[i]));
            bool a=strong(n), b=fermat2(n);
            if(sparse::test(batch[i])!=a || (bool((f>>i)&1))!=b)
                throw std::runtime_error("GMP mismatch at "+n.get_str());
            ++count;positive+=a;fermat+=b;trap+=b&&!a;
        }
    };
    for(int bit=40;bit<=70;++bit){
        for(int run=0;run<256;++run){
            U batch[8];
            for(int j=0;j<8;++j){
                U p=U(1)<<bit;
                U k=(rng()%4000000)+1000;
                U v=(bit==70||rng()&1)?p-k:p+k;
                if(!run)v=p-1-2*j;
                if(run==1 && bit<70)v=p+1+2*j;
                if(j==1 && run>1){
                    mpz_class q(sparse::decimal(v));
                    mpz_nextprime(q.get_mpz_t(),q.get_mpz_t());
                    v=integer(q);
                }
                batch[j]=v|1;
            }
            trial(batch);
        }
    }
    for(int j=0;j<1024;++j){
        U n=sparse::parse("147000000000000000000")+rng()%1000000000000ULL;
        U batch[8];
        for(auto &p:batch)p=(n+rng()%8388608)|1;
        trial(batch);
    }
    for(U trapvalue:{U(341550071728321ULL),U(3825123056546413051ULL),U(2152302898747ULL)}){
        U batch[8];for(auto &p:batch)p=trapvalue;
        trial(batch);
    }
    if(trap<24)throw std::runtime_error("expected base-2 pseudoprime traps");
    std::cout<<"GMP comparisons "<<count<<" strong primes "<<positive<<" Fermat positives "<<fermat
             <<" composite Fermat positives "<<trap<<std::endl;
    sparse::Filter filter;
    U anchor=sparse::parse("147000000000000000001");
    filter.prepare(anchor);
    std::vector<unsigned char> alive(sparse::Filter::span/2,1);
    for(int q=3;q<=SIEVE_BOUND;q+=2){
        int r=anchor%q;
        int i=0;
        while((r+2*i)%q)++i;
        for(;i<int(alive.size());i+=q)alive[i]=0;
    }
    for(unsigned i=0;i<alive.size();i++)
        if(alive[i]!=((filter.data[i/64]>>(i%64))&1))
            throw std::runtime_error("sieve mismatch at "+std::to_string(i));
    std::cout<<"Odd offset checks "<<alive.size()<<" through factor "<<SIEVE_BOUND<<std::endl;
    return 0;
}
int main(){
    try{return check();}
    catch(const std::exception&e){std::cerr<<e.what()<<std::endl;return 1;}
}
