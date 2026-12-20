// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Independent fast-screen states for the two intact eight-strip blocks.
struct State {
    V a,b,e,inv0,inv1,x,y;
    inline void init(const U (&n)[8]) {
        alignas(64) L lows[8], highs[8], exps[8];
        for(int j=0;j<8;j++){
            lows[j]=L(n[j])&mask;
            highs[j]=n[j]>>52;
            exps[j]=L(1-n[j])<<3;
        }
        a=_mm512_load_si512(lows);
        b=_mm512_load_si512(highs);
        e=_mm512_load_si512(exps);
        Mod m(a,b);
        inv0=m.inv;
        inv1=lo(_mm512_madd52lo_epu64(hi(a,inv0),b,inv0)+same(1),inv0);
        x=same(1ull<<40);
        y=same(0);
    }
    inline void square(){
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
    inline unsigned match()const{
        Mod m(a,b);
        m.inv=inv0;
        auto q=m.reduce(x&same(mask),y,same(0));
        V t=a+same(1);
        unsigned plus=_mm512_cmpeq_epi64_mask(q.x,t&same(mask)) &
                      _mm512_cmpeq_epi64_mask(q.y,b+shr(t));
        return q.eq(1)|plus;
    }
};
static inline unsigned interleave(const U (&n)[2][8],unsigned active) {
    if(!(active&255))return fermat(n[1])<<8;
    if(!(active&65280))return fermat(n[0]);
    for(auto &batch:n)for(U value:batch)
        if(((value-2)>>61)!=63 || value>=U(1)<<67)
            return fermat(n[0])|(fermat(n[1])<<8);
    State p,q;
    p.init(n[0]);q.init(n[1]);
    #pragma GCC unroll 2
    for(int i=0;i<61;i++){
        p.square();
        q.square();
    }
    return p.match()|(q.match()<<8);
}
