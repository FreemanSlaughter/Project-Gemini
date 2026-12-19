// Independent scalar comparison for strikes and the fixed-point formula.
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#include <algorithm>
#include <cassert>
#include <cstring>
#include <iostream>
#include "deep.h"
using namespace std;

int main(){
    mpz_class A;
    mpz_primorial_ui(A.get_mpz_t(),359);
    long long positions=0,checks=0;
    for(int qmax : {16384,65536,196607,262144}){
        for(int n : {13600,15200,32768}){
            int r=(n==13600?600:n==15200?1101:n/2);
            mpz_class B=A*3022993719UL+12345+(n==13600);
            Deep d(A,B,n,r,qmax);
            assert(d.left==n/2-r || d.left==n/2-r+1);
            assert(d.cells==r);
            vector<uint8_t> bytes(r);
            vector<uint8_t> truth(r);
            for(int block=0;block<3;block++){
                for(int i : {0,1,127,8192,16382,16383}){
                    mpz_class edge=B+A*i+d.left;
                    assert(mpz_odd_p(edge.get_mpz_t()));
                    fill(truth.begin(),truth.end(),0);
                    mpz_class prime=16384;
                    int j=0;
                    for(auto &p : d.primes){
                        uint32_t q=p.q;
                        if(!block&&!i){
                            mpz_nextprime(prime.get_mpz_t(),prime.get_mpz_t());
                            assert(prime==q);
                        }
                        unsigned k=(q-mpz_fdiv_ui(edge.get_mpz_t(),q))%q;
                        if(k&1)k+=q;
                        k/=2;
                        if(k<r)truth[k]=1;
                        auto &pack=d.packs[j/16];
                        uint32_t x=pack.a[j%16]*i+pack.b[j%16];
                        assert(k==((uint64_t(x)*q)>>32));
                        j++;
                        checks++;
                    }
                    if(!block&&!i){
                        mpz_nextprime(prime.get_mpz_t(),prime.get_mpz_t());
                        assert(prime>qmax);
                    }
                    d.mark(i,bytes.data());
                    assert(truth==bytes);
                    for(int z=0;z<r;z++)assert(d.hit(bytes.data(),d.left+2*z)==bool(bytes[z]));
                    assert(!d.hit(bytes.data(),d.left-2));
                    assert(!d.hit(bytes.data(),d.left+2*r));
                    positions+=r;
                }
                d.advance();B+=16384*A;
            }
        }
    }
    cout<<checks<<" fixed-point residues, "<<positions<<" odd positions match GMP\n";
}
