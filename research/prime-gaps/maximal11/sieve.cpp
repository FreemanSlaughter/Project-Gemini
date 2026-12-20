#include <sys/mman.h>
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Full sieve of consecutive intervals above 2^64. Requires an exact 30-aligned origin.
#include <algorithm>
#include <array>
#include <vector>
#include <string>
#include <cstdint>
#include <stdexcept>
#include <iostream>
#include <fstream>
#include <sstream>
#include <cstdlib>
#include <cstring>
#include <omp.h>
using namespace std;
using u64=uint64_t;using u32=uint32_t;using u128=__uint128_t;
constexpr int R[]={1,7,11,13,17,19,23,29};
int start_index[30],next_coprime[30],bits[30];
const u64 limit=12250000000ULL;
vector<u32> bank[3];
constexpr unsigned small=131072, tile=131072;
u128 parse(const string &s){
 u128 n=0;for(char c:s){if(c<'0'||c>'9'||n>(u128(1)<<80))throw runtime_error("decimal"); n=10*n+c-'0';}return n;
}
string fmt(u128 n){string v; do{v.push_back('0'+n%10);n/=10;}while(n);reverse(v.begin(),v.end());return v;}
void init(const char *name){
 for(int i=0;i<8;++i)bits[R[i]]=1<<i;
 for(int i=0;i<30;++i){
    int k=i;while(!bits[k%30])++k;next_coprime[i]=k-i;start_index[i]=__builtin_ctz(bits[k%30]);

 }
 ifstream file(name,ios::binary);
 array<u64,4> hdr;
 file.read((char*)hdr.data(),32);
 if(!file||hdr!=array<u64,4>{limit,203280221,190335585,158708506})throw runtime_error("prime table size");
 for(int j=0;j<3;++j){
    bank[j].resize(hdr[1+j]);file.read((char*)bank[j].data(),hdr[1+j]*4);
    if(!file)throw runtime_error("short table");
 }
}
struct Result{
 u64 count=0,first=0,last=0,gap=0,where=0;
 vector<pair<u64,u64>> hits;
 void report(u64 a,u64 b){
    if(b-a>=900)hits.emplace_back(a,b-a);
    if(b-a>gap)gap=b-a,where=a;
 }
 void tally(const uint8_t *bitmap,u64 bytes){
    u64 tail=0,seen=0;
    for(u64 i=0;i<bytes;i+=8){
        u64 w;
        memcpy(&w,bitmap+i,8);
        if(!w)continue;
        int l=__builtin_ctzll(w),h=63-__builtin_clzll(w);
        u64 x=30*(i+l/8)+R[l%8],y=30*(i+h/8)+R[h%8];
        if(seen)report(tail,x);else first=x;
        seen+=__builtin_popcountll(w);
        tail=y;
    }
    if(!seen||gap<240)throw runtime_error("cannot certify local maximum");
    count=seen;last=tail;
 }
};
void dense(u128 origin,uint8_t* data,u64 bytes) {
 // Each of the eight residue classes has one strike per p bytes.
 struct State{unsigned p;unsigned pos[8];};
 vector<State> state;
 for(unsigned p:bank[0]){
    if(p<=5)continue;
    if(p>small)break;
    State s{p,{}};
    u64 start=(p-origin%p)%p;
    for(int k=0;k<8;++k){
        while(!bits[start%30])start+=p;
        s.pos[__builtin_ctz(bits[start%30])]=start/30;
        start+=p;
    }
    state.push_back(s);
 }
 for(u64 i=0;i<bytes;i+=tile){
    auto dst=data+i;
    unsigned n=min(bytes-i,u64(tile));
    memset(dst,255,n);
    for(auto &s:state){
        unsigned p=s.p;
        for(int j=0;j<8;++j){
            unsigned pos=s.pos[j];uint8_t clear=~(1u<<j);
            for(;pos<n;pos+=p)dst[pos]&=clear;
            s.pos[j]=pos-n;
        }
    }
 }
}
// Compute the first strike without a 128-bit division.
// The checked residual is in [-p,2p) even if the rounded quotient is off by one.
void sparse(u128 origin,uint8_t *data,u64 bytes){
 const u64 len=bytes*30,lo=u64(origin);
 const double as_double=double(origin);
 // Schedule random writes ahead of time. Drain in order so repeated strikes accumulate.
 constexpr unsigned buf=128;
 u64 pending[buf]={};
 unsigned cur=0;
 auto strike=[&](u64 z){
    __builtin_prefetch(data+z/30,1,1);
    u64 old=pending[cur];pending[cur]=z;
    cur=(cur+1)%buf;
    data[old/30]&=uint8_t(~bits[old%30]);
 };
 constexpr u64 increments[]={6,4,2,4,2,4,6,2};
 for(unsigned j=0;j<3;++j){
    u64 add=u64(j)<<32;
    const auto &v=bank[j];
    u64 last=v.size();
    while(last&&u128(v[last-1]+add)*(v[last-1]+add)>=origin+len)--last;
    for(u64 i=j?0:upper_bound(v.begin(),v.end(),small)-v.begin();i<last;i++){
        u64 p=add+v[i];
        u64 m=u64(as_double/double(p));
        int64_t diff=int64_t(lo-m*p);
        if(diff<0){--m;diff+=p;}else if(u64(diff)>=p){++m;diff-=p;}
        if(u64(diff)>=p)abort();
        unsigned r=m%30,idx=start_index[r];
        u64 k=next_coprime[r];
        if(!k&&diff){k=increments[idx];idx=(idx+1)&7;}
        u64 z=k*p-diff;
        while(z<len){
            strike(z);
            z+=increments[idx]*p;
            idx=(idx+1)&7;
        }
    }
 }
 for(u64 z:pending)data[z/30]&=uint8_t(~bits[z%30]);
}
int main(int argc,char** argv){
 if(argc!=5){cerr<<"usage: sieve primes.dat start bytes_per_chunk chunks\n";return 2;}
 u128 start=parse(argv[2]);
 u64 bytes=stoull(argv[3]);int chunks=stoi(argv[4]);
 if(!bytes||bytes%8||bytes>(1ULL<<31)||chunks<1||start%30||start<(u128(1)<<64)||
    start+u128(30)*bytes*chunks>u128(limit)*limit)throw runtime_error("range");
 init(argv[1]);
 const u64 len=30*bytes;
 const double initial=omp_get_wtime();
 #pragma omp parallel
 {
    auto *arr=(uint8_t*)mmap(nullptr,bytes,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
    if(arr==MAP_FAILED)abort();
    madvise(arr,bytes,MADV_HUGEPAGE);
    #pragma omp for schedule(static,1) ordered
    for(int i=0;i<chunks;i++){
        double a=omp_get_wtime();
        u128 origin=start+i*len;
        dense(origin,arr,bytes);
        double b=omp_get_wtime();
        sparse(origin,arr,bytes);
        double c=omp_get_wtime();
        Result r;r.tally(arr,bytes);
        double d=omp_get_wtime();
        #pragma omp ordered
        {
            cout<<"interval "<<fmt(origin)<<" "<<fmt(origin+len)<<" "<<r.count<<" "<<fmt(origin+r.first)<<" "<<fmt(origin+r.last)<<" "<<r.gap<<" "<<fmt(origin+r.where)<<"\n";
            for(auto [x,g]:r.hits)cout<<"gap "<<fmt(origin+x)<<" "<<g<<"\n";
            cout.flush();
            cerr<<"finished "<<i<<" at "<<(d-initial)<<" s dense "<<b-a<<" sparse "<<c-b<<" tally "<<d-c<<"\n";
        }
    }
    munmap(arr,bytes);
 }
}
