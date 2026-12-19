// Reproducible GMP validation and throughput test. A generic x86-64 GCC build
// enables AVX-512 only in a guarded kernel. Other hosts can generate the
// reference masks with --vectors and compare them with supported machines.
#include <gmpxx.h>
#include <array>
#include <ctime>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
#include <string>
#include <stdexcept>

#if defined(__x86_64__) && defined(__GNUC__) && !defined(__clang__)
#define HAS_KERNEL 1
#pragma GCC push_options
#pragma GCC target("avx512f,avx512dq,avx512ifma")
#include "test.h"
__attribute__((noinline)) static unsigned kernel(const uint64_t rows[8][9]) {
    return fermat8(rows);
}
#pragma GCC pop_options
static bool available(){
    return __builtin_cpu_supports("avx512f") && __builtin_cpu_supports("avx512dq") &&
           __builtin_cpu_supports("avx512ifma");
}
#elif defined(__AVX512IFMA__) && defined(__AVX512DQ__)
#define HAS_KERNEL 1
#include "test.h"
static unsigned kernel(const uint64_t rows[8][9]) {return fermat8(rows);}
static bool available(){ return true; }
#else
#define HAS_KERNEL 0
static unsigned kernel(const uint64_t [8][9]) {throw std::runtime_error("AVX-512IFMA unavailable");}
static bool available(){ return false; }
#endif

using namespace std;
struct Batch {
    uint64_t row[8][9]={};
    array<mpz_class,8> n, exp;
    void set(int lane,const mpz_class& v){
        if(v<3 || mpz_even_p(v.get_mpz_t()) || mpz_sizeinbase(v.get_mpz_t(),2)>517)
            throw runtime_error("out-of-range test vector");
        n[lane]=v;exp[lane]=v-1;
        memset(row[lane],0,sizeof(row[lane]));
        mpz_export(row[lane],nullptr,-1,8,0,0,v.get_mpz_t());
    }
};

unsigned reference(const Batch& b){
    static const mpz_class two(2);
    mpz_class t;
    unsigned result=0;
    for(int j=0;j<8;j++){
        mpz_powm(t.get_mpz_t(),two.get_mpz_t(),b.exp[j].get_mpz_t(),b.n[j].get_mpz_t());
        if(t==1) result|=1u<<j;
    }
    return result;
}

static mt19937_64 rng(981317);
mpz_class power(int bits){return mpz_class(1)<<bits;}
mpz_class odd(int bits){
    uint64_t r[9]; for(auto& v:r)v=rng();
    mpz_class x;
    mpz_import(x.get_mpz_t(),9,-1,8,0,0,r);
    x&=power(bits)-1; x|=power(bits-1); x|=1;
    return x;
}

void validate(int batches,bool output){
    const unsigned edges[8]={3,5,9,341,561,645,1105,1729};
    unsigned passes=0;
    for(int i=0;i<batches;i++){
        Batch b;
        for(int j=0;j<8;j++){
            int bits=2+int(rng()%516);
            mpz_class x;
            if(i==0)x=edges[j];
            else if(i<=516) {
                int k=i+1;
                switch(j){
                    case 0:x=power(k)-1;break;
                    case 1:x=power(k-1)+1;break;
                    case 2:x=power(517)-power(k-1)+1;break;
                    case 3:x=power(516)+power(k-1)-1;break;
                    case 4:x=power(517)-1;break;
                    case 5:x=odd(k);break;
                    case 6:x=odd(480+int(rng()%31));break;
                    default:x=odd(517);break;
                }
            } else {
                if(i%4==0)bits=517;
                if(i%4==1)bits=480+int(rng()%31);
                x=odd(bits);
                if((i+j)%29==0){
                    mpz_class p;
                    mpz_nextprime(p.get_mpz_t(),x.get_mpz_t());
                    if(p<power(517))x=p;
                }
            }
            b.set(j,x);
        }
        unsigned want=reference(b);
        passes+=__builtin_popcount(want);
        if(output){
            cout<<want;
            for(auto const& n:b.n) cout<<' '<<n;
            cout<<'\n';
        }
        if(available()){
            unsigned got=kernel(b.row);
            if(got!=want){
                cerr<<"Batch "<<i<<", mask "<<got<<", expected "<<want<<'\n';
                for(int j=0;j<8;j++)if(((want^got)>>j)&1)cerr<<"lane "<<j<<" "<<b.n[j]<<'\n';
                throw runtime_error("GMP mismatch");
            }
        }
    }
    if(!output)cout<<"GMP agreement on "<<8*batches<<" lanes, "<<passes<<" positives.\n";
}

template<typename F> double time_us(F fn){
    auto start=clock();
    fn();
    return 1e6*(clock()-start)/CLOCKS_PER_SEC;
}
int main(int argc,char** argv){
    bool output=argc>1 && string(argv[1])=="--vectors";
    if(!available()&&!output){
        cerr<<"No supported AVX-512IFMA kernel. --vectors generates GMP references only.\n";
        return 77;
    }
    validate(2048,output);
    if(output)return 0;
    cout<<fixed<<setprecision(3);
    cout<<"bits input_lanes AVX512_us GMP_us speedup\n";
    for(int bits:{480,496,510,517}){
        constexpr int count=512,reps=4;
        vector<Batch> v(count);
        for(auto& batch:v)for(int j=0;j<8;j++)batch.set(j,odd(bits));
        vector<unsigned> want(count),got(count*reps);
        for(int i=0;i<8;i++)if(kernel(v[i].row)!=reference(v[i]))return 1;
        double gmp=time_us([&]{
            for(int i=0;i<count;i++)want[i]=reference(v[i]);
        })/(count*8);
        double vec=time_us([&]{
            for(int r=0;r<reps;r++)for(int i=0;i<count;i++)
                got[r*count+i]=kernel(v[i].row);
        })/(count*8*reps);
        for(int i=0;i<count*reps;i++)if(got[i]!=want[i%count])throw runtime_error("speed test mismatch");
        cout<<bits<<" "<<8*count<<" "<<vec<<" "<<gmp<<" "<<gmp/vec<<"\n";
    }
}
