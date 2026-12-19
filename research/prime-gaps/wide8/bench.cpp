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
        if(v<3 || mpz_even_p(v.get_mpz_t()) || mpz_sizeinbase(v.get_mpz_t(),2)>569)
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

mpz_class prime_after(const mpz_class& x){
    mpz_class p;
    mpz_nextprime(p.get_mpz_t(),x.get_mpz_t());
    return p;
}

void validate(int batches,bool output){
    // Pair a positive near 2^569 with a large multiple of three.
    const mpz_class yes=prime_after(power(569)-65536);
    const mpz_class no=power(569)-5;
    array<mpz_class,3> primorial;
    const int sizes[]={367,379,401};
    for(int k=0;k<3;k++)mpz_primorial_ui(primorial[k].get_mpz_t(),sizes[k]);
    const unsigned edges[8]={3,5,9,341,561,645,1105,1729};
    unsigned passes=0;
    for(int i=0;i<batches;i++){
        Batch b;
        for(int j=0;j<8;j++){
            int bits=2+int(rng()%568);
            mpz_class x;
            if(i==0)x=edges[j];
            else if(i<=568) {
                int k=i+1;
                switch(j){
                    case 0:x=power(k)-1;break;
                    case 1:x=power(k-1)+1;break;
                    case 2:x=power(569)-power(k-1)+1;break;
                    case 3:x=power(568)+power(k-1)-1;break;
                    case 4:x=power(569)-1;break;
                    case 5:x=odd(k);break;
                    case 6:x=odd(516+int(rng()%54));break;
                    default:x=odd(569);break;
                }
            } else if(i<=1080){
                // Sweep all 512 possible prefixes of 1-n. For each prefix
                // take a positive in a rotating lane and boundary cases.
                mpz_class base=(i-569)*power(560);
                switch((i+j)%8){
                    case 0:x=prime_after(base+power(559));break;
                    case 1:x=base+3;break;
                    case 2:x=base+power(560)-1;break;
                    case 3:x=base+power(560)-3;break;
                    case 4:x=base+power(512)+1;break;
                    case 5:x=base+power(520)-1;break;
                    case 6:x=base+power(560)+1;if(x>=power(569))x-=4;break;
                    default:x=base+odd(560);break;
                }
            } else if(i<=1336){
                // Every mask from 0x00 to 0xff, using two 569-bit values.
                x=((i-1081)>>j)&1 ? yes : no;
            } else if(i<=1464){
                // Typical prime-gap inputs m*p# + small signed odd offsets.
                const mpz_class center=primorial[i%3]*(1+rng()%32000000);
                x=center+(j<4?-1:1)*(1+2*int(rng()%18000));
                if(j==i%8)x=prime_after(x);
            } else {
                if(i%4==0)bits=569;
                if(i%4==1)bits=516+int(rng()%54);
                x=odd(bits);
                if((i+j)%29==0){
                    mpz_class p=prime_after(x);
                    if(p<power(569))x=p;
                }
            }
            b.set(j,x);
        }
        unsigned want=reference(b);
        if(i>=1081 && i<=1336 && want!=unsigned(i-1081))
            throw runtime_error("Unexpected GMP mask during full mask sweep");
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

// Compare one complete square/double/reduce step with GMP, before collapsing
// the final residue to its one-bit Fermat result. Verify each radix-2^52 digit.
#if HAS_KERNEL
using Digits = uint64_t[11][8];
__attribute__((target("avx512f,avx512dq,avx512ifma"),noinline))
static void step_kernel(const Digits& n,const uint64_t (&inverse)[8],Digits& x,
                        uint8_t bits){
    gapvec569::Mod mod;
    gapvec569::Value value;
    static_assert(sizeof(n)==sizeof(mod.n) && sizeof(x)==sizeof(value.x));
    memcpy(mod.n,n,sizeof(n));
    memcpy(&mod.inv,inverse,sizeof(inverse));
    memcpy(value.x,x,sizeof(x));
    gapvec569::step(mod,value,bits);
    memcpy(x,value.x,sizeof(x));
}

void validate_steps(){
    const mpz_class R=power(572),mask=power(52)-1;
    for(int i=0;i<512;i++){
        Digits n={},x={},expect={};
        uint64_t inverse[8];
        const uint8_t bits=static_cast<uint8_t>(i);
        for(int j=0;j<8;j++){
            mpz_class modulus;
            switch(i%4){
                case 0:modulus=power(569)-1-2*j;break;
                case 1:modulus=power(568)+1+2*j;break;
                case 2:modulus=3+2*j;break;
                default:modulus=odd(2+int(rng()%568));break;
            }
            mpz_class value;
            switch((i/4+j)%8){
                case 0:value=R/2;break;
                case 1:value=R/4;break;
                case 2:value=R/4-1;break;
                case 3:value=R/4-3;break;
                case 4:value=0;break;
                case 5:value=1;break;
                case 6:value=odd(570);break;
                default:value=odd(2+int(rng()%569));break;
            }
            mpz_class inv;
            mpz_invert(inv.get_mpz_t(),modulus.get_mpz_t(),R.get_mpz_t());
            inv=R-inv;
            const mpz_class low_inv=inv&mask;
            inverse[j]=low_inv.get_ui();
            const mpz_class T=(value*value)<<((bits>>j)&1);
            const mpz_class Q=(T*inv)%R;
            mpz_class y=(T+Q*modulus)/R;
            for(int k=0;k<11;k++){
                n[k][j]=modulus.get_ui()&mask.get_ui();
                x[k][j]=value.get_ui()&mask.get_ui();
                expect[k][j]=y.get_ui()&mask.get_ui();
                modulus>>=52;value>>=52;y>>=52;
            }
            if(y!=0)throw runtime_error("Reference step overflow");
        }
        step_kernel(n,inverse,x,bits);
        if(memcmp(x,expect,sizeof(x))!=0)
            throw runtime_error("GMP Montgomery mismatch at batch "+to_string(i));
    }
    cout<<"GMP agreement on 4096 full Montgomery step results.\n";
}
#endif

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
    validate(3072,output);
    if(output)return 0;
#if HAS_KERNEL
    validate_steps();
#endif
    cout<<fixed<<setprecision(3);
    cout<<"bits input_lanes AVX512_us GMP_us speedup\n";
    for(int bits:{517,528,540,552,569}){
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
