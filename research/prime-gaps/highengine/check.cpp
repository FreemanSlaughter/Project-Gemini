// Independent reference: one full-row bitset per multiplier.
#include <algorithm>
#include <cstdio>
#include <random>
#include "sieve.h"

using namespace gapplane;
struct RefPrime {
    int q;
    std::vector<u16> k;
};

int main() {
    std::mt19937 rand(173);
    for(int length : {0,1,7,8,9,63,64,65,350,383,384,385,512,562,575,576,577,640,777,1234}){
        std::vector<RefPrime> ref;
        Sieve plane(length);
        int bytes=(length+7)/8;
        std::vector<u8> rows(size_t(bytes)*Batch);
        for(int q=139;q<=Tail;q++){
            bool prime=true;
            for(int k=2;k*k<=q;k++) if(q%k==0){prime=false;break;}
            if(!prime && q!=Tail)continue;
            RefPrime r{q,std::vector<u16>(length)};
            for(auto& k:r.k) k=rand()%q;
            // Exercise collisions, boundary starts and the guard.
            if(length>=2) {
                r.k[0]=r.k[length-2]=0;
                r.k[1]=r.k[length-1]=q-1;
            }
            ref.push_back(r);
            plane.add(q,r.k.data());
        }
        for(int b=0;b<5;b++){
            std::fill(rows.begin(),rows.end(),0);
            for(auto& p:ref){
                for(int j=0;j<length;j++){
                    int k=p.k[j];
                    for(;k<Batch;k+=p.q)rows[k*bytes+j/8]|=1<<(j%8);
                    p.k[j]=k-Batch;
                }
            }
            plane.run();
            for(int i=0;i<Batch;i++){
                int count=0;
                for(int j=0;j<bytes;j++){
                    auto v=rows[i*bytes+j];
                    if(plane.data[j*Stride+i]!=v) {
                        fprintf(stderr,"Bit mismatch length=%d block=%d row=%d byte=%d\n",length,b,i,j);return 1;
                    }
                    count+=__builtin_popcount(v);
                }
                if(plane.counts[i]!=count) {
                    fprintf(stderr,"Count mismatch length=%d block=%d row=%d\n",length,b,i);return 1;
                }
                // Compare both cursors on a changing, often non-byte-aligned split.
                if(i%97==0){
                    int split=rand()%(length+1);
                    for(int side=0;side<=1;side++){
                        int cursor=side?split:0,end=side?length:split;
                        for(int j=cursor;j<end;j++){
                            if(rows[i*bytes+j/8]&(1<<(j%8)))continue;
                            if(plane.next(i,cursor,end)!=j){fprintf(stderr,"Cursor mismatch length=%d row=%d\n",length,i);return 1;}
                        }
                        if(plane.next(i,cursor,end)!=-1)return 1;
                    }
                }
            }
        }
        printf("%d offsets, %d windows, bitsets, counts and cursors agree.\n",length,5*Batch);
    }
}
