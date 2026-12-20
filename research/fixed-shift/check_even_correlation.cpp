// Critical even-factor weight on powers of two. No floating point.
// g++ -std=c++17 -O3 -Wall -Wextra check_even_correlation.cpp -lgmpxx -lgmp
#define GEMINI_KERNEL_ONLY
#include "check_integral.cpp"
#undef GEMINI_KERNEL_ONLY
#include <array>

namespace critical {
constexpr int top=1<<24;
constexpr I unit=10000000000000000LL;
constexpr I R=10000000000LL;
struct Interval { I lo=0,hi=0; };
using small=std::int64_t;
struct Log {small lo,hi;};
vector<Log> logs(top+1);
vector<int> spf(top+1);

Log atanh2(I t){
    // 2*atanh(1/t), t>=3. Repeated floor division computes the
    // floor for each term exactly. Remainder after 20 terms < 1 unit.
    check(t>=3,"atanh");
    I power=2*unit/t, s=0;
    for(int i=0;i<20 && power;++i){
        s+=power/(2*i+1);
        power/=t*t;
    }
    return {small(s),small(s+21)};
}
void init(){
    auto two=atanh2(3);
    for(int n=2;n<=top;++n){
        // log n = log floor(n/2) + log 2 [+ log(n/(n-1))].
        Log prev=logs[n/2], extra=(n%2 ? atanh2(2*I(n)-1) : Log{0,0});
        logs[n]={prev.lo+two.lo+extra.lo,prev.hi+two.hi+extra.hi};
        check(logs[n].hi-logs[n].lo<=1100,"log enclosure");
        if(!spf[n]){
            spf[n]=n;
            if(n<=top/n) for(int j=n*n;j<=top;j+=n) if(!spf[j]) spf[j]=n;
        }
    }
}

I down(I x,I y){
    check(y>0,"positive denominator");
    return x/y-(x%y<0);
}
Interval score(int n){
    if(n%2==0 || spf[n]==n) return {};
    int m=n,largest=0, k=0;
    std::array<int,256> d{};
    d[0]=1;
    while(m>1){
        largest=spf[m];
        m/=largest;
        if(m%largest==0) return {};
        check(k<8,"factor count");
        for(int j=0;j<(1<<k);++j) d[(1<<k)+j]=-largest*d[j];
        ++k;
    }
    auto a=logs[n];
    I lo=0,hi=0;
    for(int j=0;j<(1<<k);++j){
        int b=std::abs(d[j]);
        if(b>n/b) continue;
        auto v=logs[b];
        I l=a.lo-2*v.hi, h=a.hi-2*v.lo;
        if(d[j]<0) {lo-=h; hi-=l;}
        else {lo+=l; hi+=h;}
    }
    if(k%2 || (k>=4 && largest>n/largest)){
        check(lo<=0 && hi>=0,"exact zero");
        return {};
    }
    if(k==2){
        check(lo<=2*logs[spf[n]].hi && hi>=2*logs[spf[n]].lo,"semiprime");
    }
    if(k==4){
        I l=std::min(4*logs[spf[n]].lo,2*a.lo-4*logs[largest].hi);
        I h=std::min(4*logs[spf[n]].hi,2*a.hi-4*logs[largest].lo);
        check(lo<=-l && hi>=-h && h>=0,"four primes");
    }
    I x=down(R*lo,lo<0?a.lo:a.hi), y=-down(-R*hi,hi<0?a.hi:a.lo);
    check(-256*R<=x && x<=y && y<=256*R,"scaled weight");
    return {x,y};
}
Interval mul(Interval a,Interval b){
    std::array<I,4> w={a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi};
    auto p=std::minmax_element(w.begin(),w.end());
    return {*p.first,*p.second};
}
Range rational(Interval a){return {frac(a.lo,R*R),frac(a.hi,R*R)};}
void run(){
    init();
    auto s2=singular_series(),l=log_ratio(2,1);
    std::cout<<"Dyadic intervals [X,2X]. Each displayed ratio uses M = S_2 X/log(X)^2.\n"
             <<"X twins positive_product/M negative_magnitude/M signed_product/M twins/M\n";
    for(int i=8;i<=23;++i){
        int x=1<<i,twins=0;
        Interval last{},pos{},neg{};
        for(int n=x+1;n<2*x;n+=2){
            auto b=score(n);
            if(n>=x+3){
                auto v=mul(last,b);
                pos.lo+=std::max(I(0),v.lo); pos.hi+=std::max(I(0),v.hi);
                neg.lo+=std::max(I(0),-v.hi); neg.hi+=std::max(I(0),-v.lo);
                twins+=(spf[n]==n && spf[n-2]==n-2);
            }
            last=b;
        }
        Range m={s2.lo*x/(i*i*l.hi*l.hi),s2.hi*x/(i*i*l.lo*l.lo)};
        Interval value={pos.lo-neg.hi,pos.hi-neg.lo};
        std::cout<<x<<" "<<twins<<" "<<show(divide(rational(pos),m),6)<<" "
                 <<show(divide(rational(neg),m),6)<<" "
                 <<show(divide(rational(value),m),6)<<" "
                 <<show(divide({twins,twins},m),6)<<"\n";
    }
}
}
int main(){critical::run();}
