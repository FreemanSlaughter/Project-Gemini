// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Inspect short internal steps of a completed no-excess chain.
// Use the independent GMP arithmetic and input conversion, never the scanner.
#define main verifier_cli
#include "native.cpp"
#undef main
#include <algorithm>
namespace {
constexpr L width=1ULL<<23, threshold=1854;
bool isprime(U p){
    for(unsigned q:{3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97})
        if(p%q==0)return false;
    return prime(p);
}
void inspect(int argc,char **argv){
    require(argc==6,"usage: shortfall first last chain.bin sha256 links");
    const U first=number(argv[1]),last=number(argv[2]);
    require(first>=1000000000000ULL && last>first && last-first<(U(1)<<62),"invalid range");
    const L finish=last-first;
    std::ifstream file(argv[3],std::ios::binary|std::ios::ate);
    require(file && file.tellg()>0,"no input");
    std::vector<unsigned char> raw(static_cast<size_t>(file.tellg()));
    file.seekg(0);
    file.read(reinterpret_cast<char*>(raw.data()),raw.size());
    require(bool(file),"incomplete read");
    unsigned char hash[SHA256_DIGEST_LENGTH];
    require(SHA256(raw.data(),raw.size(),hash),"hash failure");
    std::ostringstream digest;
    for(auto x:hash)digest<<std::hex<<std::setw(2)<<std::setfill('0')<<unsigned(x);
    require(digest.str()==argv[4],"chain digest mismatch");
    L start=0,span=std::min(width,finish),edge=span/8,part=1;
    L p=0,prev_step=0,links=0,escapes=0,backoffs=0,hits=0,best=0;
    for(L i=0;i<raw.size();){
        L code=raw[i++],step=threshold-2*code;
        if(code==255){
            require(i+2<=raw.size(),"partial escape");
            step=256*raw[i]+raw[i+1];i+=2;
            require(step<threshold-508,"unrecognized long link or noncanonical encoding");
            ++escapes;
        }
        L q=p+step;
        require(q<=finish && step>0 && !(step&1),"out of range step");
        // At a split the last chain prime <= edge is a forced anchor.
        // Reconstruct the nominal split whenever we step beyond it.
        if(q>edge){
            do {
                if(++part==9){
                    start=p;span=std::min(width,finish-start);part=1;
                }
                edge=start+span*part/8;
            } while(q>edge);
        }else if(prev_step && prev_step<threshold-508){
            // The previous step ended strictly inside a strip. Its initial
            // search limit was first+p-prev_step+threshold. A greedy retreat
            // by >=510 means every odd integer up to that limit after p failed.
            ++backoffs;
            U lo=first+p;
            require(isprime(lo),"composite left endpoint");
            L g=2;
            while(g<=step && !isprime(lo+g))g+=2;
            require(g<=step && g>threshold-prev_step,"failed retreat check");
            best=std::max(best,g);
            if(g>=900){
                std::cout<<"PAIR "<<(i-(code==255?3:1))<<" "<<dec(lo)<<" "<<g<<" "<<prev_step<<" "<<step<<"\n";
                ++hits;
            }
        }
        ++links;p=q;prev_step=step;
    }
    require(p==finish && links==number(argv[5]),"incomplete chain");
    std::cout<<"TOTAL "<<escapes<<" "<<backoffs<<" "<<hits<<" "<<best<<"\n";
}
}
int main(int argc,char **argv){
    try{inspect(argc,argv);}
    catch(const std::exception &e){std::cerr<<e.what()<<std::endl;return 1;}
}
