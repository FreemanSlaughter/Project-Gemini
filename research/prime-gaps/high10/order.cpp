// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
// Compare matched 439#, 449# with two omissions, and two extra exchanges.
#include <bits/stdc++.h>
using namespace std;
constexpr int W=15200, H=W/2, MAX=19000;
vector<int> primes;
double base_ln,normal;
struct Pattern{
    vector<int> r;
    double mass=0,ratio=0;
    int count=0;
    bool operator<(const Pattern &b)const{return mass==b.mass?r<b.r:mass>b.mass;}
};
vector<int> small;
void score(Pattern &a){
    double logA=0,cond=1;
    for(int p:primes)if(a.r[p]>=0){logA+=log(p);cond*=p/(p-1.);}
    double ln=logA+log(10485761.+131072.),p=cond/ln;
    a.ratio=exp(logA-base_ln);
    int g=1+int(42.540184521013998*ln),k=lround(56*normal/cond);
    assert(g>W && g<MAX);
    vector<int> x,y;
    // All choices in this family agree on every prime below 373 other than 211.
    bool blocked[2*MAX]={};
    for(int q:primes)if((q==211||q>=373)&&a.r[q]>=0)
        for(int j=(a.r[q]+MAX-H)%q;j<2*MAX;j+=q)blocked[j]=true;
    a.count=0;
    for(int j:small){
        int d=j-MAX;
        if(!blocked[j] && d>=-g && d<g){
            (d<0?x:y).push_back(abs(d));
            a.count+= d>=-H && d<H;
        }
    }
    reverse(x.begin(),x.end());
    int j=y.size();
    double power[6000];
    assert((x.size()+y.size())<6000 && x.size()>size_t(k) && y.size()>size_t(k));
    power[0]=1.;
    for(int i=1;i<=int(x.size()+y.size());i++)power[i]=power[i-1]*(1-p);
    a.mass=power[x.size()+k];
    for(int i=k;i<int(x.size());i++){
        while(j>k && x[i]+y[j-1]>=g)--j;
        a.mass+=p*power[i+j];
    }
}
void emit(const Pattern &a,int parent,string arm){
    cout<<parent<<' '<<arm<<' '<<a.ratio<<' '<<a.mass<<' '<<a.count;
    for(int p:primes)cout<<' '<<a.r[p];cout<<'\n';
}
int main(){
    base_ln=0;normal=1.;
    for(int p=2;p<=16384;p++){
        bool ok=true;
        for(int d=2;d*d<=p;d++)if(!(p%d)){ok=false;break;}
        if(ok){
            normal*=p/(p-1.);
            if(p<=541)primes.push_back(p);
            if(p<=439)base_ln+=log(p);
        }
    }
    int i,origin;
    cout<<setprecision(15);
    while(cin>>i>>origin){
        Pattern common;common.r.assign(542,-1);
        vector<char> initial(2*MAX,1);
        for(int p:primes){
            if(p<=401)cin>>common.r[p];
            else if(p<=439)common.r[p]=origin%p;
            if(p<373 && p!=211)
                for(int j=(common.r[p]+MAX-H)%p;j<2*MAX;j+=p)initial[j]=0;
        }
        small.clear();
        for(int j=0;j<2*MAX;j++)if(initial[j])small.push_back(j);
        int m;cin>>m;
        if(m<0){
            vector<Pattern> all;
            for(int r=0;r<211;r++)if(r!=origin%211){
                common.r[211]=r;score(common);all.push_back(common);
            }
            sort(all.begin(),all.end());
            for(const auto &a:all)emit(a,i,"candidate");
            continue;
        }
        common.r[211]=m;score(common);
        emit(common,i,"base");
        vector<Pattern> pool;
        for(int p:primes)if(p>=373 && p<=439)
            for(int q:primes)if(q>p && q<=439){
                Pattern a=common;
                a.r[p]=a.r[q]=-1;
                a.r[443]=origin%443;a.r[449]=origin%449;
                score(a);
                pool.push_back(a);
            }
        sort(pool.begin(),pool.end());
        emit(pool.front(),i,"pair");
        vector<Pattern> step;
        for(int j=0;j<8;j++){
            const Pattern &a=pool[j];
            for(int p:primes)if(p>=373 && p<=439 && a.r[p]>=0)
                for(int q:primes)if(q>449){
                    Pattern b=a;b.r[p]=-1;b.r[q]=origin%q;score(b);
                    step.push_back(b);
                }
        }
        sort(step.begin(),step.end());
        Pattern best=step.front();best.mass=0;
        for(int j=0;j<12;j++){
            const Pattern &a=step[j];
            for(int p:primes)if(p>=373 && p<=439 && a.r[p]>=0)
                for(int q:primes)if(q>449 && a.r[q]<0){
                    Pattern b=a;b.r[p]=-1;b.r[q]=origin%q;score(b);
                    if(b.ratio>=1.48 && b.ratio<=2.85 && b.mass>best.mass)best=b;
                }
        }
        assert(best.mass>0);emit(best,i,"beam");
    }
}
