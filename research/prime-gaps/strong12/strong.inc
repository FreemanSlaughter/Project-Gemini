// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Montgomery squaring by subtracting a multiple of the odd input, R=2^104.
struct StrongMod:Mod {
    V positive,second;
    inline void setup(){
        positive=same(0)-inv;
        // The high limb of n * positive, where its low limb is 1.
        V high=_mm512_madd52hi_epu64(lo(positive,b),positive,a);
        second=lo(high,inv);
    }
    explicit StrongMod(U n):Mod(n){setup();}
    StrongMod(V x,V y):Mod(x,y){setup();}
    inline Pair square(Pair p)const{
        V x=p.x,y=p.y;
        V xy=lo(x,y),carry=hi(x,y);
        V h=_mm512_madd52hi_epu64(xy+xy,x,x),l=lo(x,x);
        V z0=_mm512_madd52lo_epu64(carry+carry,y,y);
        V q0=lo(l,positive);
        V mid=h-_mm512_madd52hi_epu64(lo(q0,b),q0,a);
#ifdef PARALLEL_INVERSE
        V q1=_mm512_madd52hi_epu64(_mm512_madd52lo_epu64(lo(l,second),h,positive),l,positive);
#else
        V q1=lo(mid,positive);
#endif
        V z1=z0+a-hi(q0,b)+_mm512_srai_epi64(mid,52);
        V z=z1-_mm512_madd52hi_epu64(lo(q1,b),q1,a);
        return {z&same(mask),b-hi(q1,b)+_mm512_srai_epi64(z,52)};
    }
};
