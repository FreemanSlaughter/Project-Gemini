// Finite comparisons of the two distinct distance-two coefficients.
#define GEMINI_KERNEL_ONLY
#include "check_integral.cpp"
#undef GEMINI_KERNEL_ONLY

Range minor(int k,const vector<uint32_t>& v,int pairs,const Range& m){
    const int x=k*k*k*k;
    int count=std::accumulate(v.begin(),v.end(),0);
    const auto a=autocorrelation(v);
    check(a[x]==unsigned(count) && a[x-2]==unsigned(pairs),"pair check");
    for(int i=0;i<=x;++i)
        check(a[i]==a[2*x-i] && a[i]<=unsigned(count),"coefficient size");
    // |folded weight * Ramanujan sum| <= 2*(6250001)*50 < 2^31.
    Range r=major_arcs(k,x,a,count);
    return divide({pairs-r.hi,pairs-r.lo},m);
}

void test(int k,const Range& s2){
    check(k>=4 && k<=50,"K out of range");
    int x=k*k*k*k;
    const auto prime=primes(2*x);
    vector<uint32_t> c(x+1),prod(x+1);
    vector<int> rest(x+1);
    std::iota(rest.begin(),rest.end(),x);
    vector<int> omega(x+1);
    for(int p=2;p*p<=2*x;++p) if(prime[p]){
        for(int i=(p-x%p)%p;i<=x;i+=p)
            while(rest[i]%p==0) {++omega[i];rest[i]/=p;}
    }
    int t=0,cc=0,ss=0;
    for(int i=0;i<=x;++i){
        int n=x+i;
        omega[i]+=(rest[i]>1);
        check((omega[i]==1)==prime[n],"factor counts");
        c[i]=omega[i]>=2;
        prod[i]=omega[i]==2 || omega[i]==3;
        for(int p=2;p*p*p<k*k;++p) if(n%p==0){
            if(p*p<k) c[i]=0;
            prod[i]=0;
        }
        check(prod[i]<=c[i],"nested populations");
        if(i>=2){
            t+=prime[n] && prime[n-2];
            ss+=prod[i]*prod[i-2];
            cc+=c[i]*c[i-2];
        }
    }
    Range l=log_x(k),m{s2.lo*x/(l.hi*l.hi),s2.hi*x/(l.lo*l.lo)};
    auto v=minor(k,c,cc,m),w=minor(k,prod,ss,m);
    std::cout<<k<<" "<<x<<" "<<t<<" "<<cc<<" "<<ss<<" "
             <<show(divide({ss,ss},m),6)<<" "<<show(v,6)<<" "<<show(w,6)<<std::endl;
}

int main() try {
    verify_pi();
    auto s2=singular_series();
    std::cout<<"X=K^4, eta=1/12, S counts two or three factors >= X^(1/6).\n"
             <<"K X T C(c,c) C(S,S) C(S,S)/M J_Y(c)/M J_Y(S)/M\n";
    for(int k:{8,16,18,19,24,25,26,32,36,37,42,48,49,50}) test(k,s2);
    return 0;
} catch (const std::exception &e) {
    std::cerr<<e.what()<<"\n";
    return 2;
}
