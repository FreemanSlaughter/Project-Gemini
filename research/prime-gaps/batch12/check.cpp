// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#define UNIT_TEST
#include "pair.cpp"
#include <gmpxx.h>
#include <map>
#include <random>

using namespace sparse;
mpz_class z(U x){return mpz_class(decimal(x));}
bool gmp_test(U x){
    mpz_class n=z(x),d=n-1,a,r;
    unsigned s=mpz_scan1(d.get_mpz_t(),0);
    d>>=s;
    for(unsigned b:{2,3,5,7,11,13,17,19,23,29,31,37}){
        a=b;mpz_powm(r.get_mpz_t(),a.get_mpz_t(),d.get_mpz_t(),n.get_mpz_t());
        if(r==1||r==n-1)continue;
        bool ok=false;
        for(unsigned j=1;j<s;j++){
            r=(r*r)%n;
            if(r==n-1){ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
int main(){
    std::mt19937_64 rng(185424);
    L squares=0,groups=0,eligible=0,passed=0,confirmed=0;
    mpz_class R=mpz_class(1)<<104;
    auto verify_squares=[&](U n,U v){
        Mod ma(n),mb(v),mc(upper(ma.a,mb.a),upper(ma.b,mb.b));
        BatchMod m(mc);
        U a[8];
        alignas(64) L lo[8],hi[8];
        for(int i=0;i<8;++i){
            U x=i<4?n:v;
            if(i%4==0)a[i]=74*x-1;
            else if(i%4==1)a[i]=x;
            else a[i]=((U(rng())<<64)|rng())%(74*x);
            lo[i]=L(a[i])&sparse::mask;hi[i]=a[i]>>52;
        }
        Pair y=m.square({_mm512_load_si512(lo),_mm512_load_si512(hi)});
        _mm512_store_si512(lo,y.x);_mm512_store_si512(hi,y.y);
        for(int i=0;i<8;i++){
            U x=i<4?n:v;
            U out=(U(hi[i])<<52)+lo[i];
            if(lo[i]>sparse::mask || out>=2*x || (R*z(out)-z(a[i])*z(a[i]))%z(x)!=0)
                throw std::runtime_error("GMP modular square mismatch");
            squares++;
        }
    };
    auto verify_pair=[&](U n,U v){
        bool a=gmp_test(n),b=gmp_test(v);
        if(together(n,v)!=(a&&b))
            throw std::runtime_error("GMP strong test mismatch");
        if(trailing(n-1)==trailing(v-1)&&top(n)==top(v))++eligible;
        ++groups;passed+=a&&b;
    };
    auto stream=[&](const std::vector<U> &values){
        Confirm c;
        bool pass=true,expected=true;
        for(U v:values){pass&=c.add(v);expected&=gmp_test(v);}
        pass&=c.complete();
        if(pass!=expected)throw std::runtime_error("confirmation mismatch");
        confirmed+=values.size();
    };
    std::map<unsigned,U> bins;
    std::vector<U> seq;
    for(unsigned b=39;b<70;++b){
        U left=U(1)<<b;
        for(unsigned i=0;i<224;i++){
            U n=(left+(((U(rng())<<64)+rng())%left))|1;
            U v=(n^U((rng()%4194304)*2));
            verify_squares(n,v);verify_pair(n,v);
            mpz_class p=z(n);
            mpz_nextprime(p.get_mpz_t(),p.get_mpz_t());
            U u=parse(p.get_str().c_str());
            seq.push_back(u);
            if(seq.size()==73){stream(seq);seq.clear();}
            unsigned s=trailing(u-1);
            if(bins[s])verify_pair(bins[s],u);
            bins[s]=u;
            verify_pair(u,u);
            verify_pair(u,(n&~((U(1)<<(s+1))-1))+(U(1)<<s)+1);
        }
        bins.clear();
    }
    stream(seq);
    for(unsigned s=1;s<=69;++s){
        U x=cap-(U(1)<<s)+1;
        verify_pair(x,x);
        if(s<69)verify_pair(x,x-(U(1)<<(s+1)));
    }
    for(U pseudo:{U(341550071728321ULL),U(3825123056546413051ULL),U(2152302898747ULL)}){
        U t=U(1)<<trailing(pseudo-1),n=pseudo;
        do{n+=2*t;}while(!gmp_test(n));
        verify_pair(n,pseudo);verify_pair(pseudo,n);
        stream({pseudo});stream({n,pseudo,n});stream({n,n,n,pseudo});
    }
    std::cout<<"Lane squares "<<squares<<"\nPair trials "<<groups<<" eligible "<<eligible
             <<" positive "<<passed<<"\nStream entries "<<confirmed<<'\n';
}
