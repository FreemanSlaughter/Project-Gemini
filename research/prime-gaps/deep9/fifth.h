// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Extra strikes over the odd coordinates using two IFMA operations per lane.
struct Fifth {
    static constexpr int bound=196607,top=1966079;
    struct alignas(64) Pack { uint64_t a[8],b[8],q[8]; };
    vector<Pack> data;
    int count=0;
    double ratio=1.;
    static uint64_t phase(uint64_t t,uint64_t q){
        return ((__uint128_t(t)<<52)+q-1)/q;
    }
    Fifth(int limit,const mpz_class& A,const mpz_class& B,int bit,int blocks){
        if(limit==0)return;
        if(limit<=bound||limit>top||(__uint128_t(limit)*blocks*16384>=(1ULL<<52)))
            throw runtime_error("invalid fifth layer range");
        vector<bool> comp(limit+1);
        for(int p=2;p<=limit/p;p++)if(!comp[p]){
            for(int j=p*p;j<=limit;j+=p)comp[j]=true;
        }
        data.reserve(limit/96);
        for(int q=bound+1;q<=limit;q++)if(!comp[q]){
            int a=q-mpz_fdiv_ui(A.get_mpz_t(),q);
            int b=(2*q-mpz_fdiv_ui(B.get_mpz_t(),q)-bit%q)%q;
            if(a&1)a+=q;
            if(b&1)b+=q;
            int j=count++%8;
            if(!j)data.emplace_back();
            auto& p=data.back();
            p.a[j]=phase(a/2,q);
            p.b[j]=phase(b/2,q);
            p.q[j]=q;
            ratio*=q/(q-1.);
        }
        if(int j=count%8)for(;j<8;j++){
            auto& p=data.back();
            p.a[j]=0;
            p.b[j]=1ULL<<51;
            p.q[j]=65537;
        }
    }
    // Process many selected windows in the same block with a common prime tile.
    void mark(uint8_t* strikes,int cells,const vector<int>& rows,int block)const{
        auto zero=_mm512_setzero_si512();
        auto end=_mm512_set1_epi64(cells);
        constexpr int tile=1024;
        for(int lo=0;lo<(int)data.size();lo+=tile){
            int high=min(lo+tile,int(data.size()));
            for(size_t i=0;i<rows.size();i++){
                auto m=_mm512_set1_epi64(rows[i]+16384LL*block);
                auto* dst=strikes+cells*i;
                for(int j=lo;j<high;j++){
                    const auto& p=data[j];
                    auto x=_mm512_madd52lo_epu64(_mm512_load_si512(p.b),m,_mm512_load_si512(p.a));
                    auto r=_mm512_madd52hi_epu64(zero,x,_mm512_load_si512(p.q));
                    unsigned mask=_mm512_cmplt_epu64_mask(r,end);
                    if(!mask)continue;
                    alignas(64) uint64_t v[8];
                    _mm512_store_si512(v,r);
                    do{
                        int k=__builtin_ctz(mask);
                        mask&=mask-1;
                        dst[v[k]]=1;
                    }while(mask);
                }
            }
        }
    }
};
