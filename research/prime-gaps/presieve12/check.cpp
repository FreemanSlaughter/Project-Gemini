// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "sparse.cpp"
#include <random>
using sparse::Filter;
using sparse::U;
int main(){
    constexpr unsigned N=Filter::span/2;
    Filter f;
    unsigned long checks=0,searches=0,survivors=0;
    std::vector<uint8_t> alive(N);
    std::mt19937_64 rng(40931854);
    const U base=sparse::parse("147000004000000000001");
    for(unsigned j=0;j<16;++j){
        U first=base+2*(rng()%10000000000000ULL);
        if(j<4)first=(U(1)<<(42+9*j))-4095;
        if(j==4)first=base;
        if(j==5)first=base+20000000000000ULL;
        f.prepare(first);
        std::fill(alive.begin(),alive.end(),1);
        for(unsigned p=3;p<=4093;p+=2){
            unsigned i=0;
            while((first+2*i)%p)++i;
            for(;i<N;i+=p)alive[i]=0;
        }
        for(unsigned i=0;i<N;i++){
            bool keep=((f.data[i>>6]>>(i&63))&1) && !f.divides(i);
            if(keep!=alive[i])throw std::runtime_error("bit mismatch");
            ++checks;survivors+=keep;
        }
        auto compare=[&](int a,int b){
            U expected=0;
            for(int i=b;i>a;i--)if(alive[i]){expected=first+2*i;break;}
            U got=f.latest(first+2*a,first+2*b);
            if(got!=expected)throw std::runtime_error("nearest mismatch");
            ++searches;
        };
        compare(-1,N-1);
        compare(-1,0);
        compare(-1,-1);
        for(int p=64;p<int(N);p+=64){
            compare(std::max(-1,p-927),p);
            compare(std::max(-1,p-1-927),p-1);
        }
        for(unsigned run=0;run<65536;run++){
            int b=rng()%N;
            compare(std::max(-1,b-int(rng()%1200)),b);
        }
    }
    std::cout<<"full bits "<<checks<<" survivors "<<survivors<<" searches "<<searches<<"\n";
}
