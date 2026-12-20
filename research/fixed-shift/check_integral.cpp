// g++ -std=c++17 -O3 -Wall -Wextra check_integral.cpp -lgmpxx -lgmp -o /tmp/check_integral
// /tmp/check_integral > integral-checks.txt
// Finite interval verification only. No floating point or external data.
#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using I = __int128;
using Q = mpq_class;
using Z = mpz_class;
using std::vector;
constexpr I S = 1000000000000000000LL;
constexpr I P0 = 3141592653589793238LL;
constexpr int cutoff = 10000000;

void check(bool b, const char *s) {
    if (!b) throw std::runtime_error(s);
}

Z integer(I a) {
    if (a < 0) return -integer(-a);
    Z z;
    mpz_import(z.get_mpz_t(), 1, -1, sizeof(a), 0, 0, &a);
    return z;
}

Q frac(I a, I b) { return Q(integer(a)) / integer(b); }

struct Range { Q lo, hi; };

std::string decimal(const Q &x, int places, bool upper) {
    Z n = x.get_num(), z;
    for (int i = 0; i < places; ++i) n *= 10;
    if (upper) mpz_cdiv_q(z.get_mpz_t(), n.get_mpz_t(), x.get_den_mpz_t());
    else       mpz_fdiv_q(z.get_mpz_t(), n.get_mpz_t(), x.get_den_mpz_t());
    bool neg = z < 0;
    if (neg) z = -z;
    std::string a = z.get_str();
    if (int(a.size()) <= places) a.insert(0, places + 1 - a.size(), '0');
    a.insert(a.size() - places, ".");
    return (neg ? "-" : "") + a;
}

std::string show(const Range &v, int places) {
    check(v.lo <= v.hi, "reversed interval");
    return "[" + decimal(v.lo, places, false) + "," + decimal(v.hi, places, true) + "]";
}

Range divide(const Range &v, const Range &m) {
    check(m.lo > 0, "nonpositive denominator");
    return {v.lo / (v.lo < 0 ? m.lo : m.hi), v.hi / (v.hi < 0 ? m.hi : m.lo)};
}

// Even partial sum and next odd partial sum of atan(1/a).
Range atan_inv(int a) {
    Q p = frac(1,a), sum = 0;
    for (int i=0; i<20; ++i) {
        sum += p/(2*i+1);
        p /= -a*a;
    }
    return {sum, sum+p/41};
}

void verify_pi() {
    Range a = atan_inv(5), b = atan_inv(239);
    check(frac(P0,S) < 16*a.lo-4*b.hi && 16*a.hi-4*b.lo < frac(P0+1,S),
          "Machin bounds failed");
}

// log(a/b), 1 <= a/b <= 2. Bound the remaining positive terms geometrically.
Range log_ratio(int a, int b) {
    check(b>0 && b<=a && a<=2*b, "log range");
    Q t = frac(a-b,a+b), t2 = t*t, p = 2*t, sum = 0;
    for (int i=0; i<28; ++i) {
        sum += p/(2*i+1);
        p *= t2;
    }
    return {sum, sum+p/(57*(1-t2))};
}

Range log_x(int k) {
    int e=0;
    while ((2<<e)<=k) ++e;
    Range a=log_ratio(2,1), b=log_ratio(k,1<<e);
    return {4*(e*a.lo+b.lo), 4*(e*a.hi+b.hi)};
}

vector<bool> primes(int n) {
    vector<bool> p(n+1,true);
    p[0]=p[1]=false;
    for (int i=2; i*i<=n; ++i)
        if (p[i]) for (int j=i*i; j<=n; j+=i) p[j]=false;
    return p;
}

Range singular_series() {
    const auto p=primes(cutoff);
    I lo=2*S, hi=2*S;
    for (int i=3; i<=cutoff; i+=2) if (p[i]) {
        I d=I(i-1)*(i-1);
        lo -= (lo+d-1)/d;
        hi -= hi/d;
    }
    // The omitted prime product dominates the product over ALL integers
    // n > cutoff of 1-1/(n-1)^2, which telescopes to (cutoff-1)/cutoff.
    return {frac(lo,S)*frac(cutoff-1,cutoff), frac(hi,S)};
}

// Convolution coefficient X+r counts ordered pairs with n-m=r.
// Each coefficient is <= X+1 < 2^32, so there are no carries.
vector<uint32_t> autocorrelation(vector<uint32_t> c) {
    const size_t n=c.size();
    Z a,b;
    mpz_import(a.get_mpz_t(),n,-1,sizeof(uint32_t),0,0,c.data());
    std::reverse(c.begin(),c.end());
    mpz_import(b.get_mpz_t(),n,-1,sizeof(uint32_t),0,0,c.data());
    a *= b;
    vector<uint32_t> v(2*n-1,0);
    check(mpz_sizeinbase(a.get_mpz_t(),2)<=32*v.size(),"product too long");
    size_t used=0;
    mpz_export(v.data(),&used,-1,sizeof(uint32_t),0,0,a.get_mpz_t());
    return v;
}

int mobius(int a) {
    int m=1;
    for (int p=2; p<=a; ++p) if (a%p==0) {
        a/=p;
        if (a%p==0) return 0;
        m=-m;
    }
    return m;
}

vector<int> ramanujan(int q) {
    vector<int> c(q);
    for (int d=0; d<q; ++d)
        for (int b=1; b<=q; ++b)
            if (q%b==0 && d%b==0) c[d]+=b*mobius(q/b);
    int phi=0;
    for (int j=1;j<=q;++j) phi+=(std::gcd(j,q)==1);
    check(c[0]==phi && std::accumulate(c.begin(),c.end(),0)==(q==1),"Ramanujan sum");
    return c;
}

struct Complex { I re, im; };

I scaled(const Q &x) {
    Q y=x*integer(S);
    Z z=y.get_num()/y.get_den();
    check(z>=0 && z<=integer(S) && z.fits_ulong_p(),"rotation component");
    return z.get_ui();
}

Complex rotation(int den) {
    Q x=frac(2*P0,S*den), y=-x*x;
    check(x>0 && x<frac(1,10),"Taylor range");
    Q c=1,s=x,tc=c,ts=s;
    for (int i=2; i<=18; i+=2) {
        tc *= y/((i-1)*i);
        ts *= y/(i*(i+1));
        c+=tc;
        s+=ts;
    }
    // Alternating remainders <= 0.1^20/20! < 0.01/S.
    // Angle perturbation <= 2/(den*S) <= 1/(32*S). Truncation < 1/S
    // per component. Hence the complex step differs by < 2/S in norm.
    return {scaled(c),scaled(s)};
}

Range major_arcs(int k, int x, const vector<uint32_t> &a, int count) {
    // Radii K/(qX) are disjoint on the circle since 2*K^2 < X.
    check(2*k*k<x && x<=6250000,"arc or size bound");
    // Fold d=n-m+2 with -d. Both the real kernel and c_q are even.
    vector<int> weight(x+3);
    for (int d=0; d<=x+2; ++d) {
        weight[d]=a[x-2+d];
        if (d>0 && d<=x-2) weight[d]+=a[x-2-d];
    }
    check(std::accumulate(weight.begin(),weight.end(),I(0))==I(count)*count,
          "folded pair count");
    // Rotation numerators <= 4*S^2. Absolute kernel sum in scaled units
    // is <= S*(X+1)^2*sum_{q<=50} q < 5.1e34. Both fit signed 128 bits.
    I sum=0, error=0;
    for (int q=1; q<=k; ++q) {
        const auto ram=ramanujan(q);
        const int den=q*k*k*k;
        const Complex r=rotation(den);
        Complex z{S,0};
        for (int d=0; d<=x+2; ++d) {
            if (d) {
                z={(z.re*r.re-z.im*r.im)/S,(z.re*r.im+z.im*r.re)/S};
            }
            // Inductively |z/S| <= 2. Each advance adds < (2*2+2)/S
            // to the error against the exact unit rotation. Thus error
            // <= 6*d/S < 1, closing the induction for all d used here.
            const int w=weight[d]*ram[d%q];
            if (!w) continue;
            // For d>0, sine error divided by pi0*d costs <= 6/(3*S).
            // Replacing 1/pi by 1/pi0 costs < 1/(9*S*d). Allow 10/S
            // for both, then 1/S for integer division. At zero only
            // the latter applies. Absolute weights keep all signs safe.
            const I kernel=d ? (z.im*S)/(P0*d) : (2*S)/den;
            sum+=kernel*w;
            error+=I(d ? 11 : 1)*std::abs(w);
        }
    }
    return {frac(sum-error,S),frac(sum+error,S)};
}

#ifndef GEMINI_KERNEL_ONLY
bool run(int k, const Range &s2) {
    check(4<=k && k<=32,"K out of range");
    const int x=k*k*k*k;
    const auto p=primes(2*x);
    vector<uint32_t> c(x+1);
    int count=0,cc=0,twins=0;
    for (int i=0;i<=x;++i) {
        int n=x+i;
        bool keep=!p[n];
        // P^-(n) >= X^(1/8) = sqrt(K), including equality.
        for (int l=2; l*l<k; ++l) if (p[l] && n%l==0) keep=false;
        c[i]=keep;
        count+=keep;
        if (i>=2) {
            cc+=c[i]*c[i-2];
            twins+=p[n] && p[n-2];
        }
    }
    const auto a=autocorrelation(c);
    check(a[x]==unsigned(count) && a[x-2]==unsigned(cc),"diagonal or shift two");
    for (int i=0;i<=x;++i)
        check(a[i]==a[2*x-i] && a[i]<=unsigned(count),"correlation symmetry or size");
    if (k==4) for (int d=0;d<=x;++d) {
        uint32_t v=0;
        for (int i=d;i<=x;++i) v+=c[i]*c[i-d];
        check(a[x+d]==v,"direct correlation check");
    }
    Range log=log_x(k);
    Range m{s2.lo*x/(log.hi*log.hi),s2.hi*x/(log.lo*log.lo)};
    Range major=major_arcs(k,x,a,count);
    Range j{cc-major.hi,cc-major.lo};
    Range ratio=divide(j,m), transfer=divide({twins-j.hi,twins-j.lo},m);
    std::cout<<k<<" "<<x<<" "<<count<<" "<<twins<<" "<<cc<<" "
             <<show(major,6)<<" "<<show(ratio,8)<<" "<<show(transfer,8)<<"\n";
    return ratio.lo>=frac(-94,100);
}

int main() try {
    verify_pi();
    const Range s2=singular_series();
    std::cout<<"X=K^4, eta=1/12, Y=K, I=[X,2X], M=S_2 X/log(X)^2\n"
             <<"S_2 in "<<show(s2,12)<<" (prime cutoff "<<cutoff<<")\n"
             <<"Outward-rounded intervals. A is the unnormalized major-arc integral.\n"
             <<"K X #c T C(c,c) A J_Y(c)/M (T-J_Y(c))/M\n";
    int passed=0;
    for (int k : {4,6,8,10,12,16,20,24,25,26,28,32}) passed+=run(k,s2);
    std::cout<<"J_Y(c)/M >= -0.94 certified for "<<passed<<" of 12 listed K.\n";
    return passed==12 ? 0 : 1;
} catch (const std::exception &e) {
    std::cerr<<"Verification error: "<<e.what()<<"\n";
    return 2;
}
#endif
