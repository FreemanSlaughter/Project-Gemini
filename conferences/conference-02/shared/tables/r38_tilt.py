"""Reference change for R38-004. Run beside r38_cut.json, r37_mark_radius.py."""
from r37_mark_radius import setup, Q, Path, json, Counter, prod, factorial
data=json.loads((Path(__file__).parent/'r38_cut.json').read_text())
V,w,M=setup(20)
M=M[:67]
S=[v for v in V if len(v)>=3 and v[0]>=3 and w[v]]
b=sum(w[v] for v in S)
y=[Q(t,10**6) for t in data['prices']]
s={v:sum(p*r.get(v,0) for p,r in zip(y,M)) for v in V}
c=[610,771,784,700,647,613,594,294]
theta=[Q(1)]*21
theta[1:4]=[Q(1063,1000),Q(10018,10000),Q(100005,100000)]
from r37_mark_radius import parts
from math import isqrt
P=[p for k in range(9) for p in parts(k)]
def bins():
    for i,(lo,hi) in enumerate([(6,177),(178,5623),(5624,177827)],1):
        primes=[q for q in range(lo,hi+1) if all(q%p for p in range(2,isqrt(q)+1))]
        yield i,primes
def ele(i,qs,mode,upper):
    d=10**20
    weights=[d//(p-1) for p in qs]
    mass=sum(weights)
    e=[1]+[0]*(20//i)
    for p in qs:
        if mode=='raw':
            prob=Q(1,p-1)
        else:
            prob=theta[i]*Q(d,i*(p-1)*(mass if upper else mass+len(qs)))
        if mode.endswith('odds'):prob/=1-prob
        t=int(prob*d)+upper
        for j in range(20//i,0,-1):e[j]+=e[j-1]*t
    return [Q(factorial(j)*i**j*x,d**j) for j,x in enumerate(e)]
def coeff(mode):
    es={i:[ele(i,qs,mode,upper) for upper in range(2)] for i,qs in bins()}
    def a(v,u):return prod(es[i][u][v.count(i)] for i in es)
    return [{v:a(v,u) for v in V+P+[(20,)]} for u in range(2)]
def prices(a):
    r=[sum(a[v]*t for v,t in row.items()) for row in M]
    r[0]+=Q(1,20)
    return r
def test(name,lo,hi,goal):
    L,R=prices(lo),prices(hi)
    assert min(L)>0 and lo[(20,)]==hi[(20,)]==1
    bound=sum((p-abs(p)/2000)*(l if p>0 else r) for l,r,p in zip(L,R,y))
    for v in V:
        slope=s[v]*(hi[v] if s[v]>0 else lo[v])
        if v not in S:
            if len(v)==2 and v[0]>=3:
                assert slope<=Q(c[v[0]-3],1000)
            else:assert slope<=0
            continue
        t=Q(v[0],20)
        def f(j):
            return w[v]*j*(j-1)*t*t/b-slope*j*t
        j=max(0,1+slope*b//(2*t*w[v]))
        assert f(j)<=f(j+1) and (not j or f(j)<=f(j-1))
        bound+=f(j)
    T=(bound-Q(5013,1000)*Q(11,10)-Q(31,20))/Q(294,100)
    assert 0<y[0]/20<Q(294,100) and T>goal
    print(name,'Z',float(R[0]),'rhs',float(bound),'T',float(T),'T/Z',float(T/R[0]))
    return L,R
a={v:prod(theta[i] for i in v) for v in V+[(20,)]}
L,R=test('tilt',a,a,Q(2998,100000))
# Exact counterexample with only the mark targets changed.
h=Counter()
mass=Counter()
K=Q(0)
for v,j,x in json.loads(Path(__file__).with_suffix('.json').read_text()):
    v=tuple(v)
    x=Q(x)
    assert v in V and x>=0 and (j is None)==(v not in S)
    if j is None:h[v]+=x
    else:
        assert type(j) is int and j>=0
        mass[v]+=x
        t=Q(v[0],20)
        h[v]+=x*j*t
        K+=x*w[v]*t*t*j*(j-1)/b
assert all(mass[v]==1 for v in S)
assert all(sum(row.get(v,0)*h[v] for v in V)==r/R[0] for row,r in zip(M,R))
assert sum(q*h[i,20-i] for i,q in enumerate(c,3))==5013*Q(11,10)
assert K<Q(12656,10000)
print('old ratios, new targets: T=0, K',float(K))
# Conditional distinct-seat law; independent Bernoulli inputs in bins 1..3.
L,R=test('odds',*coeff('odds'),Q(2411,100000))
u,v=coeff('scale')
err=max(max(abs(l/R[0]/v[p]-1),abs(r/L[0]/u[p]-1)) for p,l,r in zip(P,L,R))
print('relative mark conditioning error',float(err),'diagonal ratio',float(u[(1,1)]/theta[1]**2))
assert err<Q(2,10**11)
