#pragma once
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <immintrin.h>
#include <vector>

// A plane holds one group of eight offsets in each of 16,384 windows.
// All strikes for a group touch only a 16 KiB block plus a short guard.
namespace gapplane {
constexpr int Batch=16384, Stride=Batch+64;
#ifdef PROFILE331
constexpr int Tail=16384;
#else
constexpr int Tail=7000;
#endif
using u8=uint8_t;
using u16=uint16_t;
struct Prime {
    u16 q,rem,k[8];
    inline void mark(u8* a) const {
        a[k[0]]|=1;
        a[k[1]]|=2;
        a[k[2]]|=4;
        a[k[3]]|=8;
        a[k[4]]|=16;
        a[k[5]]|=32;
        a[k[6]]|=64;
        a[k[7]]|=128;
    }
};
struct Sieve {
    // Stagger consecutive planes by a cache line to avoid set conflicts.
    const int length, planes;
    std::vector<u8> data;
    std::vector<std::vector<Prime>> primes;
    alignas(64) int counts[Batch];
    explicit Sieve(int n) : length(n), planes((n+7)/8),
        data(size_t(Stride)*planes+Tail), primes(planes) {}
    void add(int q,const u16* starts) {
        assert(0<q && q<=Tail);
        const int n=length;
        for(int i=0;i<n;i+=8){
            Prime p{u16(q),u16(Batch%q),{}};
            for(int j=0;j<8 && j+i<n;j++) {
                assert(starts[i+j]<q);
                p.k[j]=starts[i+j];
            }
            primes[i/8].push_back(p);
        }
    }

    void run() {

        for(int j=0;j<planes;j++){
            u8* a=data.data()+Stride*j;
            memset(a,0,Batch);
            for(auto& p:primes[j]){
                const Prime saved=p;
                const int q=saved.q;
                // Last mark can cross the plane boundary by at most q-1.
                // The next plane is cleared just before use. Extra bytes at
                // the end keep all writes in bounds, even on the last plane.
                int k=0;
                while(k+q<Batch){
                    saved.mark(a+k);
                    saved.mark(a+k+q);
                    k+=2*q;
                }
                if(k<Batch) saved.mark(a+k);
                for(int h=0;h<8;h++){
                    int t=saved.k[h]-saved.rem;
                    p.k[h]=t<0?t+q:t;
                }
            }
            if(8*j+8>length){
                u8 valid=(1<<(length-8*j))-1;
                for(int i=0;i<Batch;i++)a[i]&=valid;
            }
        }
        // Accumulate at most 24 planes per byte subtotal, then widen.
        for(int i=0;i<Batch;i+=64){
            __m512i totals[4]={};
            for(int start=0;start<planes;start+=24){
                __m512i t=_mm512_setzero_si512();
                for(int j=start;j<std::min(planes,start+24);j++)
                    t=_mm512_add_epi8(t,_mm512_popcnt_epi8(
                        _mm512_loadu_si512(data.data()+Stride*j+i)));
                totals[0]=_mm512_add_epi32(totals[0],_mm512_cvtepu8_epi32(_mm512_extracti32x4_epi32(t,0)));
                totals[1]=_mm512_add_epi32(totals[1],_mm512_cvtepu8_epi32(_mm512_extracti32x4_epi32(t,1)));
                totals[2]=_mm512_add_epi32(totals[2],_mm512_cvtepu8_epi32(_mm512_extracti32x4_epi32(t,2)));
                totals[3]=_mm512_add_epi32(totals[3],_mm512_cvtepu8_epi32(_mm512_extracti32x4_epi32(t,3)));
            }
            for(int k=0;k<4;k++)_mm512_store_si512(counts+i+16*k,totals[k]);
        }
    }

    // Return the first unstruck index in [cursor, end), advancing the
    // cursor. Only load the planes visited by the screening loop.
    inline int next(int row,int& cursor,int end) const {
        while(cursor<end){
            int plane=cursor/8;
            unsigned m=(~unsigned(data[Stride*plane+row]) & 255u) & (~0u<<(cursor%8));
            if(m){
                int idx=8*plane+__builtin_ctz(m);
                cursor=idx+1;
                return idx<end ? idx : -1;
            }
            cursor=(plane+1)*8;
        }
        return -1;
    }
};
}
