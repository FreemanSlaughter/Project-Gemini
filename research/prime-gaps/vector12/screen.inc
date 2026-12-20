// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
static inline unsigned fermat(const U (&n)[8]){
    if((n[0]>>64)!=7)return original_fermat(n);
    alignas(64) L lows[8], highs[8], exps[8];
    for(int j=0;j<8;j++){
        if(((n[j]-2)>>61)!=63 || n[j]>=U(1)<<67)return original_fermat(n);
        lows[j]=L(n[j])&mask;
        highs[j]=n[j]>>52;
        exps[j]=L(1-n[j])<<3;
    }
    V a=_mm512_load_si512(lows),b=_mm512_load_si512(highs),e=_mm512_load_si512(exps);
    const V one=same(1);
    Mod m(a,b);
    V inv0=m.inv;
    V inv1=lo(_mm512_madd52lo_epu64(hi(a,inv0),b,inv0)+one,inv0);
    V x=same(1ull<<40),y=same(0);
    #pragma GCC unroll 4
    for(int i=0;i<61;i++){
        V bit=_mm512_srli_epi64(e,63);e+=e;
        V t0=lo(x,x),t1=lo(x,y),t2=hi(x,y);
        t1=_mm512_madd52hi_epu64(t1+t1,x,x);
        t2=_mm512_madd52lo_epu64(t2+t2,y,y);
        V q0=lo(t0,inv0);
        V q1=_mm512_madd52lo_epu64(hi(t0,inv0)+lo(t0,inv1),t1,inv0);
        V v=_mm512_madd52lo_epu64(_mm512_madd52hi_epu64(t1,q0,a),q0,b);
        V carry=shr(v+same(mask)+shr(t0+same(mask)));
        V p=_mm512_madd52hi_epu64(t2,q0,b);
        V z=_mm512_madd52lo_epu64(p,q1,b)+hi(q1,a)+carry;
        x=_mm512_sllv_epi64(z,bit);
        y=_mm512_sllv_epi64(hi(q1,b),bit)+shr(x);

    }
    auto q=m.reduce(x&same(mask),y,same(0));
    V t=a+one;
    unsigned is1=q.eq(1);
    unsigned plus=_mm512_cmpeq_epi64_mask(q.x,t&same(mask)) &
                  _mm512_cmpeq_epi64_mask(q.y,b+shr(t));
    return is1|plus;
}
