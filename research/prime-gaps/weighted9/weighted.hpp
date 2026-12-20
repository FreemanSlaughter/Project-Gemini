// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Distance in doubled units from the midpoint between offsets 6899 and 6900.
struct Weighted : Stages {
    std::vector<int> radii;
    int width, len, full=0;
    Weighted(const Deep& deep,const std::vector<int>& xs,int n)
        : Stages(deep,xs),radii(offsets.size()),width(n),len(xs.size()){
        for(int j=0;j<len;j++)full+=(radii[j]=std::abs(2*xs[j]+1-n));
    }
    int count(const uint8_t* tmp,int& sum) const {
        const auto one=_mm512_set1_epi32(1);
        auto accum=_mm512_setzero_si512();
        int n=0;
        for(int k=0;k<int(alive.size());++k){
            auto hits=_mm512_i32gather_epi32(_mm512_loadu_si512(offsets.data()+16*k),tmp,1);
            auto keep=unsigned(alive[k])&~unsigned(_mm512_test_epi32_mask(hits,one));
            n+=__builtin_popcount(keep);
            accum=_mm512_mask_add_epi32(accum,keep,accum,_mm512_loadu_si512(radii.data()+16*k));
        }
        sum=_mm512_reduce_add_epi32(accum);
        return n;
    }
    // gamma = g/10.  +0.5 continuity correction for a discrete count cutoff.
    bool pass(int count,int sum,int cut,int g) const {
        long shift=long(sum)*len-long(count)*full;
        return 5L*width*len*(2*count-2*cut-1)<=g*shift;
    }
};
