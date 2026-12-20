// Alternative directed lower sums for Part III (14), with mean widths.
// A cell estimate here replaces the corresponding whole depth, never adds to it.
#define GEMINI_DELAY_ONLY
#include "check_adaptive.cpp"
#undef GEMINI_DELAY_ONLY
#include <utility>

namespace widths {
constexpr int W=720;   // units per integral level index
constexpr int cuts=6;
constexpr int pos(int x) { return x>0 ? x:0; }

// W times the exact mean of min(n+v+Z,2n-3(v+Z)) for Z a sum of
// r independent uniform [0,1] variables. Precompute only the corner cases.
int cap_value[6][6];
void init() {
    int binom[7][7]={};
    for(int r=0;r<=5;++r){
        binom[r][0]=binom[r][r]=1;
        for(int j=1;j<r;++j) binom[r][j]=binom[r-1][j]+binom[r-1][j-1];
        int fact=1;
        for(int j=1;j<=r+1;++j) fact*=j;
        for(int t=1;t<r;++t){
            int total=0;
            for(int j=0;j<t;++j){
                int power=1;
                for(int m=0;m<=r;++m) power*=t-j;
                total+=(j%2?-1:1)*binom[r][j]*power;
            }
            cap_value[r][t]=total*(W/fact);
        }
    }
}
inline int mean_theta(int n,int v,int r){
    int t=v+r-n/4;
    if(t>=r) return W*(2*n-3*v)-(3*r)*(W/2);
    return W*(n+v)+r*(W/2)-(t<=0?0:4*cap_value[r][t]);
}

struct Old {
    int base=0, high=0, m=0;
    struct Line {int lo1,hi1,lo2,hi2;};
    Line lines[8]{};
    void add(int a,int b,int c,int d,int l,int h){
        assert(m<8);
        base=max(l,base);
        high=max(h,high);
        lines[m++]={a,b,c,d};
    }
    void mark(int n,int v,int r){
        add(n+v,n+v+r,2*n-3*(v+r),2*n-3*v,low_level(n,v,r),high_level(n,v,r));
    }
    // The secant bound is valid for every affine line on a box.
    // A tent is bounded by each of the two lines and by the cap.
    int upper_mean() const {
        int x=2*base;
        for(int i=0;i<m;++i){
            auto t=lines[i];
            int s=min(pos(t.lo1-base)+pos(t.hi1-base),
                      pos(t.lo2-base)+pos(t.hi2-base));
            x+=s;
        }
        return W/2*min(x,2*high);
    }
};
struct Calc {
    int n,k;
    bool upper;
    int a[5]{};
    big total=0;
    int shard=0, parts=1;
    void leaf(int sum,bool distinct){
        const int t=a[k-1], prev=sum-t;
        bool useP=(upper ? k==4 : k==3);
        Old u;
        u.base=u.high=6*n/5;
        if(upper && 500*(a[0]+1)>=51*n)
            u.base=u.high=(94*n+76)/77; // a constant upper replacement
        if(!upper && 9*(a[0]+1)>=n)
            u.base=u.high=(182*n+150)/151;
        u.mark(n,a[0]+a[1],2);
        if(k>=4) u.mark(n,prev,k-1);
        if(k==5) for(int j=0;j<4;++j) u.mark(n,prev-a[j],3);
        if(!useP){
            int l=2*(sum+2*t), h=l+2*(k+2);
            u.add(l,h,l,h,l,h);
        }
        if(u.base>=5*n/4) return;
        int best=0, high=0;
        auto test=[&](int v,int r){
            int h=high_level(n,v,r);
            if(h<=u.base || W*h<=best) return;
            int b=distinct?mean_theta(n,v,r):W*low_level(n,v,r);
            if(b>best || (b==best && h<high)) {best=b; high=h;}
        };
        test(sum,k);
        if(k>=4) for(int i=0;i<k-1;++i){
            test(sum-a[i],k-1);
            if(k==5) for(int j=i+1;j<4;++j){
                int v=sum-a[i]-a[j];
                if(2*(a[i]+2*a[j]+v+6)<=low_level(n,v,3)) test(v,3);
            }
        }
        if(best<=W*u.base) return;
        int width=best-(distinct?u.upper_mean():W*u.high);
        if(width<=0) return;
        i64 den=1;
        for(int j=0,run=0;j<k;++j){
            run=(j && a[j]==a[j-1]) ? run+1 : 1;
            den*=i64(a[j]+1)*run;
        }
        // At relative location x up to the chosen candidate, D
        // is at most (1-x)u.high+x*high, in level indices. Use the
        // worse end on each strip. Never evaluate Q at a crossing.
        int b=u.high-2*sum, e=high-2*sum;
        assert(b>0 && e>0);
        i64 lower=0;
        for(int j=0;j<cuts;++j){
            int edge=b*cuts+(e-b)*(j+(e>=b));
            int index=int((i64(N)*edge+2*t*cuts-1)/(2*t*cuts));
            i64 h=tab.kernel(index,useP);
            // Scale each inverse square by 10^12. Maximum undivided
            // factor before the volume is small for the declared grids.
            big v=big(h)*(2*n*cuts)*(2*n*cuts)*1000000000000LL/(big(UNIT)*edge*edge);
            assert(v>=0 && v<1000000000000000000LL);
            lower+=i64(v);
        }
        total+=big(lower)*width*1000000LL/(big(W)*2*n*den*cuts);
    }
    void visit(int i,int top,int sum,bool distinct){
        if(i==k){ leaf(sum,distinct); return; }
        assert(i<5);
        for(int x=n/40;x<=top;++x){
            if(k==5 && i==4 && 2*(sum+3*x)>=5*n/4) break;
            if(i==0 && x%parts!=shard) continue;
            a[i]=x;
            visit(i+1,x,sum+x,distinct && (!i || x<top));
        }
    }
    i64 check(){
        assert(n%40==0 && k>=3 && k<=5 && n<=6400 && (k<5||n<=2000));
        visit(0,n/8-1,0,true);
        assert(total>=0 && total<SCALE);
        return i64(total);
    }
};
}
int main(int argc,char **argv){
    widths::init();
    assert(argc==1 || argc==3);
    int id=argc==1 ? 0:stoi(argv[1]), count=argc==1 ? 1:stoi(argv[2]);
    assert(0<=id && id<count && count<=100);
    for(bool upper:{true,false}) for(auto [k,n]:vector<pair<int,int>>{{3,6400},{4,3600},{5,1840}}){
        if(!upper && k==5) continue;
        widths::Calc c{n,k,upper};
        c.shard=id; c.parts=count;
        auto g=c.check();
        if(count>1) cout<<id<<"/"<<count<<" ";
        cout<<(upper?"upper":"lower")<<" k="<<k<<" n="<<n<<" gain >= "<<g<<" / 10^18"<<endl;
    }
}
