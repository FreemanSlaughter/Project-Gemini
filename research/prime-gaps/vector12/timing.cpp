// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "sparse.cpp"
#include <random>
using namespace sparse;
static constexpr int N=8192,passes=24;
using Batch=U[8];
static inline std::pair<L,double> measure(const Batch *data,unsigned (*screen)(const Batch &)) {
    L h=0;
    auto start=clock();
    for(int pass=0;pass<passes;pass++)for(int i=0;i<N;i++)h=h*31+screen(data[i]);
    return {h,double(clock()-start)/CLOCKS_PER_SEC};
}
int main() {
    std::mt19937_64 rng(1470004);
    std::unique_ptr<Batch[]> batches(new Batch[N]);
    std::cout<<"index\tref_first\tbatches\tchecksum\tref_secs\tfast_secs\n";
    for(int j=0;j<16;j++){
        bool ref_first=j%4==0||j%4==3;
        for(int i=0;i<N;i++){
            U p=parse("147000004000000000000")+rng()%20000000000000ull;
            for(U &e:batches[i])e=(p+rng()%8388608)|1;
        }
        std::pair<L,double> a,b;
        if(ref_first)a=measure(batches.get(),original_fermat);
        b=measure(batches.get(),fermat);
        if(!ref_first)a=measure(batches.get(),original_fermat);
        if(a.first!=b.first)throw std::runtime_error("checksum mismatch");
        std::cout<<j+1<<'\t'<<ref_first<<'\t'<<N*passes<<'\t'<<a.first<<'\t'<<a.second<<'\t'<<b.second<<std::endl;
    }
}
