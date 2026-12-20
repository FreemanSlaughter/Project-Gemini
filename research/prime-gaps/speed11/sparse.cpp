// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Sparse deterministic prime chains for strict gap searches below 2^70.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <immintrin.h>
#include <iostream>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace sparse {
using U=unsigned __int128;
using L=uint64_t;
using V=__m512i;
constexpr U cap=U(1)<<70;
constexpr L mask=(1ull<<52)-1;
static inline V same(L x){return _mm512_set1_epi64(x);}
static inline V lo(V a,V b){return _mm512_madd52lo_epu64(same(0),a,b);}
static inline V hi(V a,V b){return _mm512_madd52hi_epu64(same(0),a,b);}
static inline V shr(V a){return _mm512_srli_epi64(a,52);}
struct Pair {
    V x,y;
    static inline Pair from(U n){return {same(L(n)&mask),same(n>>52)};}
    inline void multiply(V c){y=_mm512_madd52hi_epu64(lo(y,c),x,c);x=lo(x,c);}
    inline unsigned eq(U n)const{
        return _mm512_cmpeq_epi64_mask(x,same(L(n)&mask)) &
               _mm512_cmpeq_epi64_mask(y,same(n>>52));
    }
};
struct Mod {
    V a,b,inv;
    Mod(V x,V y):a(x),b(y) {
        V v=lo(a,same(3))^same(2);
        for(int k=0;k<4;++k)v=lo(v,same(2)-lo(a,v));
        inv=same(0)-v;
    }
    explicit Mod(U n){
        a=same(L(n)&mask);
        b=same(L(n>>52));
        L t=1;
        for(int k=0;k<6;++k)t*=2-L(n)*t;
        inv=same(-t);
    }
    // Base 2^52, R=2^104. For x<74 n, x^2 < nR and x < 2^77.
    // Each reduction subtracts a multiple of n modulo R and returns <2 n.
    inline Pair reduce(V x,V y,V z) const{
        V q=lo(x,inv);
        V u=_mm512_madd52lo_epu64(x,q,a);
        y=_mm512_madd52hi_epu64(y,q,a);
        y=_mm512_madd52lo_epu64(y,q,b)+shr(u);
        z=_mm512_madd52hi_epu64(z,q,b);
        q=lo(y,inv);
        V v=_mm512_madd52lo_epu64(y,q,a);
        z=_mm512_madd52hi_epu64(z,q,a);
        z=_mm512_madd52lo_epu64(z,q,b)+shr(v);
        return {z&same(mask),_mm512_madd52hi_epu64(shr(z),q,b)};
    }
    inline Pair square(Pair p) const{
        V x=p.x,y=p.y;
        V u=lo(x,y),v=hi(x,y);
        return reduce(lo(x,x),_mm512_madd52hi_epu64(u+u,x,x),_mm512_madd52lo_epu64(v+v,y,y));
    }
};
static inline int top(U n){return n>>64?127-__builtin_clzll(n>>64):63-__builtin_clzll(L(n));}
static inline unsigned trailing(U n){return L(n)?__builtin_ctzll(L(n)):64+__builtin_ctzll(n>>64);}
// The first 12 prime bases are deterministic up to the first simultaneous
// strong pseudoprime, 318665857834031151167461 (Sorenson and Webster).
static inline bool test(U n){
    if(n<41 || n>=cap || !(n&1))throw std::range_error("test expects odd 41 <= n < 2^70");
    unsigned s=trailing(n-1); U d=(n-1)>>s;
    U r=(U(1)<<104)%n;
    Mod m(n);
    const V a=_mm512_setr_epi64(2,3,5,7,11,13,17,19),b=_mm512_setr_epi64(23,29,31,37,23,29,31,37);
    Pair p=Pair::from(r),q=p;
    p.multiply(a);q.multiply(b);
    for(int bit=top(d)-1;bit>=0;--bit){
        p=m.square(p);q=m.square(q);
        if((d>>bit)&1){p.multiply(a);q.multiply(b);}
    }
    auto valid=[&](Pair t){
        Pair ordinary=m.reduce(t.x,t.y,same(0));
        unsigned pass=ordinary.eq(1)|ordinary.eq(n+1)|ordinary.eq(n-1)|ordinary.eq(2*n-1);
        for(unsigned i=1;i<s && pass!=255;i++){
            t=m.square(t);
            pass |= t.eq(n-r)|t.eq(2*n-r);
        }
        return pass==255;
    };
    return valid(p)&&valid(q);
}
// Evaluate 2^(1-n) in Montgomery form in eight different moduli. The
// exponent prefix is negative. The first 52-bit pair is a single power
// of two, so the initial Montgomery conversion needs no division.
static inline unsigned fermat(const U (&n)[8]){
    alignas(64) L a[8],b[8],exp[8],shifts[8];
    const int len=top(n[0])-5;
    for(int j=0;j<8;j++){
        a[j]=L(n[j])&mask;
        b[j]=n[j]>>52;
        exp[j]=L(1-n[j])<<(64-len);
        shifts[j]=104-((n[j]-1+(U(1)<<len)-1)>>len);
    }
    V low=_mm512_load_si512(a), high=_mm512_load_si512(b);
    Mod m(low,high);
    V e=_mm512_load_si512(exp), k=_mm512_load_si512(shifts),one=same(1);
    Pair p={_mm512_sllv_epi64(one,k)&same(mask),_mm512_sllv_epi64(one,k-same(52))};
    for(int i=len;i>0;i--){
        V bit=_mm512_srli_epi64(e,63);
        e+=e;
        p=m.square(p);
        p.x=_mm512_sllv_epi64(p.x,bit);
        p.y=_mm512_sllv_epi64(p.y,bit)+shr(p.x);
        p.x &= same(mask);
    }
    auto q=m.reduce(p.x,p.y,same(0));
    V t=low+one;
    unsigned is1=q.eq(1);
    unsigned plus=_mm512_cmpeq_epi64_mask(q.x,t&same(mask)) &
                  _mm512_cmpeq_epi64_mask(q.y,high+shr(t));
    return is1|plus;
}
std::string decimal(U n){
    if(!n)return "0";
    std::string out;
    for(;n;n/=10)out+=char('0'+n%10);
    std::reverse(out.begin(),out.end());
    return out;
}
U parse(const char *s){
    if(!*s)throw std::runtime_error("missing integer");
    U x=0;
    for(;*s;s++){
        if(*s<'0'||*s>'9'||(x=x*10+(*s-'0'))>=cap)throw std::range_error("expected unsigned decimal < 2^70");
    }
    return x;
}
struct Wheel {
    unsigned mod;
    std::vector<L> table;
    explicit Wheel(unsigned m):mod(m),table(m){
        for(unsigned j=0;j<m;j++){
            unsigned x=j*128;
            for(unsigned k=0;k<64;k++,x+=2)if(std::gcd(x,m)==1)table[j]|=L(1)<<k;
        }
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
#ifndef SIEVE_BOUND
#define SIEVE_BOUND 4093
#endif
#ifndef WORDS
#define WORDS 65536
#endif
struct Filter {
    static constexpr int words=WORDS;
    static constexpr unsigned span=128*words;
    std::vector<Wheel> small;
    std::vector<int> primes;
    std::array<L,words> data;
    U start=0;
    Filter(){
        for(unsigned x:{3*5*7*11,13*17,19*23,29*31,37*41,43*47})small.emplace_back(x);
        for(int q=49;q<=SIEVE_BOUND;q+=2){
            bool p=true;
            for(int k=3;k*k<=q;k+=2)if(q%k==0){p=false;break;}
            if(p)primes.push_back(q);
        }
    }
    void prepare(U first){
        start=first;
        for(auto &w:small)w.write(data.data(),words,start,&w==small.data());
        for(int p:primes){
            int j=(p-int(first%p))%p;
            j=(j+(j&1)*p)>>1;
            for(;j<words*64;j+=p)data[j/64]&=~(L(1)<<(j%64));
        }
    }
    U latest(U old,U limit){
        if(limit<=old)return 0;
        unsigned off=(limit-start)>>1;
        int j=off/64;
        L w=data[j]&(~L(0)>>(63-(off%64)));
        while(!w){if(--j<0)return 0;w=data[j];}
        U next=start+2*(j*64+63-__builtin_clzll(w));
        return next<=old?0:next;
    }
};
static inline U nearest(U p,int dir){
    if(!(p&1))p+=dir;
    while(p%3==0||p%5==0||p%7==0||p%11==0||p%13==0||p%17==0||!test(p))p+=2*dir;
    return p;
}
#ifndef UNIT_TEST
int entry(int argc,char **argv){
    if(argc<4||argc>5)throw std::runtime_error("usage: sparse LOW HIGH MAX_GAP [chain.bin]");
    U low=parse(argv[1]),high=parse(argv[2]),bound=parse(argv[3]);
    if(low<1000000000000ULL || high<=low || high>cap-1000000 || bound<2 || bound>65534 || bound%2)
        throw std::runtime_error("invalid range or gap bound");
    auto out=argc==5?std::fopen(argv[4],"wb"):nullptr;
    if(argc==5&&!out)throw std::runtime_error("could not open chain file");
    const U first=nearest(low,-1),last=nearest(high,1);
    std::cout<<"CHAIN "<<decimal(first)<<" "<<decimal(last)<<" "<<decimal(bound)<<std::endl;
    U p=first;
    Filter filter;
    L tests=0,links=0,gaps=0;
    auto encode=[&](U g){
        ++links;
        if(!out)return;
        if(g<bound-std::min<U>(bound,508)){
            std::putc(255,out);std::putc(int(g>>8),out);std::putc(int(g&255),out);
        }else if(g<=bound)std::putc(int((bound-g)/2),out);
        else {
            if(g>65535)throw std::runtime_error("outsize gap in chain");
            std::putc(255,out);std::putc(int(g>>8),out);std::putc(int(g&255),out);
        }
    };
    clock_t begin=clock(),timer=begin;
    std::vector<L> steps[8];
    while(p+bound<last){
        const U stop=std::min(last,p+Filter::span);
        filter.prepare(p+2);
        U edge[9]={p},head[8],limit[8],candidate[8];
        for(int j=0;j<8;j++){
            edge[j+1]=nearest(p+((stop-p)*(j+1))/8,-1);
            head[j]=edge[j];limit[j]=head[j]+bound;
            steps[j].clear();
        }
        if(edge[8]<=p)throw std::runtime_error("no prime found in block");
        while(true){
            int active=0;
            for(int j=0;j<8;j++){
                candidate[j]=p;
                if(head[j]+bound>=edge[j+1])continue;
                U q=filter.latest(head[j],limit[j]);
                if(!q){
                    q=nearest(head[j]+bound+2,1);
                    if(q>edge[j+1])throw std::runtime_error("bad endpoint");
                    steps[j].push_back(L(q-head[j]));
                    head[j]=q;limit[j]=q+bound;
                    active|=256;
                    continue;
                }
                candidate[j]=q;
                active |= 1<<j;
                limit[j]=q-2;
                ++tests;
            }
            if(!active)break;
            if(!(active&255))continue;
            int pass=fermat(candidate)&active;
            while(pass){
                int j=__builtin_ctz(unsigned(pass));pass&=pass-1;
                U q=candidate[j];
                if(test(q)){
                    steps[j].push_back(L(q-head[j]));
                    head[j]=q;limit[j]=q+bound;
                }
            }
        }
        for(int j=0;j<8;j++){
            for(L gap:steps[j]){
                if(gap>bound){
                    std::cout<<"GAP "<<gap<<" "<<decimal(p)<<" "<<decimal(p+gap)<<std::endl;
                    ++gaps;
                }
                encode(gap);p+=gap;
            }
            if(p!=head[j]||p>edge[j+1]||p+bound<edge[j+1])throw std::runtime_error("bad step");
            if(p<edge[j+1])encode(edge[j+1]-p);
            p=edge[j+1];
        }
        if(clock()-timer>10*CLOCKS_PER_SEC){
            timer=clock();
            std::cerr<<"Through "<<decimal(p)<<" tests "<<tests<<" links "<<links<<std::endl;
        }
    }
    if(p<last){encode(last-p);p=last;}
    if(p!=last)throw std::runtime_error("bad chain endpoint");
    if(out&&(std::ferror(out)||std::fclose(out)))throw std::runtime_error("chain write error");
    std::cout<<"DONE through "<<decimal(p)<<" links "<<links<<" tests "<<tests<<" gaps "<<gaps
             <<" CPU "<<double(clock()-begin)/CLOCKS_PER_SEC<<std::endl;
    return 0;
}
#endif
} // namespace sparse
#ifndef UNIT_TEST
int main(int argc,char **argv){
    try{return sparse::entry(argc,argv);}
    catch(const std::exception &e){std::cerr<<e.what()<<std::endl;return 1;}
}
#endif
