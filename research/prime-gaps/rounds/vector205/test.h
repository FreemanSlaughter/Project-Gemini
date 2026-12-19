#pragma once
#include <immintrin.h>
#include <stdint.h>

// Eight independent base-2 Fermat screens on AVX-512F/DQ/IFMA.
// Inputs are odd, 1<n<2^205. Check all survivors with stronger tests.
namespace gapvec4 {
using V = __m512i;
inline V low(V add,V a,V b) { return _mm512_madd52lo_epu64(add,a,b); }
inline V high(V add,V a,V b) { return _mm512_madd52hi_epu64(add,a,b); }
inline V cons(long long c) { return _mm512_set1_epi64(c); }
inline V shr(V a) { return _mm512_srli_epi64(a,52); }
inline V keep(V a) { return a & cons((1LL<<52)-1); }
struct Mod { V a,b,c,d,inv; };
struct Value { V x,y,z,w; };

// B = 2^52, R = B^4. Cancel one low column by adding a multiple
// of n. The low 52 bits of q*n are -u0 mod B, hence ceil(u0/B).
inline __attribute__((always_inline))
void cancel(const Mod& n,V u0,V& u1,V& u2,V& u3,V& u4) {
    V q=low(cons(0),u0,n.inv);
    V c=shr(u0+cons((1LL<<52)-1));
    u1=high(c,q,n.a)+low(u1,q,n.b);
    u2=high(u2,q,n.b)+low(cons(0),q,n.c);
    u3=high(u3,q,n.c)+low(cons(0),q,n.d);
    u4=high(u4,q,n.d);
}
inline __attribute__((always_inline))
Value reduce(const Mod& n,V a,V b,V c,V d,V e,V f,V g,V h) {
    cancel(n,a,b,c,d,e);
    cancel(n,b,c,d,e,f);
    cancel(n,c,d,e,f,g);
    cancel(n,d,e,f,g,h);
    f+=shr(e);
    g+=shr(f);
    h+=shr(g);
    return {keep(e),keep(f),keep(g),h};
}
inline V twice(V x,__mmask8 bit) { return _mm512_mask_add_epi64(x,bit,x,x); }
inline __attribute__((always_inline))
Value step(const Mod& n,Value v,__mmask8 bit) {
    V x=v.x,y=v.y,z=v.z,w=v.w,u=cons(0);
    V a=low(u,x,x);
    V b=high(u,x,x)+(low(u,x,y)<<1);
    V c=low(u,y,y)+((high(u,x,y)+low(u,x,z))<<1);
    V d=high(u,y,y)+((high(u,x,z)+low(u,y,z)+low(u,x,w))<<1);
    V e=low(u,z,z)+((high(u,y,z)+high(u,x,w)+low(u,y,w))<<1);
    V f=high(u,z,z)+((high(u,y,w)+low(u,z,w))<<1);
    V g=low(u,w,w)+(high(u,z,w)<<1);
    V h=high(u,w,w);
    return reduce(n,twice(a,bit),twice(b,bit),twice(c,bit),twice(d,bit),
                    twice(e,bit),twice(f,bit),twice(g,bit),twice(h,bit));
}

inline unsigned test(const Mod& n,V a,V b,V c,V d) {
    V u=cons(0), one=cons(1);
    // The signed exponent 1-n has a prefix in [-128,-1]. Representing
    // that power in Montgomery form takes just a shift.
    V e0=one-a;
    V e1=~b+_mm512_maskz_set1_epi64(_mm512_cmpeq_epi64_mask(e0,u),1);
    V e2=~c+_mm512_maskz_set1_epi64(_mm512_cmpeq_epi64_mask(e0|e1,u),1);
    V e3=~d+_mm512_maskz_set1_epi64(_mm512_cmpeq_epi64_mask(e0|e1|e2,u),1);
    V power=cons(208)+_mm512_srai_epi64(e3,6);
    Value x={u,keep(_mm512_sllv_epi64(one,power-cons(52))),
              keep(_mm512_sllv_epi64(one,power-cons(104))),
              _mm512_sllv_epi64(one,power-cons(156))};
    // n<R/8. For x<=R/4 the next residue is <2*x*x/R+n<=R/4.
    // An initial R/2 stays at R/2 or becomes R/4 exactly.
    for(int j=3;j>=0;--j){
        V bits=j==3?_mm512_slli_epi64(e3,58):j==2?e2:j==1?e1:e0;
        for(int i=(j==3?6:64);i>0;--i){
            x=step(n,x,_mm512_movepi64_mask(bits));
            bits=_mm512_slli_epi64(bits,1);
        }
    }
    // The decoded integer is in [0,n]. Check equality to 1.
    Value y=reduce(n,x.x,x.y,x.z,x.w,u,u,u,u);
    return _mm512_cmpeq_epi64_mask((y.x^one)|y.y|y.z|y.w,u);
}
}
inline unsigned fermat8(const uint64_t a[8][4]) {
    using namespace gapvec4;
    const V idx=_mm512_set_epi64(28,24,20,16,12,8,4,0);
    V lo=_mm512_i64gather_epi64(idx,&a[0][0],8);
    V mid=_mm512_i64gather_epi64(idx,&a[0][1],8);
    V upper=_mm512_i64gather_epi64(idx,&a[0][2],8);
    V hi=_mm512_i64gather_epi64(idx,&a[0][3],8);
    // (3*n) XOR 2 is an inverse modulo 32. Lift via Newton's formula.
    V z=cons(0)-((lo+lo+lo)^cons(2));
    for(int i=0;i<4;++i) z=low(cons(0),z,low(cons(2),lo,z));
    Mod n{keep(lo),keep(_mm512_srli_epi64(lo,52)|_mm512_slli_epi64(mid,12)),
          keep(_mm512_srli_epi64(mid,40)|_mm512_slli_epi64(upper,24)),
          _mm512_srli_epi64(upper,28)|_mm512_slli_epi64(hi,36),z};
    return test(n,lo,mid,upper,hi);
}
