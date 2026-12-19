#include <bits/stdc++.h>
#include <gmpxx.h>
#include "../rounds/vector205/test.h"
#include "sieve.h"
using namespace std;
using U=uint64_t;
const int batch=gapplane::Batch,N=3950,words=6;
struct Row{U bits[words];};
struct Work{int row, found[2],side; Row left; U center[4];};
int main(int argc,char**argv){
 if(argc!=5){cerr<<"search COVER_LINE START BLOCKS CUTOFF\n";return 1;}
 int which=atoi(argv[1]),blocks=atoi(argv[3]),cut=atoi(argv[4]);
 long first=atol(argv[2]);
 vector<int> primes;
 for(int q=2;q<=7000;q++){bool ok=1;for(int p:primes){if(p*p>q)break;if(q%p==0){ok=0; break;}}if(ok)primes.push_back(q);}
 ifstream f("cover/custom.3950.137");string s;
 for(int i=0;i<which;i++)getline(f,s);
 istringstream data(s);int length=0; data>>length;assert(length>320&&length<384);
 mpz_class A=1,B=0;
 bool covered[N]={};
 for(int p:primes){
  if(p>137)break;
  int r;data>>r;assert(data);
  for(int j=r;j<N;j+=p)covered[j]=1;
  while((B+r)%p!=0)B+=A;
  A*=p;
 }
 vector<int> xs;
 for(int j=0;j<N;j++)if(!covered[j])xs.push_back(j);
 assert(xs.size()==length);
 B+=A*first;
 mpz_class last=B+(long)batch*blocks*A+N;
 assert(mpz_sizeinbase(last.get_mpz_t(),2)<=205 && first>=1);
 int mid=lower_bound(xs.begin(),xs.end(),N/2)-xs.begin();
 // Place the left half backwards, each side in increasing distance from the middle.
 reverse(xs.begin(),xs.begin()+mid);
 gapplane::Sieve sieve;
 for(int q:primes)if(q>137){
   int inv=1;
   int a=mpz_fdiv_ui(A.get_mpz_t(),q),b=mpz_fdiv_ui(B.get_mpz_t(),q);
   while((inv*a)%q!=1)++inv;
   uint16_t starts[words*64];
   for(int i=0;i<length;i++)starts[i]=(q-(b+xs[i])*inv%q)%q;
   sieve.add(q,length,starts);
 }
 vector<Work> jobs; jobs.reserve(1024);
 long tests=0,tried=0,seen=0;
 int best=0;double bestmerit=0;
 int hist[385]={};
 mpz_class test,center;
 int rindices[8],X[8];
 uint64_t vals[8][4];
 for(int blk=0;blk<blocks;blk++){
   sieve.run();
   jobs.clear();
   for(int i=0;i<batch;i++){
     int c=length-sieve.counts[i];
     hist[c]++; if(c>cut)continue;
     Row r;
     sieve.get(i,r.bits);
     for(U& x:r.bits)x=~x;
     r.bits[5]&=(1UL<<(length-320))-1;
     jobs.push_back({i,{-1,-1},0,r,{}});
     // Each surviving window uses the same center for all its screens.
     test=B+i*A;
     memcpy(jobs.back().center,mpz_limbs_read(test.get_mpz_t()),mpz_size(test.get_mpz_t())*sizeof(U));
   }
   seen+=batch;tried+=jobs.size();
   // Each lane tests the nearest remaining unsieved integer on one side.
   // Once both primes are found, recompute high-scoring gaps independently.
   auto get=[&](Work& w,int side)->int{
     int low=side?mid:0,high=side?length:mid;
     for(int j=low/64;j<=(high-1)/64;j++){
       U m=w.left.bits[j]; if(j==low/64)m&=~0UL<<(low%64);
       if(!m)continue;
       int h=__builtin_ctzll(m);int id=64*j+h;
       if(id>=high)break;
       w.left.bits[j]^=1UL<<h;return xs[id];
     }return -1;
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
     double merit=(hi-lo)/log(center.get_d());
     if(merit>bestmerit || merit>24){
       mpz_class p=center+lo,q=center+hi,z;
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
       int& r=rindices[i];vals[i][0]=3;vals[i][1]=vals[i][2]=vals[i][3]=0;
       while(true){
         if(r<0){if(next==jobs.size())break;r=next++;}
         Work& w=jobs[r];
         if(w.found[0]>=0&&w.found[1]>=0){
           if(w.found[1]-w.found[0]>best || w.found[1]-w.found[0]>3200)finish(w);
           r=-1;continue;
         }
         if(w.found[w.side]>=0)w.side^=1;
         int x=get(w,w.side);
         if(x<0){finish(w);r=-1;continue;}
         X[i]=x;
         memcpy(vals[i],w.center,sizeof(w.center));
         vals[i][0]+=U(x);
         if(vals[i][0]<U(x)){
           for(int j=1;j<4;j++) if(++vals[i][j])break;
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
