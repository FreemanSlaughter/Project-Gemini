// Rigorous lower sums for the adaptive Buchstab gains. C++17, signed 128-bit.
// g++ -std=c++17 -O3 -Wall -Wextra check_adaptive.cpp -o /tmp/check_adaptive
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error "Enable assertions"
#endif
using i64 = std::int64_t;
using big = __int128_t;
using namespace std;
constexpr int N = 24000;
constexpr i64 UNIT = i64(N)*N*N;
constexpr i64 SCALE = 1000000000000000000LL;
constexpr int TOP = 12*N;
struct Delay {
    vector<i64> p,P,q,Q;
    Delay() : p(TOP+1,2*UNIT), P(p), q(TOP+1,0), Q(q) {
        for(int i=2*N;i<TOP;++i) {
            const big j=i-N, den=2*j*(j+1);
            p[i+1]=p[i]+((j+1)*q[j]+j*q[j+1])/den-1;
            P[i+1]=P[i]+((j+1)*Q[j]+j*Q[j+1]+den-1)/den+1;
            q[i+1]=q[i]+((j+1)*p[j]+j*p[j+1])/den-1;
            Q[i+1]=Q[i]+((j+1)*P[j]+j*P[j+1]+den-1)/den+1;
        }
    }
    // Interpolate at s=a/b in units of UNIT. The second derivative
    // bound 4 gives <= UNIT/(2*N*N) = N/2 units of error.
    i64 value(int a,int b,bool useP,bool high) const {
        int j=a*N/b, r=a*N%b;
        assert(j>=2*N && j<TOP);
        const auto& t=useP ? (high?P:p) : (high?Q:q);
        big val=big(b-r)*t[j]+big(r)*t[j+1];
        return high ? i64((val+b-1)/b)+N/2 : i64(val/b)-N/2;
    }
    // Integral of opposite cofactor function for D=x/y and cutoff u/v.
    i64 integral(int x,int y,int u,int v,bool useP,bool high) const {
        big diff=value(x*v,y*u,useP,high)-value(8*x,y,useP,!high);
        assert(diff>0);
        big den=big(UNIT)*x;
        return i64((diff*y*SCALE+(high?den-1:0))/den);
    }
    // Lower bounds for P-sP' and sQ'-Q on s>2, using the delay equations.
    // For P and 1<=s<=2, use 2. Beyond the grid we claim no gain.
    i64 kernel(int j, bool upper) const {
        if (j>TOP) return 0;
        if (j<=2*N) return upper ? 2*UNIT : 0;
        big h = upper ? big(p[j])*(j-N)-big(j)*Q[j-N]
                      : big(j)*p[j-N]-big(Q[j])*(j-N);
        return h>0 ? i64(h/(j-N)) : 0;
    }
};
const Delay tab;

// Levels in units of 1/(2*n). v is a sum of integer lower endpoints
// in units of 1/n, and r is the number of slots in that sum.
inline int low_level(int n, int v, int r) {
    return min(n+v,2*n-3*(v+r));
}
inline int high_level(int n, int v, int r) {
    return min({n+v+r,2*n-3*v,5*n/4});
}
struct Cell {
    array<int,5> a{};
    int n, k;
    // Largest possible old level, smallest guaranteed new level. For
    // five marks only subsets containing the fifth can give a new gain.
    int level(int len, bool low, bool plus, int sum) const {
        int best=6*n/5;
        if (len==0) return best;
        // On the lower side of a cell require the whole first bin to
        // qualify. On the upper side allow any part of the bin to qualify.
        int first=a[0]+int(!low);
        if(plus && first*500>=51*n) best=max(best,(94*n+(low?0:76))/77);
        if(!plus && first*9>=n) best=max(best,(182*n+(low?0:150))/151);
        if (len<2) return best;
        auto update=[&](int v, int r) {
            int d=low ? low_level(n,v,r) : high_level(n,v,r);
            best=max(best,d);
        };
        if (len<=4) {
            update(a[0]+a[1],2);
            if (len>=3) update(sum,len);
            if (len==4) for(int i=0;i<4;++i) update(sum-a[i],3);
        } else {
            // Only new subsets can contribute. The triple case needs
            // a square condition on the two omitted marks.
            assert(low && plus);
            update(sum,5);
            for(int i=0;i<4;++i) {
                update(sum-a[i],4);
                for(int j=i+1;j<4;++j) {
                    int v=sum-a[i]-a[j], d=low_level(n,v,3);
                    if (2*(a[i]+2*a[j]+3+v+3)<=d) best=max(best,d);
                }
            }
        }
        return best;
    }
    // Volume bound. Equal slots fill an ordered simplex in their common bin.
    i64 denom() const {
        int run=0;
        i64 val=1;
        for(int j=0;j<k;++j){
            run=(j && a[j]==a[j-1]) ? run+1 : 1;
            val*=i64(a[j]+1)*run;
        }
        return val;
    }
    i64 gain(bool upper, int sum, int old, int now) const {
        // For Q the derivative vanishes at arguments below 2.
        if(!upper) old=max(old,2*(sum+k+2*(a[k-1]+1)));
        if(now<=old) return 0;
        int width=now-old;
        // Right-hand kernel on each strip, integrated reciprocal square.
        int pieces=min(width,8);
        i64 result=0, vol=denom();
        for(int i=1;i<=pieces;++i) {
            int end=now-width+(width*i)/pieces;
            int bot=old-2*sum, top=end-2*sum;
            assert(bot>0 && end>old);
            int j=(N*top+2*a[k-1]-1)/(2*a[k-1]);
            i64 h=tab.kernel(j,upper);
            if(!h) break;
            big coeff=big(SCALE)*h/UNIT;
            big answer=coeff*(end-old)*(2*n)/(big(bot)*top*vol);
            assert(answer>=0 && answer<SCALE/8);
            result+=i64(answer);
            old=end;
        }
        return result;
    }
    big up=0,down=0;
    void visit(int i,int bound,int sum) {
        assert(k>=1 && k<=5 && i>=0 && i<=k);
        if(i==k) {
            int old=level(k-1,false,true,sum-a[k-1]), now=level(k,true,true,sum);
            if(now>old) up+=gain((k%2)==0,sum,old,now);
            if(k<=4) {
                old=level(k-1,false,false,sum-a[k-1]);
                now=level(k,true,false,sum);
                if(now>old) down+=gain((k%2)!=0,sum,old,now);
            }
            return;
        }
        assert(i<5);
        for(int t=n/40;t<=bound;++t) {
            if (k==5 && i==4 && 2*(sum+3*t)>=5*n/4) break;
            a[i]=t;
            visit(i+1,t,sum+t);
        }
    }
    Cell(int dim,int size) : n(size), k(dim) {
        assert(n%40==0 && (n<=8000 || (k==2 && n<=50000)) && (k<5 || n<=2400));
        visit(0,n/8-1,0);
    }
};

#ifndef GEMINI_DELAY_ONLY
int main() {
    big plus=tab.integral(47,77,51,500,true,false)
              -tab.integral(3,5,51,500,true,true);
    big minus=tab.integral(3,5,1,9,false,false)
               -tab.integral(91,151,1,9,false,true);
    cout<<"k=1 endpoint upper gain "<<i64(plus)
        <<" lower gain "<<i64(minus)<<" / 10^18"<<endl;
    assert(plus>2435770000000000LL && minus>521130000000000LL);
    for(auto [k,n] : vector<pair<int,int>>{{2,49280},{3,6160},{4,3080},{5,1840}}) {
        Cell c(k,n);
        assert(c.up>=0 && c.up<SCALE && c.down>=0 && c.down<SCALE);
        cout<<"k="<<k<<" n="<<n<<" upper gain "<<i64(c.up)
            <<" lower gain "<<i64(c.down)<<" / 10^18"<<endl;
        plus+=c.up;
        minus+=c.down;
    }
    cout<<"Total upper gain >= "<<i64(plus)<<" / 10^18\n";
    cout<<"Total lower gain >= "<<i64(minus)<<" / 10^18\n";
    const auto h0=(tab.p[8*N]+tab.q[8*N]), h1=(tab.P[8*N]+tab.Q[8*N]);
    // Plain level 3/5, s=24/5. Errors expressed in units of 10^-12.
    big pu=10*tab.P[24*N/5]-3*h0, ql=3*h1-10*tab.q[24*N/5];
    i64 du=i64(((pu*SCALE+6*UNIT-1)/(6*UNIT)-plus+999999)/1000000);
    i64 dl=i64(((ql*SCALE+6*UNIT-1)/(6*UNIT)-minus+999999)/1000000);
    assert(du>0 && dl>0 && du<=9131582581LL && dl<=10254648352LL);
    cout<<"Upper excess <= "<<du<<" / 10^12\n";
    cout<<"Lower deficit <= "<<dl<<" / 10^12\n";
    assert(2*du+big(du)*du/1000000000000LL+1<18347000000LL);
    assert(2*dl+big(du)*dl/1000000000000LL+1<20603000000LL);
    cout<<"Loss above 1 <= "<<i64(2*du+(big(du)*du+999999999999LL)/1000000000000LL)<<" / 10^12\n";
    cout<<"Loss below 1 <= "<<i64(2*dl+(big(du)*dl+999999999999LL)/1000000000000LL)<<" / 10^12\n";
}
#endif
