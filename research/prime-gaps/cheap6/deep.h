#pragma once
// A local odd-offset sieve at selected rows only.
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstring>
#include <stdexcept>
#include <immintrin.h>
#include <gmpxx.h>

struct Deep {
    struct Prime {
        uint32_t q, b, step;
    };
    struct alignas(64) Pack {
        uint32_t a[16], b[16], end[16], q[16];
    };
    int left, cells, bound;
    std::vector<Prime> primes;
    std::vector<Pack> packs;

    static uint32_t phase(uint32_t x,uint32_t q){
        return ((uint64_t(x)<<32)+q-1)/q;
    }
    Deep(const mpz_class &A,const mpz_class &B,int length,int radius,int limit) {
        if(limit>262144 || limit<16384 || length%2 || length<2 || length>32768 || radius<1)throw std::invalid_argument("Invalid deep sieve parameters");
        bound=limit;
        int span=std::min(radius,length/2);
        left=length/2-span;
        if(mpz_even_p(B.get_mpz_t()) == !(left&1))++left;
        cells=span;
        std::vector<bool> composite(bound+1,false);
        for(int p=2;p*p<=bound;p++)if(!composite[p])for(int j=p*p;j<=bound;j+=p)composite[j]=true;
        for(uint32_t q=16385;q<=uint32_t(bound);++q)if(!composite[q]){
            uint32_t a=q-mpz_fdiv_ui(A.get_mpz_t(),q);
            uint32_t b=(2*q-mpz_fdiv_ui(B.get_mpz_t(),q)-left%q)%q;
            if(a&1)a+=q;
            if(b&1)b+=q;
            a>>=1;b>>=1;
            unsigned j=primes.size()%16;
            if(!j)packs.emplace_back(Pack{});
            Pack &pack=packs.back();
            pack.a[j]=phase(a,q);
            pack.b[j]=phase(b,q);
            pack.end[j]=phase(cells,q);
            pack.q[j]=q;
            primes.push_back({q,b,(a*16384)%q});
        }
    }
    void advance() {
        int i=0;
        for(auto &p:primes){
            p.b+=p.step;
            if(p.b>=p.q)p.b-=p.q;
            packs[i/16].b[i%16]=phase(p.b,p.q);
            ++i;
        }
    }
    void mark(int row,uint8_t* strike) const {
        std::memset(strike,0,cells);
        __m512i m=_mm512_set1_epi32(row);
        for(const auto &v:packs){
            __m512i x=_mm512_add_epi32(_mm512_mullo_epi32(m,_mm512_load_si512(v.a)),_mm512_load_si512(v.b));
            unsigned mask=_mm512_cmplt_epu32_mask(x,_mm512_load_si512(v.end));
            if(mask){
                alignas(64) uint32_t tmp[16];
                _mm512_store_si512(tmp,x);
                do {
                    unsigned j=__builtin_ctz(mask);mask&=mask-1;
                    uint32_t k=(uint64_t(tmp[j])*v.q[j])>>32;
                    assert(k<uint32_t(cells));
                    strike[k]=1;
                }while(mask);
            }
        }
    }
    bool hit(const uint8_t *strike,int x) const {
        return unsigned(x-left)<2u*cells && strike[(x-left)>>1];
    }
};
