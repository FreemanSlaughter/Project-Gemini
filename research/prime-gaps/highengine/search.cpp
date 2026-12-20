#include <bits/stdc++.h>
#include <gmpxx.h>
// Keep the original profiles, with an optional alternate primorial bound.
#ifndef PRIMORIAL_BOUND
#ifdef PROFILE331
#define PRIMORIAL_BOUND 331
#else
#define PRIMORIAL_BOUND 137
#endif
#endif
constexpr int wheel=PRIMORIAL_BOUND;
static_assert(wheel>=97 && wheel<=409, "unsupported primorial bound");
#if defined(PROFILE331) && PRIMORIAL_BOUND>367
constexpr int words=9,limit=569;
#ifndef REFERENCE_GMP
#include "../wide8/test.h"
#endif
#elif defined(PROFILE331)
constexpr int words=9,limit=517;
#ifndef REFERENCE_GMP
#include "../prime517/test.h"
#endif
#elif PRIMORIAL_BOUND==97
constexpr int words=3,limit=154;
#ifndef REFERENCE_GMP
#include "../vector/test.h"
#endif
#else
constexpr int words=4,limit=205;
#ifndef REFERENCE_GMP
#include "../rounds/vector205/test.h"
#endif
#endif
#ifdef REFERENCE_GMP
unsigned fermat8(const uint64_t vals[8][words]){
    mpz_class p,e,a=2,r;
    unsigned mask=0;
    for(int i=0;i<8;i++){
        mpz_import(p.get_mpz_t(),words,-1,sizeof(uint64_t),0,0,vals[i]);
        e=p-1;
        mpz_powm(r.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),p.get_mpz_t());
        if(r==1) mask|=1U<<i;
    }
    return mask;
}
#endif
#include "sieve.h"
using namespace std;
using U=uint64_t;
const int batch=gapplane::Batch;
struct Work{int row, found[2],side,cursor[2]; U center[words];};
int main(int argc,char**argv){
 if(argc!=6){cerr<<"search LENGTH COVER_LINE START BLOCKS CUTOFF\n";return 1;}
 const int N=atoi(argv[1]),which=atoi(argv[2]),blocks=atoi(argv[4]),cut=atoi(argv[5]);
 const long first=atol(argv[3]);
 if(N<2 || N>1000000 || which<1 || blocks<1 || first<1 || cut<0){
   cerr<<"Invalid length, cover row, multiplier, block count or cutoff\n";return 1;
 }
 vector<int> primes;
 for(int q=2;q<=gapplane::Tail;q++){bool ok=1;for(int p:primes){if(p*p>q)break;if(q%p==0){ok=0; break;}}if(ok)primes.push_back(q);}
 const string filename="cover/custom."+to_string(N)+"."+to_string(wheel);
 ifstream f(filename);string s;
 for(int i=0;i<which;i++)if(!getline(f,s)){
   cerr<<"Cannot read row "<<which<<" from "<<filename<<"\n";return 1;
 }
 istringstream data(s);int length=0;
 if(!(data>>length) || length<0 || length>N){cerr<<"Invalid cover size\n";return 1;}
 mpz_class A=1,B=0;
 vector<bool> covered(N);
 for(int p:primes){
  if(p>wheel)break;
  int r;if(!(data>>r) || r<0 || r>=p){cerr<<"Invalid residue for "<<p<<"\n";return 1;}
  for(int j=r;j<N;j+=p)covered[j]=1;
  while((B+r)%p!=0)B+=A;
  A*=p;
 }
 vector<int> xs;
 for(int j=0;j<N;j++)if(!covered[j])xs.push_back(j);
 if(int(xs.size())!=length){cerr<<"Cover size mismatch: expected "<<length<<", got "<<xs.size()<<"\n";return 1;}
 B+=A*first;
 mpz_class last=B+(long)batch*blocks*A+N;
 if(mpz_sizeinbase(last.get_mpz_t(),2)>limit){cerr<<"Range exceeds profile bit limit\n";return 1;}
 int mid=lower_bound(xs.begin(),xs.end(),N/2)-xs.begin();
 // Place the left half backwards, each side in increasing distance from the middle.
 reverse(xs.begin(),xs.begin()+mid);
 gapplane::Sieve sieve(length); vector<uint16_t> starts(length);
 for(int q:primes)if(q>wheel){
   int inv=1;
   int a=mpz_fdiv_ui(A.get_mpz_t(),q),b=mpz_fdiv_ui(B.get_mpz_t(),q);
   while((inv*a)%q!=1)++inv;
   for(int i=0;i<length;i++)starts[i]=(q-(long(b)+xs[i])*inv%q)%q;
   sieve.add(q,starts.data());
 }
 vector<Work> jobs; jobs.reserve(1024);
 long tests=0,tried=0,seen=0;
 // Any gap above merit 24 in this scan exceeds this conservative
 // gap-length threshold, including near small starting multipliers.
 const int report_length=int(24*log(B.get_d()));
 int best=0;double bestmerit=0;
 vector<int> hist(length+1);
 mpz_class test,center;
 int rindices[8],X[8];
 uint64_t vals[8][words];
 for(int blk=0;blk<blocks;blk++){
   sieve.run();
   jobs.clear();
   for(int i=0;i<batch;i++){
     int c=length-sieve.counts[i];
     hist[c]++; if(c>cut)continue;
     jobs.push_back({i,{-1,-1},0,{0,mid},{}});
     // Each surviving window uses the same center for all its screens.
     test=B+i*A;
     memcpy(jobs.back().center,mpz_limbs_read(test.get_mpz_t()),mpz_size(test.get_mpz_t())*sizeof(U));
   }
   seen+=batch;tried+=jobs.size();
   // Each lane tests the nearest remaining unsieved integer on one side.
   // Once both primes are found, recompute high-scoring gaps independently.
   auto get=[&](Work& w,int side)->int{
     int id=sieve.next(w.row,w.cursor[side],side?length:mid);
     return id<0?-1:xs[id];
   };
   auto finish=[&](Work& w){
     center=B+w.row*A;
     long lo=w.found[0],hi=w.found[1];
     if(lo<0){
       mpz_class v=center+N/2-1;
       if(mpz_even_p(v.get_mpz_t()))--v;
       for(;!mpz_probab_prime_p(v.get_mpz_t(),1);v-=2){}
       mpz_class d=v-center; lo=d.get_si();
     }
     if(hi<0){
       mpz_class v=center+N/2-1;
       mpz_nextprime(v.get_mpz_t(),v.get_mpz_t());
       mpz_class d=v-center;hi=d.get_ui();
     }
     mpz_class lower=center+lo;
     double merit=(hi-lo)/log(lower.get_d());
     if(merit>bestmerit || merit>24){
       mpz_class p=lower,q=center+hi,z;
       mpz_nextprime(z.get_mpz_t(),p.get_mpz_t());
       if(!mpz_probab_prime_p(p.get_mpz_t(),25)||z!=q||!mpz_probab_prime_p(q.get_mpz_t(),25)) {cerr<<"failed recheck\n";abort();}
       best=max(best,int(hi-lo));bestmerit=max(bestmerit,merit);
       cout<<setprecision(12)<<merit<<" "<<hi-lo<<" "<<p<<" "<<q<<" "<<which<<" "<<first+long(blk)*batch+w.row<<" "<<lo<<" "<<hi<<endl;
     }
   };
   size_t next=0;fill_n(rindices,8,-1);
   while(true){
     bool any=false;
     for(int i=0;i<8;i++){
       int& r=rindices[i];fill_n(vals[i],words,0);vals[i][0]=3;
       while(true){
         if(r<0){if(next==jobs.size())break;r=next++;}
         Work& w=jobs[r];
         if(w.found[0]>=0&&w.found[1]>=0){
           if(w.found[1]-w.found[0]>=best || w.found[1]-w.found[0]>=report_length)finish(w);
           r=-1;continue;
         }
         if(w.found[w.side]>=0)w.side^=1;
         int x=get(w,w.side);
         if(x<0){finish(w);r=-1;continue;}
         X[i]=x;
         memcpy(vals[i],w.center,sizeof(w.center));
         vals[i][0]+=U(x);
         if(vals[i][0]<U(x)){
           for(int j=1;j<words;j++) if(++vals[i][j])break;
         }
         tests++;any=true;break;
       }
     }
     if(!any)break;
     unsigned res=fermat8(vals);
     for(int i=0;i<8;i++)if(rindices[i]>=0){
       Work& w=jobs[rindices[i]];
       if(res&(1U<<i)){
         // A pseudoprime can only shorten a gap here. Recheck reported results above.
         w.found[w.side]=X[i];
       }
       w.side^=1;
     }
   }
   if(blk%256==0||blk==blocks-1){
    cerr<<seen<<" centers "<<tried<<" selected "<<tests<<" tests "<<bestmerit<<" best "<<double(clock())/CLOCKS_PER_SEC<<"s";
    if(blk==0){int sum=0; for(int i=0;i<=length;i++){sum+=hist[i];if(hist[i]&&sum<batch/5&&sum>1)cerr<<" "<<i<<":"<<sum;}}
    cerr<<endl;
   }
   B+=batch*A;
 }
}
