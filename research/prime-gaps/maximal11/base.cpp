// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Store all primes below a fixed bound as low 32-bit words in each of three banks.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <stdexcept>
#include <vector>
#include <omp.h>
using namespace std;
int main(int argc,char** argv){
 if(argc!=2)return 2;
 constexpr uint64_t limit=12250000000ULL;
 constexpr unsigned half=1u<<19;
 constexpr uint64_t step=2*half;
 vector<unsigned> seed;
 for(unsigned q=3;uint64_t(q)*q<limit;q+=2){
    bool prime=true;
    for(auto p:seed){if(p*p>q)break;if(q%p==0){prime=false;break;}}
    if(prime)seed.push_back(q);
 }
 FILE* f=fopen(argv[1],"wb");if(!f)return 1;
 array<uint64_t,4> info={limit,0,0,0};
 if(fwrite(info.data(),8,4,f)!=4)return 1;
 const double start=omp_get_wtime();
 #pragma omp parallel
 {
    vector<uint8_t> b(half);
    vector<uint32_t> v;v.reserve(90000);
    #pragma omp for ordered schedule(static,1)
    for(uint64_t lo=0;lo<limit;lo+=step){
        uint64_t hi=min(lo+step,limit);
        fill(b.begin(),b.end(),1);
        if(!lo)b[0]=0;
        for(uint64_t p:seed){
            if(p*p>=hi)break;
            uint64_t a=max(p*p,((lo+p-1)/p)*p);
            if(!(a&1))a+=p;
            for(unsigned j=(a-lo)/2;j<half;j+=p)b[j]=0;
        }
        v.clear();
        if(!lo)v.push_back(2);
        for(unsigned j=0;j<(hi-lo)/2;j++)if(b[j])v.push_back(uint32_t(lo+2*j+1));
        #pragma omp ordered
        {
            if(fwrite(v.data(),4,v.size(),f)!=v.size())abort();
            info[1+(lo>>32)]+=v.size();
        }
    }
 }
 rewind(f);
 if(fwrite(info.data(),8,4,f)!=4 || fclose(f))return 1;
 for(auto v:info)printf("%lu ",v);
 printf("elapsed %.4fs\n",omp_get_wtime()-start);
}
