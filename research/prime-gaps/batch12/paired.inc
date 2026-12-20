// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Confirm paired candidates using three AVX-512 vectors holding 24 strong tests.
// Two 52-bit limbs, R = 2^104. Subtract (x*x/n mod R)*n,
// divide the result by R and add n to put it in (0, 2*n).
struct BatchMod {
    V a,b,inv;
    explicit BatchMod(const Mod& m):a(m.a),b(m.b),inv(same(0)-m.inv){}
    inline Pair square(Pair p)const{
        V x=p.x,y=p.y;
        V xy=lo(x,y),carry=hi(x,y);
        V h=_mm512_madd52hi_epu64(xy+xy,x,x),l=lo(x,x);
        V upper=_mm512_madd52lo_epu64(carry+carry,y,y);
        V q0=lo(l,inv);
        V mid=h-_mm512_madd52hi_epu64(lo(q0,b),q0,a);
        V q1=lo(mid,inv);
        V base=upper+a-hi(q0,b)+_mm512_srai_epi64(mid,52);
        V z=base-_mm512_madd52hi_epu64(lo(q1,b),q1,a);
        return {z&same(mask),b-hi(q1,b)+_mm512_srai_epi64(z,52)};
    }
};
static inline V upper(V a,V b){return _mm512_mask_blend_epi64(240,a,b);}
static inline unsigned initial(const Mod &m,const Pair &x,U n){
    Pair p=m.reduce(x.x,x.y,same(0));
    return p.eq(1)|p.eq(n+1)|p.eq(n-1)|p.eq(2*n-1);
}
static inline unsigned extra(const Pair &p,U n,U r){
    return p.eq(n-r)|p.eq(2*n-r);
}
static __attribute__((noinline)) bool together(U n,U v){
    const unsigned s=trailing(n-1);
    const U d=(n-1)>>s,e=(v-1)>>s;
    if(s!=trailing(v-1)||top(d)!=top(e))return test(n)&&test(v);
    const U r=(U(1)<<104)%n,u=(U(1)<<104)%v;
    Mod a(n),b(v),c(upper(a.a,b.a),upper(a.b,b.b));
    BatchMod an(a),bn(b),cn(c);
    const V low=_mm512_setr_epi64(2,3,5,7,11,13,17,19);
    const V high=_mm512_setr_epi64(23,29,31,37,23,29,31,37);
    Pair p=Pair::from(r),q=Pair::from(u),z={upper(p.x,q.x),upper(p.y,q.y)};
    p.multiply(low);q.multiply(low);z.multiply(high);
    // Use the common leading exponent bits, then split by lane.
    int bit=top(d)-1;
    const int last=d==e?-1:top(d^e);
    for(;bit>last;--bit){
        p=an.square(p);q=bn.square(q);z=cn.square(z);
        if((d>>bit)&1){p.multiply(low);q.multiply(low);z.multiply(high);}
    }
    for(;bit>=0;--bit){
        p=an.square(p);q=bn.square(q);z=cn.square(z);
        unsigned m1=0u-unsigned((d>>bit)&1),m2=0u-unsigned((e>>bit)&1);
        V l=_mm512_mask_blend_epi64(m1,same(1),low);
        V h=_mm512_mask_blend_epi64(m2,same(1),low);
        V k=_mm512_mask_blend_epi64((m1&15)|(m2&240),same(1),high);
        p.multiply(l);q.multiply(h);z.multiply(k);
    }
    // The lower four lanes of z belong to n, the upper four to v.
    unsigned px=initial(a,p,n),qx=initial(b,q,v);
    unsigned zx=(initial(c,z,n)&15)|(initial(c,z,v)&240);
    for(unsigned j=1;j<s&&(px&qx&zx)!=255;j++){
        p=an.square(p);q=bn.square(q);z=cn.square(z);
        px|=extra(p,n,r);qx|=extra(q,v,u);
        zx|=(extra(z,n,r)&15)|(extra(z,v,u)&240);
    }
    return (px&qx&zx)==255;
}

struct Confirm {
    // Any odd candidate below 2^70 has v2(n-1) in [1,69].
    U pending[70]={};
    inline bool add(U n){
        unsigned i=trailing(n-1);
        U p=pending[i];
        if(!p){pending[i]=n;return true;}
        pending[i]=0;
        return together(p,n);
    }
    inline bool complete(){
        for(U n:pending)if(n&&!test(n))return false;
        return true;
    }
};
