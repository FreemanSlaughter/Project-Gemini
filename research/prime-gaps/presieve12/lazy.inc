// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#ifndef SIEVE_BOUND
#define SIEVE_BOUND 4093
#endif
#ifndef WORDS
#define WORDS 65536
#endif
#ifndef COARSE_LIMIT
#define COARSE_LIMIT 103
#endif
// Periodic masks for consecutive odd candidates. Each period is measured in words.
struct Wheel {
    unsigned mod;
    std::vector<L> table;
    Wheel(unsigned a,unsigned b):mod(a*b),table(mod,~L(0)){
        for(unsigned p=3;p<=mod;p+=2)if(mod%p==0)
            for(unsigned i=0;i<64*mod;i+=p)table[i/64]&=~(L(1)<<(i%64));
    }
    void write(L *words,int n,U start,bool init) const{
        unsigned i=start%mod;
        for(int k=0;k<7;k++)i=(i+(i&1)*mod)>>1;
        while(n){
            int count=std::min(n,int(mod-i));
            if(init)std::memcpy(words,table.data()+i,count*8);
            else for(int j=0;j<count;j++) words[j]&=table[i+j];
            words+=count;n-=count;i=0;
        }
    }
};
struct Filter {
    static constexpr int words=WORDS;
    static constexpr unsigned span=128*words;
    struct alignas(64) Group {
        uint16_t inv[32]={},maxq[32]={},p[32]={},increment[32]={};
    };
    std::vector<Wheel> small;
    std::vector<int> primes;
    std::vector<Group> groups;
    static constexpr unsigned shift=15;
    static constexpr unsigned step=1<<shift;
    static constexpr unsigned strips=(64*words+step-1)/step;
    std::vector<uint16_t> bias;
    std::array<L,words> data;
    U start=0;
    Filter(){
        std::vector<int> head;
        static_assert(COARSE_LIMIT>=11&&COARSE_LIMIT<SIEVE_BOUND&&SIEVE_BOUND<=32767);
        static_assert(COARSE_LIMIT<=241,"Periodic masks sized for small primes");
        small.emplace_back(3*5*7*11,1);
        for(int q=13;q<=SIEVE_BOUND;q+=2){
            bool p=true;
            for(int k=3;k*k<=q;k+=2)if(q%k==0){p=false;break;}
            if(p)(q<=COARSE_LIMIT?head:primes).push_back(q);
        }
        for(size_t j=0;j<head.size();j+=2)
            small.emplace_back(head[j],j+1<head.size()?head[j+1]:1);
        groups.resize((primes.size()+31)/32);
        bias.resize(groups.size()*32*strips);
        for(unsigned j=0;j<groups.size()*32;++j){
            auto &g=groups[j/32];
            unsigned p=primes[std::min(size_t(j),primes.size()-1)];
            uint32_t v=(3*p)^2;
            for(int k=0;k<3;k++)v*=2-p*v;
            g.inv[j%32]=v;
            g.maxq[j%32]=UINT16_MAX/p;
            g.p[j%32]=p; g.increment[j%32]=step%p;
        }
    }
    void prepare(U first){
        start=first;
        for(auto &w:small)w.write(data.data(),words,start,&w==small.data());
        const int pitch=groups.size()*32;
        for(int j=0;j<pitch;++j){
            unsigned p=primes[std::min(size_t(j),primes.size()-1)];
            unsigned b=first%p;b=(b+(b&1)*p)>>1;
            bias[j]=b;
        }
        // Form the bias terms for all non-overlapping strips. Modular addition
        // cannot wrap because x+increment <= 2*(p-1) < 65536.
        for(unsigned j=0;j<groups.size();j++){
            const Group &g=groups[j];
            V x=_mm512_loadu_si512(&bias[32*j]);
            V increment=_mm512_load_si512(g.increment);
            V p=_mm512_load_si512(g.p);
            V v=_mm512_load_si512(g.inv);
            for(unsigned k=0;k<strips;k++){
                _mm512_storeu_si512(&bias[32*j+k*pitch],_mm512_mullo_epi16(x,v));
                x=_mm512_add_epi16(x,increment);
                x=_mm512_min_epu16(x,_mm512_sub_epi16(x,p));
            }
        }
    }
    // For i = j*step + r, let b = first/2 + j*step (mod p).
    // Then p divides first + 2*i exactly when r+b is a multiple of p.
    // 0 <= r+b < 65536. Multiplication by p^-1 modulo 65536 gives
    // the exact quotient precisely when the result is <= floor(65535/p).
    inline bool divides(unsigned i) const {
        V index=_mm512_set1_epi16(i&(step-1));
        const uint16_t *b=&bias[32*groups.size()*(i>>shift)];
        for(auto &g:groups){
            V t=_mm512_mullo_epi16(index,_mm512_load_si512(g.inv));
            t=_mm512_add_epi16(t,_mm512_loadu_si512(b));
            if(_mm512_cmple_epu16_mask(t,_mm512_load_si512(g.maxq)))return true;
            b+=32;
        }
        return false;
    }
    U latest(U old,U limit){
        if(limit<=old)return 0;
        unsigned off=(limit-start)>>1;
        int j=off/64;
        L w=data[j]&(~L(0)>>(63-(off%64)));
        for(;;){
            while(!w){if(--j<0)return 0;w=data[j];}
            unsigned k=63-__builtin_clzll(w);
            unsigned index=j*64+k;
            U next=start+2*index;
            if(next<=old)return 0;
            if(!divides(index))return next;
            w^=L(1)<<k;
        }
    }
};
