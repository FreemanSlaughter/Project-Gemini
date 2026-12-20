// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#pragma once
#include <immintrin.h>
#include <cstdint>

// Eight independent base-2 Fermat screens for odd 1<n<2^621.
// Row i is little-endian in ten 64-bit words. Result bit i means
// 2^(n-1) = 1 mod n. A positive test still needs a stronger check.
namespace gapvec621 {
using V = __m512i;
constexpr int L=12;
inline V low(V r,V a,V b) {return _mm512_madd52lo_epu64(r,a,b);}
inline V high(V r,V a,V b) {return _mm512_madd52hi_epu64(r,a,b);}
inline V cons(long long k) {return _mm512_set1_epi64(k);}
inline V mask52() {return cons((1LL<<52)-1);}
inline V carry(V a) {return _mm512_srli_epi64(a,52);}
struct Mod { V n[L]; V inv; };
struct Value { V x[L]; };

// B=2^52. Cancel twelve low columns by adding multiples of n.
// The extra carry from the low product is ceil(column/B).
inline __attribute__((always_inline))
void reduce(const Mod& m, V* t, Value& x){
    #pragma GCC unroll 12
    for(int i=0;i<L;i++){
        V q=low(cons(0),t[i],m.inv);
        V c=carry(t[i]+mask52());
        t[i+1]=high(c,q,m.n[0])+low(t[i+1],q,m.n[1]);
        #pragma GCC unroll 10
        for(int j=2;j<L;j++)
            t[i+j]=high(low(t[i+j],q,m.n[j]),q,m.n[j-1]);
        t[i+L]=high(t[i+L],q,m.n[L-1]);
    }
    #pragma GCC unroll 11
    for(int i=0;i<L-1;i++){
        x.x[i]=t[L+i]&mask52();
        t[L+i+1]+=carry(t[L+i]);
    }
    x.x[L-1]=t[2*L-1];
}

inline __attribute__((always_inline))
void step(const Mod& m,Value& x,__mmask8 bit){
    V t[2*L]={};
    // Off-diagonal products enter twice, diagonal products once.
    #pragma GCC unroll 11
    for(int i=0;i<L-1;i++){
        #pragma GCC unroll 11
        for(int j=i+1;j<L;j++){
            t[i+j]=low(t[i+j],x.x[i],x.x[j]);
            t[i+j+1]=high(t[i+j+1],x.x[i],x.x[j]);
        }
    }
    #pragma GCC unroll 12
    for(int i=0;i<L;i++){
        V a=low(t[2*i]+t[2*i],x.x[i],x.x[i]);
        V b=high(t[2*i+1]+t[2*i+1],x.x[i],x.x[i]);
        t[2*i]=_mm512_mask_add_epi64(a,bit,a,a);
        t[2*i+1]=_mm512_mask_add_epi64(b,bit,b,b);
    }
    reduce(m,t,x);
}

inline unsigned screen(const uint64_t a[8][10]){
    V words[10],e[10],u=cons(0),one=cons(1);
    const V idx=_mm512_set_epi64(70,60,50,40,30,20,10,0);
    #pragma GCC unroll 10
    for(int i=0;i<10;i++) words[i]=_mm512_i64gather_epi64(idx,&a[0][i],8);
    Mod m;
    for(int i=0;i<L;i++){
        int j=(i*52)/64,b=(i*52)%64;
        V v=_mm512_srlv_epi64(words[j],cons(b));
        if(b>12)v|=_mm512_sllv_epi64(words[j+1],cons(64-b));
        m.n[i]=v&mask52();
    }
    // Lift the inverse of -n modulo 32 to 52 bits.
    V z=u-((words[0]+words[0]+words[0])^cons(2));
    for(int j=0;j<4;j++)z=low(u,z,low(cons(2),words[0],z));
    m.inv=z;
    // Signed exponent 1-n. Its prefix floor((1-n)/2^612) lies in
    // [-512,-1], so the initial Montgomery representation is one bit.
    e[0]=one-words[0];
    auto clear=_mm512_cmpeq_epi64_mask(e[0],u);
    for(int j=1;j<10;j++){
        e[j]=_mm512_mask_add_epi64(~words[j],clear,~words[j],one);
        clear&=_mm512_cmpeq_epi64_mask(e[j],u);
    }
    V prefix=_mm512_srai_epi64(e[9],36);
    Value x;
    for(int j=0;j<L;j++)
        x.x[j]=_mm512_sllv_epi64(one,prefix+cons(624-52*j))&mask52();
    // With R=2^624, n<R/8. For x<=R/4 a step gives
    // y<2*x*x/R+n<=R/4. Initial R/2 stays R/2 or becomes R/4.
    e[9]=_mm512_slli_epi64(e[9],28);
    for(int j=9;j>=0;--j){
        V bits=e[j];
        for(int i=(j==9?36:64);i>0;--i){
            step(m,x,_mm512_movepi64_mask(bits));
            bits=_mm512_slli_epi64(bits,1);
        }
    }
    V t[2*L]={};
    for(int i=0;i<L;i++)t[i]=x.x[i];
    reduce(m,t,x);
    V bad=x.x[0]^one;
    for(int i=1;i<L;i++)bad|=x.x[i];
    return _mm512_cmpeq_epi64_mask(bad,u);
}
}
inline unsigned fermat8(const uint64_t a[8][10]) {return gapvec621::screen(a);}
