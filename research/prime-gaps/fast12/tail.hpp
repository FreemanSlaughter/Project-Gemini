// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Indexed by the remainder of the first possible endpoint. Set bits run backwards.
struct Filter {
    static constexpr unsigned span=8388608;
    struct Slot { unsigned top=0; L avail=0; bool valid=false; };
    Slot cache[8];
    U start=0;
    struct Mask {
        unsigned q,phase;
        std::vector<L> ok;
        explicit Mask(unsigned p):q(p),phase(0),ok(p,~L(0)){
            for(unsigned i=0;i<64;++i)ok[(2*i)%p]^=L(1)<<i;
        }
    };
    std::vector<Mask> masks;
    Filter(){
        for(unsigned p=3;p<=TAIL_CUTOFF;p+=2){
            bool good=true;
            for(unsigned j=3;j*j<=p;j+=2)if(!(p%j)){good=false;break;}
            if(good)masks.emplace_back(p);
        }
    }
    void prepare(U anchor){
        start=anchor;
        for(auto &m:masks)m.phase=anchor%m.q;
        for(auto &lane:cache)lane.valid=false;
    }
    inline L mask(unsigned off) const {
        L r=~L(0);
        // TABLES
        return r;
    }
    inline U latest(U old,U limit,int lane){
        if(limit<=old)return 0;
        auto &z=cache[lane];
        unsigned pos=unsigned(limit-start);
        while(true){
            if(!z.valid || unsigned(z.top-pos)>=128){
                z={pos,mask(pos),true};
            }
            L w=z.avail&(~L(0)<<((z.top-pos)/2));
            if(w){
                unsigned back=__builtin_ctzll(w)*2;
                if(back>z.top)return 0;
                U next=start+(z.top-back);
                return next>old ? next : 0;
            }
            if(z.top<128||start+(z.top-128)<=old)return 0;
            pos=z.top-128;
        }
    }
};
