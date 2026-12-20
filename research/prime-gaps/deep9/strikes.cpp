// Compare every mark to an ordinary modular remainder, including block edges.
#include <immintrin.h>
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;
#include "fifth.h"
int main(){
    mpz_class A=1;
    vector<int> upper;
    for(int i=2;i<=Fifth::top;i++){
        bool prime=true;
        for(int j=2;j*j<=i;j++)if(i%j==0){prime=false;break;}
        if(!prime)continue;
        if(i<=367)A*=i;
        if(i>Fifth::bound)upper.push_back(i);
    }
    int blocks=int(((1ULL<<52)-1)/(16384ULL*Fifth::top));
    mt19937 random(7723);
    long windows=0,hits=0;
    for(int left:{0,1}){
        mpz_class B=A*2543217+1-left;
        Fifth extra(Fifth::top,A,B,left,blocks);
        for(int block:{0,1,2151,blocks-1}){
            vector<int> rows={0,1,16382,16383};
            for(int i=0;i<12;++i)rows.push_back(random()%16384);
            constexpr int cells=6900;
            vector<uint8_t> actual(rows.size()*cells,0);
            extra.mark(actual.data(),cells,rows,block);
            for(unsigned j=0;j<rows.size();j++){
                mpz_class start=B+left+A*(16384L*block+rows[j]);
                vector<uint8_t> expected(cells,0);
                for(int q:upper){
                    int r=(q-mpz_fdiv_ui(start.get_mpz_t(),q))%q;
                    if(r&1)r+=q;
                    if(r/2<cells)expected[r/2]=1;
                }
                hits+=accumulate(expected.begin(),expected.end(),0);
                if(!equal(expected.begin(),expected.end(),actual.begin()+j*cells))
                    throw runtime_error("fifth-stage mismatch");
                ++windows;
            }
        }
    }
    cout<<"Prime count "<<upper.size()<<"  block ceiling "<<blocks
        <<"  matching windows "<<windows<<"  distinct marks "<<hits<<'\n';
}
