#include <cstring>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <vector>
#include <numeric>
#include <cassert>
#include <ctime>
#include <gmpxx.h>
#include <immintrin.h>
using namespace std;
using U=uint32_t; using C=uint8_t;
double elapsed(){return double(clock())/CLOCKS_PER_SEC;}
constexpr int P=331, SHIFT=1320; constexpr double goal=42.55;
constexpr int B=65536;
struct Sieve {
 U q, rem, k[8];
 inline void hit(C* a) const {
  a[k[0]]|=1;a[k[1]]|=2;a[k[2]]|=4;a[k[3]]|=8;
  a[k[4]]|=16;a[k[5]]|=32;a[k[6]]|=64;a[k[7]]|=128;
 }
};
int main(int argc,char**argv){
 if(argc!=6&&argc!=7){cerr<<"seek Q t0 selected-per-block seconds horizon [stop-blocks]\n";return 2;}
 int Q=atoi(argv[1]);long t0=atol(argv[2]);int keep=atoi(argv[3]);double limit=atof(argv[4]);int maxblocks=atoi(argv[5]);
 int stopblocks=argc==7?atoi(argv[6]):maxblocks;assert(stopblocks>=1&&stopblocks<=maxblocks);
 assert(Q>P&&Q<B&&t0>0&&maxblocks>0&&keep>0&&keep<B);
 cout<<setprecision(13);cerr<<setprecision(9);
 vector<int> ps;
 for(int i=2;i<=Q;i++){bool ok=1;for(int q:ps){if(q*q>i)break;if(i%q==0){ok=0;break;}}if(ok)ps.push_back(i);}
 int K=upper_bound(ps.begin(),ps.end(),P)-ps.begin();
 mpz_class A=1; for(int k=0;k<K;k++)A*=ps[k];
 double L=log(A.get_d())+log(t0+long(B)*maxblocks+1);
 int H=ceil(goal*L/2), W=H+SHIFT;
 vector<int> weight(2*W+1),cv(2*W+1);
 for(int x=-W;x<=W;x++)for(int s=-SHIFT;s<=SHIFT;s+=SHIFT)weight[x+W]+=abs(x-s)<=H;
 vector<int> best;int minscore=1e9;
 int previous=1e9;
 for(int u=1;u<=105;u+=2)if(gcd(u,210)==1){
  vector<int> r(K);fill(cv.begin(),cv.end(),0);
  for(int k=0;k<K;k++){int p=ps[k];r[k]=(W-(p<=7?u:0))%p;
   for(int i=r[k];i<=2*W;i+=p) ++cv[i];}
  int before=0;for(int i=0;i<=2*W;i++)if(!cv[i])before+=weight[i];previous=min(previous,before);
  for(int round=0;round<3;round++){
   bool changed=false;
   for(int k=K-1;k>=4;k--){int p=ps[k];
    for(int i=r[k];i<=2*W;i+=p)--cv[i];
    int scores[P]={};
    for(int i=0;i<=2*W;i++)if(!cv[i])scores[i%p]+=weight[i];
    int out=max_element(scores,scores+p)-scores;
    if(scores[out]>scores[r[k]]){r[k]=out;changed=true;}
    for(int i=r[k];i<=2*W;i+=p)++cv[i];
   }
   if(!changed)break;
  }
  int score=0;for(int i=0;i<=2*W;i++)if(!cv[i])score+=weight[i];
  if(score<minscore){best=r;minscore=score;}
 }
 mpz_class M=1,offset=0;fill(cv.begin(),cv.end(),0);
 for(int k=0;k<K;k++){int p=ps[k];
  while((offset+best[k]-W)%p!=0)offset+=M;
  M*=p;
  for(int i=best[k];i<=2*W;i+=p)++cv[i];
 }
 assert(M==A);
 vector<int> xs;
 for(int i=0;i<=2*W;i++)if(!cv[i])xs.push_back(i-W);
 cerr<<"base "<<A<<" residue "<<offset<<" logmax "<<L<<" half "<<H<<" union "<<xs.size()<<" score "<<previous<<"/3 -> "<<minscore<<"/3\n";
 mpz_class start=offset+t0*A;
 vector<int> inv(Q+1),r0(Q+1);double survive=1;
 for(int k=K;k<(int)ps.size();k++){
  int q=ps[k];int a=mpz_fdiv_ui(A.get_mpz_t(),q);
  long t=0,u=1,v=q,z=a;
  while(z){long f=v/z;t-=f*u;v-=f*z;swap(t,u);swap(v,z);}
  inv[q]=(t%q+q)%q;assert(long(a)*inv[q]%q==1);r0[q]=mpz_fdiv_ui(start.get_mpz_t(),q);
  survive*=1.0-1.0/q;
 }
 int n=xs.size(),planes=(n+7)/8,mid=lower_bound(xs.begin(),xs.end(),0)-xs.begin();
 vector<vector<Sieve>> table(planes);
 int bounds[6]={0};
 bounds[1]=lower_bound(xs.begin(),xs.end(),-H)-xs.begin();
 bounds[2]=lower_bound(xs.begin(),xs.end(),-H+SHIFT)-xs.begin();
 bounds[3]=upper_bound(xs.begin(),xs.end(),H-SHIFT)-xs.begin();
 bounds[4]=upper_bound(xs.begin(),xs.end(),H)-xs.begin();
 bounds[5]=n;
 for(int g=0;g<planes;g++){
  auto& row=table[g];row.reserve(ps.size()-K);
  for(int k=K;k<(int)ps.size();k++){
   int q=ps[k];Sieve s{U(q),U(B%q),{}};
   for(int j=0;j<8&&8*g+j<n;j++)s.k[j]=((q*100L-r0[q]-xs[8*g+j])*inv[q])%q;
   row.push_back(s);
  }
 }
 vector<C> bits(planes*B+Q);
 static uint16_t scores[5][B];
 long tests=0,chosen=0;double top=0,sievetime=0,prptime=0;
 mpz_class center,candidate,nminus,res,base=2;
 cerr<<"Q "<<Q<<" survive "<<survive<<" offsets "<<bounds[3]<<" "<<bounds[4]-bounds[1]<<" "<<n-bounds[2]<<" setup "<<elapsed()<<"\n";
 for(int block=0;block<stopblocks&&elapsed()<limit;block++){
  double now=elapsed();
  for(int g=0;g<planes;g++){
   C* a=bits.data()+B*g;memset(a,0,B);
   for(auto&s:table[g]){
    Sieve old=s;U q=old.q;
    for(U i=0;i<B;i+=q)old.hit(a+i);
    for(int j=0;j<8;j++)s.k[j]=old.k[j]-old.rem+((old.k[j]<old.rem)?q:0);
   }
  }
  for(int part=0;part<5;part++){
   int beg=bounds[part],end=bounds[part+1];
   memset(scores[part],0,sizeof(scores[part]));
   for(int group=beg/8;group*8<end;group+=24){
    int last=min(group+24,(end+7)/8);
    C mask[24];for(int g=group;g<last;g++){int lo=max(0,beg-8*g),hi=min(8,end-8*g);mask[g-group]=((1<<hi)-(1<<lo));}
    for(int i=0;i<B;i+=64){
     __m512i r=_mm512_setzero_si512();
     for(int g=group;g<last;g++){
      __m512i b=_mm512_loadu_si512(bits.data()+g*B+i);
      b=_mm512_andnot_si512(b,_mm512_set1_epi8(mask[g-group]));
      r=_mm512_add_epi8(r,_mm512_popcnt_epi8(b));
     }
     auto add=[&](__m256i z,int dx){
      auto ptr=scores[part]+i+dx;
      _mm512_storeu_si512(ptr,_mm512_add_epi16(_mm512_loadu_si512(ptr),_mm512_cvtepu8_epi16(z)));
     };
     add(_mm512_castsi512_si256(r),0);add(_mm512_extracti64x4_epi64(r,1),32);
    }
   }
  }
  static int hist[8192],cut=0;static uint16_t count[B];
  for(int i=0;i<B;i++){
   auto a=scores[0][i],b=scores[1][i],c=scores[2][i],d=scores[3][i],e=scores[4][i];
   count[i]=c+min({a+b,b+d,d+e});
   if(!block)hist[count[i]]++;
  }
  if(!block){int m=0;while(m<keep)m+=hist[cut++];cut--;cerr<<"cut "<<cut<<" first "<<m<<"\n";}
  sievetime+=elapsed()-now;
  now=elapsed();
  for(int i=0;i<B;i++){
   if(count[i]>cut)continue;
   if((chosen++%128)==0&&elapsed()>=limit)break;
   center=start+i*A;int found[2]={0,0};
   for(int dir:{-1,1}){
    int pos=(dir<0?mid-1:mid);
    int stop=(dir<0?-1:n);
    while(pos!=stop){
     if(!(bits[(pos>>3)*B+i]&(1<<(pos&7)))){
      tests++;candidate=center+xs[pos];nminus=candidate-1;
      mpz_powm(res.get_mpz_t(),base.get_mpz_t(),nminus.get_mpz_t(),candidate.get_mpz_t());
      if(res==1&&mpz_probab_prime_p(candidate.get_mpz_t(),1))break;
     }
     pos+=dir;
    }
    if(pos==stop){
     int x=dir*(W+1);
     while(true){candidate=center+x;if(mpz_probab_prime_p(candidate.get_mpz_t(),1))break;x+=dir;}
     found[dir>0]=x;
    }else found[dir>0]=xs[pos];
   }
   int gap=found[1]-found[0];
   double merit=gap/log(center.get_d());
   if(merit>top||merit>=26){
    mpz_class p=center+found[0],q=center+found[1],zz;
    mpz_nextprime(zz.get_mpz_t(),p.get_mpz_t());
    assert(zz==q&&mpz_probab_prime_p(p.get_mpz_t(),35)&&mpz_probab_prime_p(q.get_mpz_t(),35));
    top=max(top,merit);
    cout<<merit<<" "<<gap<<" "<<t0+(long)B*block+i<<" "<<found[0]<<" "<<found[1]<<" "<<p<<" "<<q<<endl;
   }
  }
  prptime+=elapsed()-now;
  start+=A*B;
  if(block%4==0||block+1==stopblocks||elapsed()>=limit){
   cerr<<"block "<<block+1<<" centers "<<(block+1)*B<<" selected "<<chosen<<" tests "<<tests<<" best "<<top<<" sieve "<<sievetime<<" PRP "<<prptime<<" clock "<<elapsed()<<"\n";
  }
 }
}
