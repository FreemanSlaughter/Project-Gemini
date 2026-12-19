#pragma once
#include <cassert>
#include <cstdint>
#include <cstring>
#include <immintrin.h>
#include <vector>

// A plane holds one group of eight offsets in each of 16,384 windows.
// All strikes for a group touch only a 16 KiB block plus a short guard.
namespace gapplane154 {
constexpr int Batch=16384, Planes=40, Tail=7000;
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
    alignas(64) u8 data[Batch*Planes+Tail]={};
    alignas(64) u16 counts[Batch];
    std::vector<Prime> primes[Planes];
    int length=0;
    void add(int q,int n,const u16* starts) {
        assert(0<q && q<=Tail && n>256 && n<=Planes*8 && (length==0 || n==length));
        length=n;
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
        const int planes=(length+7)/8;
        for(int j=0;j<planes;j++){
            u8* a=data+Batch*j;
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
        // At most 24 planes per subtotal, so each byte holds at most 192.
        for(int i=0;i<Batch;i+=64){
            __m512i r=_mm512_setzero_si512(), s=r;
            for(int j=0;j<24;j++)
                r=_mm512_add_epi8(r,_mm512_popcnt_epi8(_mm512_load_si512(data+Batch*j+i)));
            for(int j=24;j<planes;j++)
                s=_mm512_add_epi8(s,_mm512_popcnt_epi8(_mm512_load_si512(data+Batch*j+i)));
            auto lo=[](__m512i a){return _mm512_cvtepu8_epi16(_mm512_castsi512_si256(a));};
            auto hi=[](__m512i a){return _mm512_cvtepu8_epi16(_mm512_extracti64x4_epi64(a,1));};
            _mm512_store_si512(counts+i,_mm512_add_epi16(lo(r),lo(s)));
            _mm512_store_si512(counts+i+32,_mm512_add_epi16(hi(r),hi(s)));
        }
    }
    inline void get(int row, uint64_t* out)const{
        auto bytes=reinterpret_cast<u8*>(out);
        memset(bytes,0,Planes);
        for(int i=0;i*8<length;i++)bytes[i]=data[i*Batch+row];
    }
};
}
