from itertools import combinations
from math import gcd
def cut(V,f,b):
    h={v:f(v) for v in V}
    P={v:V[v] for v in V if h[v]>0}
    M={v:V[v] for v in V if h[v]<0}
    if not P or not M:
        yield V
        return
    Z={v:V[v]|b for v in V if h[v]==0}
    for p in P:
        for m in M:
            a=V[p]&V[m]
            if a.bit_count()<len(p)-2: continue
            if any(v!=p and v!=m and (c&a)==a for v,c in V.items()): continue
            w=tuple(h[p]*y-h[m]*x for x,y in zip(p,m))
            g=gcd(*w)
            Z[tuple(x//g for x in w)]=a|b
    yield P|Z
    yield M|Z
def run(k):
    C=[{(1,)*j+(0,)*(k-j):((1<<k)-1)^(1<<(j-1)) for j in range(1,k+1)}]
    subsets=[q for i in range(k) for q in combinations(range(k),i)]
    def f(v,t,q):
        return t*sum(v)-5*sum(v[i] for i in q)
    def K(v,t):
        return sum((-1)**len(q)*max(0,f(v,t,q)) for q in subsets)
    b=1<<k
    for q in subsets[1:]:
        for t in [1,2]:
            C=[W for V in C for W in cut(V,lambda v:f(v,t,q),b)]
            b*=2
    C=[W for V in C for W in cut(V,lambda v:K(v,2)-3*K(v,1),b)]
    vertices={v for V in C for v in V}
    print(k,len(C),len(vertices))
    if k<=5:
        assert all(K(v,1)<=abs(K(v,2)-3*K(v,1)) for v in vertices)
    else:
        assert any(K(v,1)>0 and K(v,2)==3*K(v,1) for v in vertices)
if __name__=='__main__':
    for k in range(2,7): run(k)
    for n in [3,4,10,100]:
        v=(9*n,)*4+(26*n+1,)*3+(34*n-3,60*n)
        def ramp(u):
            return sum((-1)**j*max(0,u-sum(t)) for j in range(10) for t in combinations(v,j))
        assert ramp(52*n)==0 and ramp(26*n-3)==6*n-9
