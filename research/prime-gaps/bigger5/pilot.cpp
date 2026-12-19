// A per-block order-statistic pilot at the larger primorial 1277#.
// Compile with -march=native on an AVX-512 BITALG host.
#include <bits/stdc++.h>
#include <immintrin.h>
#include <gmpxx.h>
using namespace std;
constexpr int P=1277,D=2310,U=643,Q=16384,B=16384;
constexpr double score=42.541;
double cpu(){return double(clock())/CLOCKS_PER_SEC;}
double logn(const mpz_class& x){
    long e;double v=mpz_get_d_2exp(&e,x.get_mpz_t());
    return log(v)+e*log(2.);
}
struct Strike{int q,rem,k[8];};
int main(int argc,char** argv){
    if(argc!=4){cerr<<"pilot first_multiplier blocks keep_per_block\n";return 1;}
    long first=atol(argv[1]);int blocks=atoi(argv[2]),keep=atoi(argv[3]);
    assert(first>0 && blocks>0 && 0<keep && keep<128);
    cout<<setprecision(14);cerr<<setprecision(10);
    mpz_class A=1;
    vector<int>ps;
    double den=1,dens=1;
    for(int q=2;q<=Q;q++){
        bool ok=true;for(int p:ps){if(p*p>q)break;if(q%p==0)ok=false;}
        if(!ok)continue;
        ps.push_back(q);den*=1-1./q;
        if(q<=P){A*=q;dens=den;}
    }
    // Modular classes centered so all primes >11 through P divide the center.
    int r=1;
    mpz_class d=A/D;
    while((r*d-U)%D!=0)++r;
    mpz_class start=A*first+d*r;
    double L=logn(start+A*long(B)*blocks);
    int G=floor(score*L)+1,H=(G+1)/2;
    vector<int>x;
    for(int i=1-G;i<G;i++){
        mpz_class candidate=start+i,g;
        mpz_gcd(g.get_mpz_t(),A.get_mpz_t(),candidate.get_mpz_t());
        if(g==1)x.push_back(i);
    }
    auto index=[&](int y){return int(lower_bound(x.begin(),x.end(),y)-x.begin());};
    int mid=index(0),left=index(-H),right=index(H),len=right-left,planes=(len+7)/8;
    int K=upper_bound(ps.begin(),ps.end(),P)-ps.begin();
    cerr<<"first "<<first<<" r "<<r<<" bound "<<L<<" target "<<G<<" half "<<H<<" survivors "<<len<<" density "<<den<<"\n";
    vector<vector<Strike>> strikes(planes);
    for(int j=K;j<int(ps.size());j++){
        int q=ps[j],a=mpz_fdiv_ui(A.get_mpz_t(),q),b=mpz_fdiv_ui(start.get_mpz_t(),q);
        int inv=1;
        while((inv*a)%q!=1)++inv;
        for(int g=0;g<planes;g++){
            Strike s{q,B%q,{}};
            for(int j=0;j<8&&g*8+j<len;j++)
                s.k[j]=((q*100L-b-x[left+g*8+j])*inv)%q;
            strikes[g].push_back(s);
        }
    }
    vector<unsigned char> bits((planes+1)*B);
    alignas(64) uint16_t counts[B];
    vector<pair<int,int>> rank(B);
    double sieve=0,screen=0,total=0,maxmerit=0;
    long tests=0;
    vector<double> prefix(x.size()+1);
    for(int block=0;block<blocks;block++){
        auto begin=cpu();
        memset(counts,0,sizeof(counts));
        for(int g=0;g<planes;g++){
            auto a=bits.data()+B*g;
            memset(a,0,B);
            for(auto&s:strikes[g]){
                for(int i=0;i<B;i+=s.q){
                    #pragma GCC unroll 8
                    for(int j=0;j<8;j++)a[i+s.k[j]]|=(1<<j);
                }
                for(int& y:s.k){y-=s.rem;if(y<0)y+=s.q;}
            }
            auto mask=_mm512_set1_epi8((1<<min(8,len-g*8))-1);
            for(int i=0;i<B;i+=64){
                auto surviving=_mm512_andnot_si512(_mm512_loadu_si512(a+i),mask);
                auto pop=_mm512_popcnt_epi8(surviving);
                auto add=[&](int j,__m256i c){
                    auto v=_mm512_load_si512(counts+j);
                    _mm512_store_si512(counts+j,_mm512_add_epi16(v,_mm512_cvtepu8_epi16(c)));
                };
                add(i,_mm512_castsi512_si256(pop));add(i+32,_mm512_extracti64x4_epi64(pop,1));
            }
        }
        for(int i=0;i<B;i++)rank[i]={counts[i],i};
        partial_sort(rank.begin(),rank.begin()+keep,rank.end());
        sieve+=cpu()-begin;
        for(int t=0;t<keep;t++){
            auto [survivors,i]=rank[t];
            mpz_class center=start+A*i;
            auto possible=[&](int j){
                return j<left||j>=right||!(bits[(j-left)/8*B+i]&(1<<((j-left)%8)));
            };
            // Probability of an empty interior using the known strike pattern
            // inside the core, and only the wheel outside it.
            double l=logn(center),pr=1/(l*den),raw=1/(l*dens);
            int gap=floor(score*l)+1;
            vector<double> weights(x.size());
            for(int j=0;j<int(x.size());j++){
                weights[j]=(j<left||j>=right)?raw:(possible(j)?pr:0);
                prefix[j+1]=prefix[j]+log1p(-weights[j]);
            }
            int lo=index(1-gap);
            double p=exp(prefix[mid]-prefix[lo]);
            for(int j=lo;j<mid;j++)if(weights[j]){
                int h=index(x[j]+gap);
                p+=weights[j]*exp(prefix[h]-prefix[j+1]);
            }
            total+=p;
            begin=cpu();
            int end[2];
            for(int dir:{-1,1}){
                int j=dir<0?mid-1:mid;
                while(j>=0&&j<int(x.size())){
                    if(possible(j)){
                        mpz_class n=center+x[j],e=n-1,b=2,v;
                        tests++;
                        mpz_powm(v.get_mpz_t(),b.get_mpz_t(),e.get_mpz_t(),n.get_mpz_t());
                        if(v==1&&mpz_probab_prime_p(n.get_mpz_t(),1))break;
                    }
                    j+=dir;
                }
                if(j<0||j>=int(x.size())){cerr<<"outside model span\n";return 2;}
                end[dir>0]=x[j];
            }
            mpz_class lower=center+end[0],upper=center+end[1];
            int width=end[1]-end[0];
            double merit=width/logn(lower);
            if(merit>maxmerit||merit>25){
                mpz_class q;
                mpz_nextprime(q.get_mpz_t(),lower.get_mpz_t());
                assert(q==upper && mpz_probab_prime_p(lower.get_mpz_t(),25) && mpz_probab_prime_p(q.get_mpz_t(),25));
                cout<<merit<<' '<<width<<' '<<first+long(B)*block+i<<' '<<survivors<<' '<<end[0]<<' '<<end[1]<<' '<<lower<<' '<<upper<<endl;
                maxmerit=max(merit,maxmerit);
            }
            screen+=cpu()-begin;
        }
        start+=A*B;
        if(block%8==7||block+1==blocks)
            cerr<<"windows "<<long(block+1)*B<<" selected "<<(block+1)*keep<<" tests "<<tests<<" best "<<maxmerit<<" modeled "<<total<<" sieve "<<sieve<<" screen "<<screen<<" cpu "<<cpu()<<"\n";
    }
}
