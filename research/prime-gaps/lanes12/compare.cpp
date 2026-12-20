// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "trial.cpp"
#include <random>
using namespace sparse;
using PairBatch=U[2][8];
constexpr int N=4096,rounds=20;
static unsigned separate(const PairBatch &b){return fermat(b[0])|(fermat(b[1])<<8);}
static unsigned parallel(const PairBatch &b){return interleave(b,65535);}
static std::pair<L,double> measure(const PairBatch *data,unsigned (*fn)(const PairBatch &)) {
    L h=0;
    auto a=clock();
    for(int i=0;i<rounds;i++)for(int j=0;j<N;j++)h=31*h+fn(data[j]);
    return {h,double(clock()-a)/CLOCKS_PER_SEC};
}
int main(){
    std::mt19937_64 rng(1854);
    std::unique_ptr<PairBatch[]> input(new PairBatch[N]);
    std::cout<<"index\tbase_first\tbatches\tchecksum\tbase\ttrial\n";
    for(int i=0;i<12;i++){
        for(int j=0;j<N;j++){
            U start=parse("147000004000000000000")+rng()%2000000000000ull;
            auto &b=input[j];
            for(unsigned k=0;k<2;k++)for(U &x:b[k])x=(start+k*8388608+rng()%8388608)|1;
            unsigned mask=separate(b);
            for(unsigned active:{255u,65280u,65535u})
                if((mask^interleave(b,active))&active)throw std::runtime_error("Fermat mismatch");
        }
        std::pair<L,double> a,b;
        bool first=i%4==0||i%4==3;
        if(first)a=measure(input.get(),separate);
        b=measure(input.get(),parallel);
        if(!first)a=measure(input.get(),separate);
        if(a.first!=b.first)throw std::runtime_error("benchmark mismatch");
        std::cout<<i+1<<'\t'<<first<<'\t'<<rounds*N<<'\t'<<a.first<<'\t'<<a.second<<'\t'<<b.second<<std::endl;
    }
}
