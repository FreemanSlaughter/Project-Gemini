// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
#include <bits/stdc++.h>
#include <gmpxx.h>
#define PROFILE331
#include "highengine/sieve.h"
using namespace std;

constexpr int batch=16384, d1=16384, d2=196607, d3=1966079;
constexpr int shortlist=128, finalists=12, keep=2;
constexpr double record=42.540184521014;
double cpu(){return double(clock())/CLOCKS_PER_SEC;}
double logn(const mpz_class& x){
    long e;
    double f=mpz_get_d_2exp(&e,x.get_mpz_t());
    return log(f)+e*log(2.);
}

// Strike all odd positions of a window. Phases use the absolute multiplier,
// so no updates are required at block boundaries. See README for the bounds.
struct Tail {
    struct alignas(64) Pack { uint64_t a[8],b[8],end[8],q[8]; };
    vector<Pack> packs;
    int cells;
    static uint64_t phase(uint64_t x,uint64_t q){
        return ((__uint128_t(x)<<64)+q-1)/q;
    }
    void add(int p,const mpz_class& A,const mpz_class& first){
        uint64_t a=p-mpz_fdiv_ui(A.get_mpz_t(),p);
        uint64_t b=(p-mpz_fdiv_ui(first.get_mpz_t(),p))%p;
        if(a&1)a+=p;
        if(b&1)b+=p;
        unsigned j=n++%8;
        if(!j)packs.emplace_back(Pack{});
        auto& pack=packs.back();
        pack.a[j]=phase(a/2,p);
        pack.b[j]=phase(b/2,p);
        pack.end[j]=cells>=p ? UINT64_MAX : phase(cells,p);
        pack.q[j]=p;
    }
    int n=0;
    void mark(uint32_t mult,uint8_t *bits)const{
        auto m=_mm512_set1_epi64(mult);
        for(const auto &v:packs){
            auto x=_mm512_add_epi64(_mm512_mullo_epi64(m,_mm512_load_si512(v.a)),_mm512_load_si512(v.b));
            unsigned mask=_mm512_cmplt_epu64_mask(x,_mm512_load_si512(v.end));
            if(!mask)continue;
            alignas(64) uint64_t tmp[8];
            _mm512_store_si512(tmp,x);
            while(mask){
                int j=__builtin_ctz(mask);
                mask&=mask-1;
                int k=(__uint128_t(tmp[j])*v.q[j])>>64;
                assert(k<cells);
                for(;k<cells;k+=int(v.q[j]))bits[k]=1;
            }
        }
    }
};

struct Window{
    long m;
    vector<int> x;
    bool operator<(const Window& w)const{return make_pair(x.size(),m)<make_pair(w.x.size(),w.m);}
};
struct Summary{
    int tests=0,stops=0,count=0,changes=0;
    double top=0,total=0,rank=0,screen=0;
    long best=0;
};

// The wheel model only needs the positions from -G+1 through G-1.
// Reject events where either endpoint is among the first K survivors.
double likelihood(const vector<int>& x,const vector<int>& outside,int H,int K,double L,double wheel,double full){
    int G=1+int(record*L);
    assert(G>=2*H);
    double p=1/(L*full), raw=1/(L*wheel);
    int left=lower_bound(x.begin(),x.end(),0)-x.begin();
    int right=int(x.size())-left;
    assert(left>=K && right>=K);
    vector<int> all;
    for(int a:outside)if(a<=-1-H && a>-G)all.push_back(a);
    int first=all.size(),mid=first+left;
    all.insert(all.end(),x.begin(),x.end());
    for(int a:outside)if(a>=H && a<G)all.push_back(a);
    int last=first+int(x.size());
    vector<double> prefix(all.size()+1);
    double lp=log1p(-p),lr=log1p(-raw);
    for(int i=0;i<int(all.size());i++)prefix[i+1]=prefix[i]+(i>=first && i<last ? lp:lr);
    // If the nearest left prime is at or before -G, any eligible right endpoint suffices.
    double win=exp(prefix[mid+K]);
    int j=mid+K;
    for(int i=0;i<mid-K;i++){
        while(j<int(all.size()) && all[j]<all[i]+G)++j;
        win+=(i>=first?p:raw)*exp(prefix[j]-prefix[i+1]);
    }
    return win;
}

int main(int argc,char**argv){
    if(argc!=6)throw runtime_error("cascade P D U first_multiplier blocks");
    const int P=stoi(argv[1]),D=stoi(argv[2]),U=stoi(argv[3]),blocks=stoi(argv[5]);
    const long first=stol(argv[4]),end=first+long(batch)*blocks;
    assert(first>=1 && blocks>0 && end<=UINT32_MAX && U>0 && U<D && gcd(U,D)==1);
    mpz_class A=1;
    vector<int> primes;
    vector<bool> composite(d3+1);
    double density=1,wheel=1;
    for(int q=2;q<=d3;q++)if(!composite[q]){
        primes.push_back(q);
        density*=1-1./q;
        if(q<=P){A*=q;wheel=density;}
        if(q<=d3/q)for(int j=q*q;j<=d3;j+=q)composite[j]=true;
    }
    assert(A%D==0 && !composite[P] && P<d1);
    mpz_class unit=A/D;
    int r=0;
    while(r<D && (unit*r)%D!=U)++r;
    assert(r<D);
    mpz_class B=unit*r;
    const int H=(1+int(record*logn(A*first+B)))/2;
    const int maxG=1+int(record*logn(A*end+B));
    const int K=round(1.15*logn(A*first+B)*density);
    assert(H>0 && H<65536 && K>0);
    vector<int> core,outside;
    vector<char> struck(2*maxG);
    for(int q:primes){
        if(q>P)break;
        for(int i=(maxG-mpz_fdiv_ui(B.get_mpz_t(),q)+q)%q;i<2*maxG;i+=q)struck[i]=1;
    }
    for(int i=1-maxG;i<maxG;i++)if(!struck[i+maxG]){
        (i>=-H && i<H?core:outside).push_back(i);
    }
    const int origin=-H+(H&1);
    assert(mpz_odd_p(B.get_mpz_t()));
    gapplane::Sieve sieve(core.size());
    vector<uint16_t> roots(core.size());
    Tail second,third;
    second.cells=third.cells=H;
    for(int q:primes)if(q>P){
        if(q<=d1){
            int a=mpz_fdiv_ui(A.get_mpz_t(),q),b=mpz_fdiv_ui(B.get_mpz_t(),q),inv=1;
            while(a*inv%q!=1)++inv;
            for(int i=0;i<int(core.size());i++){
                long z=-(long(core[i])+b)*inv-first;
                roots[i]=(z%q+q)%q;
            }
            sieve.add(q,roots.data());
        }else (q<=d2?second:third).add(q,A,B+origin);
    }
    vector<uint8_t> bits(H);
    auto expand=[&](Window w,const Tail& tail){
        fill(bits.begin(),bits.end(),0);
        tail.mark(w.m,bits.data());
        auto cut=remove_if(w.x.begin(),w.x.end(),[&](int i){return bits[(i-origin)/2];});
        w.x.erase(cut,w.x.end());
        return w;
    };
    long bestm=0;
    double best=0;
    int lo=0,hi=0;
    Summary stats[3];
    double setup=cpu(),common=0;
    cerr<<setprecision(14)<<"P "<<P<<" r "<<r<<" H "<<H<<" wheel "<<core.size()<<" K "<<K<<" setup "<<setup<<'\n';
    cout<<"policy\tmultiplier\tsurvivors\ttests\tleft\tright\tprobability\n"<<setprecision(14);
    vector<pair<int,int>> ranks(batch);
    for(int block=0;block<blocks;block++){
        double t=cpu();
        sieve.run();
        for(int i=0;i<batch;i++)ranks[i]={int(core.size())-sieve.counts[i],i};
        partial_sort(ranks.begin(),ranks.begin()+shortlist,ranks.end());
        common+=cpu()-t;
        auto make=[&](int k){
            auto [count,i]=ranks[k];
            Window w{first+long(batch)*block+i,{}};
            w.x.reserve(count);
            int cursor=0;
            while(true){
                int j=sieve.next(i,cursor,core.size());
                if(j<0)break;
                w.x.push_back(core[j]);
            }
            assert(int(w.x.size())==count);
            return w;
        };
        vector<Window> two;
        double shared=0;
        for(int policy=0;policy<3;policy++){
            auto& report=stats[policy];
            vector<Window> final;
            t=cpu();
            if(policy==1){
                for(int j=0;j<shortlist;j++)two.push_back(expand(make(j),second));
                partial_sort(two.begin(),two.begin()+finalists,two.end());
                shared=cpu()-t;
                t=cpu();
            }
            int count=policy==2?finalists:keep;
            for(int j=0;j<count;j++){
                Window w=policy?two[j]:expand(make(j),second);
                final.push_back(expand(move(w),third));
            }
            partial_sort(final.begin(),final.begin()+keep,final.end());
            report.rank+=cpu()-t+(policy?shared:0);
            for(int j=0;j<keep;j++){
                const auto& w=final[j];
                const auto& x=w.x;
                int i=(w.m-first)%batch;
                if(i!=ranks[0].second && i!=ranks[1].second)++report.changes;
                report.count+=x.size();
                mpz_class center=A*w.m+B;
                double L=logn(center);
                double prob=likelihood(x,outside,H,K,L,wheel,density);
                report.total+=prob;
                t=cpu();
                int start=report.tests;
                int mid=lower_bound(x.begin(),x.end(),0)-x.begin();
                auto prime=[&](int id){
                    assert(id>=0 && id<int(x.size()));
                    mpz_class n=center+x[id],e=n-1,a=2,y;
                    ++report.tests;
                    mpz_powm(y.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),n.get_mpz_t());
                    return y==1 && mpz_probab_prime_p(n.get_mpz_t(),1);
                };
                int a=mid-1,b=mid;
                bool stop=false;
                for(int k=0;k<K;k++){
                    if(prime(a--) || prime(b++)){stop=true;break;}
                }
                int left=0,right=0;
                if(stop)++report.stops;
                else{
                    while(!prime(a))--a;
                    while(!prime(b))++b;
                    left=x[a];right=x[b];
                    double merit=(right-left)/logn(center+left);
                    if(merit>report.top)report.top=merit,report.best=w.m;
                    if(merit>best)best=merit,bestm=w.m,lo=left,hi=right;
                }
                report.screen+=cpu()-t;
                cout<<policy<<'\t'<<w.m<<'\t'<<x.size()<<'\t'<<report.tests-start<<'\t'<<left<<'\t'<<right<<'\t'<<prob<<'\n';
            }
        }
    }
    cerr<<"blocks "<<blocks<<" first "<<first<<" common "<<common<<'\n';
    for(int i=0;i<3;i++){
        const auto& s=stats[i];
        double cost=setup+common+s.rank+s.screen;
        cerr<<i<<' '<<s.changes<<' '<<s.count<<' '<<s.tests<<' '<<s.stops<<' '<<s.total<<' '<<s.best<<' '<<s.top<<' '<<s.rank<<' '<<s.screen<<' '<<cost<<' '<<s.total/cost<<'\n';
    }
    if(bestm){
        mpz_class p=A*bestm+B+lo,q=p+hi-lo,y;
        mpz_nextprime(y.get_mpz_t(),p.get_mpz_t());
        assert(y==q && mpz_probab_prime_p(p.get_mpz_t(),25) && mpz_probab_prime_p(q.get_mpz_t(),25));
        cerr<<"best "<<bestm<<' '<<lo<<' '<<hi<<' '<<p<<' '<<q<<'\n';
    }
    cerr<<"cpu "<<cpu()<<'\n';
}
