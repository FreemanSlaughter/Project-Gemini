"""Two cycle lengths. Exact bivariate Bernstein, frequency and Poisson checks."""
import sys,json
from math import comb,factorial,lcm
from fractions import Fraction as Q
def rat(x): return dict(num=x.numerator,den=x.denominator)
B=10**8
raw="""
1087676 -8751613 -1815997 1630264 1678234 4738378 -1024550 113102 3180437 606070
-8773592 5368471 -1030879 -4939722 -7514061 -586830 -2832151 387722 2860818 0
-994315 9939202 3441022 -4257845 1743758 7880897 -3300848 -664728 16253748 0
-21538530 3044396 -4269897 -5050731 7153219 -3391783 9779666 4639554 2461732 0
2329293 8382531 -14661405 605493 -6416194 1190963 -242713 4901879 0 0
-8992228 -4690580 5066602 -31095790 -22731534 277179 13698965 0 0 0
1858468 -11611339 -5845149 1592320 -2154551 69388120 0 0 0 0
8812886 10506168 -3384658 34037293 0 0 0 0 0 0
-3621762 5810460 0 0 0 0 0 0 0 0
39738989 0 0 0 0 0 0 0 0 0
"""
C=[list(map(int,row.split())) for row in raw.strip().splitlines()]
idx=range(10)
assert len(C)==10 and all(len(row)==10 for row in C)
assert sum(map(sum,C))==B
assert all(i*i+9*j<=81 or C[i][j]==0 for i in idx for j in idx)
grid=[1000,995,981,957,924,882,831,773,707,634,556,471,383,290,195,98,0]
grid+= [-x for x in grid[-2::-1]]
L=lcm(*(comb(9,k) for k in idx))
scale=L*1000**9
X=[]
for a,b in zip(grid,grid[1:]):
    # t -> T_i((a+(b-a)t)/1000), in the power basis, scaled by 1000^9.
    P=[[1000**9]+[0]*9,[a*1000**8,(b-a)*1000**8]+[0]*8]
    for i in range(2,10):
        v=P[-1]
        w=[2*(a*v[j]+((b-a)*v[j-1] if j else 0)) for j in idx]
        assert all(t%1000==0 for t in w)
        P.append([w[j]//1000-P[-2][j] for j in idx])
    for k in idx:
        X.append([sum(p[j]*comb(k,j)*(L//comb(9,j)) for j in range(k+1)) for p in P])
den=B*scale**2
largest=-1
for h,x in enumerate(X):
    v=[sum(x[i]*C[i][j] for i in idx) for j in idx]
    for k,y in enumerate(X):
        t=sum(u*w for u,w in zip(v,y))
        if h==k==0:assert t==den
        else: largest=max(largest,abs(t))
assert Q(largest,den)<Q(999991,10**6)
def enclose(c):
    def moments(lam):
        out=[]
        for i in idx:
            # unnormalized Poisson average of cos(2ci sqrt(lam n)/9).
            lo=hi=0
            for n in range(11):
                u=4*c*c*i*i*lam*n/81
                s=sum((-u)**j/factorial(2*j) for j in range(20))
                lo+=s*lam**n/factorial(n)
                hi+=(s+u**20/factorial(40))*lam**n/factorial(n)
            tail=2*lam**11/factorial(11)
            out.append((lo-tail,hi+tail))
        return out
    x,y=moments(Q(1)),moments(Q(1,2))
    lo=hi=0
    for i in idx:
        for j in idx:
            z=[a*b*C[i][j]/B for a in x[i] for b in y[j]]
            lo+=min(z)
            hi+=max(z)
    return Q(lo*10**9//1,10**9),Q(-(-hi*10**9//1),10**9)
good=enclose(Q(936,1000))
bad=enclose(Q(935,1000))
assert good[1]<-Q(9,10000) and bad[0]>Q(4,1000)
if '--red' in sys.argv:
    assert bad[1]<0,'c=.935 gives a strictly positive mean on this same polynomial'
print(json.dumps(dict(tier="Exact rational finite checks",framework="Fixed points and transpositions in the cycle score",
    grid_scaled_by_1000=grid,chebyshev_matrix_scaled_by_100000000=C,bernstein_count=len(X)**2,
    largest_abs_except_origin=rat(Q(largest,den)),nonzero=sum(bool(t) for row in C for t in row),
    mean_times_exp_1p5_at_936=list(map(rat,good)),red_mean_times_exp_1p5_at_935=list(map(rat,bad))),indent=2))
