// Compare every optimized result bit and count with the original row layout.
#include <algorithm>
#include <array>
#include <cstdio>
#include <random>
#include "sieve.h"

using namespace gapplane154;
using Row = std::array<uint64_t,5>;
struct RefPrime {
    int q;
    u16 k[320];
};

int main() {
    std::mt19937 rand(173);
    std::vector<Row> rows(Batch);
    for(int length : {257,284,286,288,290,297,319,320}){
        std::vector<RefPrime> ref;
        Sieve plane;
        for(int q=101;q<=7000;q++){
            bool prime=true;
            for(int k=2;k*k<=q;k++) if(q%k==0){prime=false;break;}
            if(!prime && q!=7000)continue;
            RefPrime r{q,{}};
            for(int j=0;j<length;j++) r.k[j]=rand()%q;
            // Exercise collisions, exact boundaries and the guard area.
            r.k[0]=r.k[length-2]=0;
            r.k[1]=r.k[length-1]=q-1;
            ref.push_back(r);
            plane.add(q,length,r.k);
        }
        for(int b=0;b<16;b++){
            std::fill(rows.begin(),rows.end(),Row{});
            for(auto& p:ref){
                for(int j=0;j<length;j++){
                    int k=p.k[j];
                    for(;k<Batch;k+=p.q)rows[k][j/64]|=1ULL<<(j%64);
                    p.k[j]=k-Batch;
                }
            }
            plane.run();
            for(int i=0;i<Batch;i++){
                Row actual;
                plane.get(i,actual.data());
                int count=0;
                for(auto v:rows[i])count+=__builtin_popcountll(v);
                if(actual!=rows[i] || plane.counts[i]!=count) {
                    fprintf(stderr,"Mismatch at length %d block %d row %d\n",length,b,i);
                    return 1;
                }
            }
        }
        printf("Length %d, %d windows, bitsets and counts agree.\n",length,16*Batch);
    }
}
