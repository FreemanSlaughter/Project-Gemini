// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Differential tests of the 621-bit base-2 screen against GMP.
#include <bits/stdc++.h>
#include <gmpxx.h>
#include "screen621.h"
using namespace std;
mpz_class power(int k){return mpz_class(1)<<k;}
mpz_class prime(const mpz_class& a){
    mpz_class b;mpz_nextprime(b.get_mpz_t(),a.get_mpz_t());return b;
}
int main(){
    mt19937_64 rng(621419);
    mpz_class hi=power(621),yes=prime(hi-65536),no=hi-5,two=2;
    long positives=0;
    for(int block=0;block<3072;block++){
        uint64_t a[8][10]={};
        unsigned expected=0;
        for(int j=0;j<8;j++){
            mpz_class n,e,v;
            if(block<512){
                mpz_class b=block*power(612);
                switch((j+block)%8){
                    case 0:n=prime(b+power(611));break;
                    case 1:n=b+3;break;
                    case 2:n=b+power(612)-1;break;
                    case 3:n=b+power(612)-3;break;
                    case 4:n=b+power(576)+1;break;
                    case 5:n=b+power(520)-1;break;
                    case 6:n=b+power(612)+1;if(n>=hi)n-=4;break;
                    default:n=b+power(32*(block%19)+1)+1;break;
                }
            }else if(block<768)n=((block-512)>>j)&1 ? yes : no;
            else if(block<1388){
                int k=block-766;
                switch(j){
                    case 0:n=power(k)-1;break;
                    case 1:n=power(k-1)+1;break;
                    case 2:n=hi-power(k-1)+1;break;
                    case 3:n=hi/2+power(k-1)-1;break;
                    case 4:n=hi-1;break;
                    case 5:n=341;break;
                    case 6:n=561;break;
                    default:n=645;break;
                }
            }else{
                int k=j&1 ? 2+rng()%620 : 560+rng()%62;
                uint64_t w[10];
                for(auto &z:w)z=rng();
                mpz_import(n.get_mpz_t(),10,-1,8,0,0,w);
                n&=power(k)-1;n|=power(k-1);n|=1;
                if((block&7)==j){n=prime(n);if(n>=hi)n=yes;}
            }
            assert(n>1 && n<hi && mpz_odd_p(n.get_mpz_t()));
            mpz_export(a[j],nullptr,-1,8,0,0,n.get_mpz_t());
            e=n-1;
            mpz_powm(v.get_mpz_t(),two.get_mpz_t(),e.get_mpz_t(),n.get_mpz_t());
            if(v==1){expected|=1U<<j;positives++;}
        }
        if(block>=512&&block<768)assert(expected==unsigned(block-512));
        if(expected!=fermat8(a))throw runtime_error("mask mismatch "+to_string(block));
    }
    cout<<"GMP agreement on 24576 inputs, "<<positives<<" positives, 512 prefixes and all 256 masks.\n";
}
