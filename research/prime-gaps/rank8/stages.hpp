// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#include "rank.hpp"
struct Stages {
    vector<int> offsets;
    vector<unsigned short> alive;
    int splits[4]={};
    Stages(const Deep& deep,const vector<int>& xs) : offsets((xs.size()+15)/16*16),alive(offsets.size()/16) {
        for(int i=0;i<int(xs.size());i++){
            int x=xs[i]-deep.left;
            if(x<0 || (x&1) || x/2>=deep.cells) throw runtime_error("bad offset");
            offsets[i]=x/2;
        }
        // Each stage continues exactly where the previous one stopped.
        for(auto &p:deep.primes){
            splits[1]+=p.q<=32768;
            splits[2]+=p.q<=65536;
            ++splits[3];
        }
    }
    void take(const gapplane::Sieve& sieve,int row,int length){
        for(int i=0;i<int(alive.size());++i){
            int k=row+gapplane::Stride*2*i;
            int v=255^sieve.data[k];
            if(2*i+1<sieve.planes)v|=(255^sieve.data[k+gapplane::Stride])<<8;
            alive[i]=v;
        }
        if(length%16)alive.back()&=(1<<(length%16))-1;
    }
    int count(const uint8_t* tmp) const {
        const auto one=_mm512_set1_epi32(1);
        int n=0;
        for(int k=0;k<int(alive.size());k++){
            // tmp has three guard bytes. Only bit zero of each gather matters.
            auto hits=_mm512_i32gather_epi32(_mm512_loadu_si512(offsets.data()+16*k),tmp,1);
            n+=__builtin_popcount(unsigned(alive[k]) & ~unsigned(_mm512_test_epi32_mask(hits,one)));
        }
        return n;
    }
};
