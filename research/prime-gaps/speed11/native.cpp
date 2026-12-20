// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Independent native verifier. No scanner imports and no AVX-512 dependency.
#include <gmpxx.h>
#include <openssl/sha.h>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
using U=unsigned __int128;
using L=uint64_t;
void require(bool ok,const char *why){if(!ok)throw std::runtime_error(why);}
U number(const std::string &s){
    require(!s.empty(),"missing number");
    U v=0;
    for(unsigned char c:s){
        require(c>='0'&&c<='9',"incorrect number");
        v=v*10+c-'0';
        require(v<(U(1)<<70),"number too large");
    }
    return v;
}
std::string dec(U x){
    if(!x)return "0";
    std::string r;
    while(x){r=char('0'+x%10)+r;x/=10;}
    return r;
}
// The twelve strong tests are deterministic throughout this input range.
bool prime(U x){
    require(x>37&&x<(U(1)<<70),"prime check out of bounds");
    if(!(x&1))return false;
    mpz_class z(L(x>>64)),a,r,t;
    z<<=64;
    z+=L(x);
    t=z-1;
    unsigned long s=mpz_scan1(t.get_mpz_t(),0);
    mpz_class d=t>>s;
    for(int b:{2,3,5,7,11,13,17,19,23,29,31,37}){
        a=b;
        mpz_powm(r.get_mpz_t(),a.get_mpz_t(),d.get_mpz_t(),z.get_mpz_t());
        if(r==1||r==t)continue;
        bool ok=false;
        for(unsigned long k=1;k<s;k++){
            r=r*r%z;
            if(r==t){ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
int verify(int argc,char **argv){
    require(argc==6||(argc==8&&std::string(argv[6])=="--stride"),"usage: native LOW HIGH BOUND CHAIN.bin LOG.txt [--stride S]");
    U low=number(argv[1]), high=number(argv[2]), bound=number(argv[3]);
    U step=argc==8?number(argv[7]):1;
    require(step>=1&&step<(U(1)<<60),"bad stride");
    L stride=step;
    require(low>=1000000000000ULL&&high>low&&bound>=2&&bound<=65534&&!(bound&1),"bad bounds");
    std::ifstream f(argv[4],std::ios::binary|std::ios::ate);
    require(bool(f)&&f.tellg()>0,"missing or empty chain");
    std::vector<unsigned char> chain(static_cast<size_t>(f.tellg()));
    f.seekg(0);
    f.read(reinterpret_cast<char*>(chain.data()),chain.size());
    require(bool(f),"chain read failed");
    unsigned char hash[SHA256_DIGEST_LENGTH];
    require(SHA256(chain.data(),chain.size(),hash)!=nullptr,"hash error");
    L seed=0;
    for(int i=0;i<8;i++)seed=(seed<<8)|hash[i];
    L sample=seed%stride;
    std::ifstream log(argv[5]);
    std::string kind,l,h,k;
    log>>kind>>l>>h>>k;
    require(kind=="CHAIN"&&number(k)==bound,"bad log header");
    U first=number(l),last=number(h);
    require(first<=low&&last>=high&&prime(first)&&prime(last),"bad anchors");
    for(U j=first+2;j<=low;j+=2)require(!prime(j),"closer prime at left");
    for(U j=last-2;j>=high;j-=2)require(!prime(j),"closer prime at right");
    U p=first;
    L count=0,tested=0,hits=0;
    const L threshold=bound;
    for(L pos=0;pos<chain.size();){
        unsigned c=chain[pos++];
        L g=threshold-2*c;
        if(c==255){
            require(pos+2<=chain.size(),"truncated escape");
            g=256*chain[pos]+chain[pos+1];
            pos+=2;
            require(g>threshold||threshold-g>508,"unnecessary escape");
        }
        require(g>=2&&g<=65534&&!(g&1),"bad step");
        U q=p+g;
        require(q<=last,"position past last");
        if(count==sample||q==last||g>threshold){
            require(prime(q),"composite right endpoint");
            ++tested;
        }
        if(count==sample)sample+=stride;
        if(g>threshold){
            require(prime(p),"composite left endpoint");
            for(U j=p+2;j<q;j+=2)require(!prime(j),"interior prime in excess gap");
            log>>kind>>k>>l>>h;
            require(kind=="GAP"&&number(k)==g&&number(l)==p&&number(h)==q,"gap line mismatch");
            ++hits;
        }
        ++count;p=q;
    }
    require(p==last,"wrong last endpoint");
    std::string t[11],extra;
    for(auto &v:t)require(bool(log>>v),"missing trailer");
    require(t[0]=="DONE"&&t[1]=="through"&&number(t[2])==last&&t[3]=="links"&&number(t[4])==count&&
            t[5]=="tests"&&t[7]=="gaps"&&number(t[8])==hits&&t[9]=="CPU"&&!(log>>extra),"trailer mismatch");
    std::cout<<dec(low)<<'\t'<<dec(high)<<'\t'<<threshold<<'\t'<<dec(first)<<'\t'<<dec(last)
             <<'\t'<<count<<'\t'<<tested<<'\t'<<hits<<'\t'<<chain.size()<<'\t';
    for(auto x:hash)std::cout<<std::hex<<std::setw(2)<<std::setfill('0')<<unsigned(x);
    std::cout<<std::endl;
    return 0;
}
int main(int argc,char **argv){
    try{return verify(argc,argv);}
    catch(const std::exception &e){std::cerr<<e.what()<<std::endl;return 1;}
}
