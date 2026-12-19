#pragma once
#include <immintrin.h>
#include <stdint.h>
#include <cstring>

// Eight parallel base-2 Fermat tests. Requires AVX-512F/DQ/IFMA, C++17.
// Input lanes are odd n > 1, n < 2^154, least significant word first.
// Passing this test does not prove primality. The caller must check survivors.
namespace gapvec {
using V = __m512i;
inline V low(V add, V a,V b) {return _mm512_madd52lo_epu64(add,a,b);}
inline V high(V add,V a,V b) {return _mm512_madd52hi_epu64(add,a,b);}
inline V cons(long long c) {return _mm512_set1_epi64(c);}
inline V shr(V a) {return _mm512_srli_epi64(a,52);}
inline V keep(V a) {return a & cons((1LL<<52)-1);}
struct Mod { V a,b,c,z; };
struct Value {V x,y,z;};
// B = 2^52, R = B^3. Montgomery cancellation of least-significant
// column u0. low(q*a) = -u0 mod B, so the low carry is ceil(u0/B).
inline __attribute__((always_inline))
void cancel(const Mod& n,V u0,V& u1,V& u2,V& u3) {
    V q=low(cons(0),u0,n.z);
    V c=shr(u0+cons((1LL<<52)-1));
    u1=high(c,q,n.a)+low(u1,q,n.b);
    u2=high(u2,q,n.b)+low(cons(0),q,n.c);
    u3=high(u3,q,n.c);
}
template<bool full>
inline __attribute__((always_inline))
Value reduce(const Mod& n,V a,V b,V c,V d,V e,V f) {
    cancel(n,a,b,c,d);
    cancel(n,b,c,d,e);
    cancel(n,c,d,e,f);
    e+=shr(d);
    f+=shr(e);
    if constexpr(full){
        // If 2*x^2/R+n reaches R/2, subtract n to stay within R/2.
        __mmask8 big=_mm512_cmpge_epu64_mask(f,cons(1LL<<51));
        d=_mm512_mask_sub_epi64(keep(d),big,keep(d),n.a);
        e=_mm512_mask_sub_epi64(keep(e),big,keep(e),n.b)+_mm512_srai_epi64(d,52);
        f=_mm512_mask_sub_epi64(f,big,f,n.c)+_mm512_srai_epi64(e,52);
    }
    return {keep(d),keep(e),f};
}
inline V twice(V x,__mmask8 bit) {return _mm512_mask_add_epi64(x,bit,x,x);}
template<bool full>
inline __attribute__((always_inline))
Value step(const Mod& n,Value v,__mmask8 bit) {
    V x=v.x,y=v.y,z=v.z,u=cons(0);
    V a=low(u,x,x);
    V b=high(u,x,x)+(low(u,x,y)<<1);
    V c=low(u,y,y)+((high(u,x,y)+low(u,x,z))<<1);
    V d=high(u,y,y)+((high(u,x,z)+low(u,y,z))<<1);
    V e=low(u,z,z)+(high(u,y,z)<<1);
    V f=high(u,z,z);
    return reduce<full>(n,twice(a,bit),twice(b,bit),twice(c,bit),twice(d,bit),twice(e,bit),twice(f,bit));
}
template<bool full>
inline unsigned test(const Mod& n,V a,V b,V c) {
    // Use the signed exponent 1-n. In Montgomery form its top prefix
    // is exactly a power of two, so R mod n need not be computed.
    V e0=cons(1)-a;
    V e1=~b+_mm512_maskz_set1_epi64(_mm512_cmpeq_epi64_mask(e0,cons(0)),1);
    V e2=~c+_mm512_maskz_set1_epi64(_mm512_cmpeq_epi64_mask(e0|e1,cons(0)),1);
    V power=cons(156)+_mm512_srai_epi64(e2,19);
    Value x={_mm512_sllv_epi64(cons(1),power),_mm512_sllv_epi64(cons(1),power-cons(52)),_mm512_sllv_epi64(cons(1),power-cons(104))};
    x.x=keep(x.x); x.y=keep(x.y);
    // In the fast path n<R/8. Starting from x<=R/4, each new
    // residue is <2*x*x/R+n<=R/4. An initial x=R/2 stays there
    // exactly on a 1-bit or transitions to R/4 on a 0-bit.
    for(int i=0;i<147;++i){
        V exponent=i<19?(e2<<45):(i<83?e1:e0);
        int bit=i<19?i:i<83?i-19:i-83;
        x=step<full>(n,x,_mm512_movepi64_mask(_mm512_sllv_epi64(exponent,cons(bit))));
    }
    // A final division by R gives an integer in [0,n], so testing
    // equality to 1 is unambiguous for n>1.
    V u=cons(0);
    Value y=reduce<false>(n,x.x,x.y,x.z,u,u,u);
    return _mm512_cmpeq_epi64_mask((y.x^cons(1))|y.y|y.z,u);
}
}
inline unsigned fermat8(const uint64_t a[8][3]) {
    using namespace gapvec;
    const V idx=_mm512_set_epi64(21,18,15,12,9,6,3,0);
    V lo=_mm512_i64gather_epi64(idx,&a[0][0],8);
    V mid=_mm512_i64gather_epi64(idx,&a[0][1],8);
    V hi=_mm512_i64gather_epi64(idx,&a[0][2],8);
    // Newton lifting of -n^{-1} modulo 2^52.
    V z=cons(0)-lo;
    for(int i=0;i<4;++i) z=low(cons(0),z,low(cons(2),lo,z));
    z=low(cons(0),z,low(cons(2),lo,z));
    Mod n{keep(lo),keep(_mm512_srli_epi64(lo,52)|(mid<<12)),_mm512_srli_epi64(mid,40)|(hi<<24),z};
    return _mm512_cmpge_epu64_mask(hi,cons(1LL<<25))
        ? test<true>(n,lo,mid,hi) : test<false>(n,lo,mid,hi);
}
