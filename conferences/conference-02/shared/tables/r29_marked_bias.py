"""Exact checks of the dyadic group construction, including an n=8192 example.

No partition enumeration. The proof for all n and q is in the manuscript.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import sys,json

if not __debug__:
    raise RuntimeError('assertions required')

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def interval(x):
    # Store small rational enclosures. All identities use the full rationals.
    n=10**12
    p=(x*n).__floor__()
    return [rat(Q(p,n)),rat(Q(p+1,n))]

def group(probs):
    p0,p1=1,0
    for x in probs:
        p0,p1=p0*(1-x),p1*(1-x)+p0*x
    return p0,p1

def band(N,u,add=0):
    d=isqrt((16*N-1)//25)+1
    assert 25*(d-1)**2<16*N<=25*d*d
    # N^d T_d(1-2t/N) by the three-term recurrence
    def cheb(t):
        x=N-2*t
        a,b=1,x
        for i in range(2,d+1):
            a,b=b,2*x*b-N*N*a
        return b
    b=cheb(1)
    assert -N**d<=b<0
    D=(N**d-b)**2
    v=[D-(cheb(t+add)-b)**2 for t in range(2*d+1)]
    assert min(v)>=0 and max(v)<=D and v[1-add]==D
    if not add:assert v[0]==0
    # E binom(Y,l) = u^l/l! from removal of cycles in the band.
    f=Q(1)
    p=Q(0)
    for l in range(2*d+1):
        p+=f*v[0]
        v=[y-x for x,y in zip(v,v[1:])]
        f*=u/(l+1)
    assert 0<=p<=D
    return d,p/D

cap=Q(8,5)*(2+2*Q(99,70))/16+Q(1,64)
assert Q(99,70)**2>2 and cap==Q(5583,11200)
assert (Q(1,2)-cap)*8192>2
assert 2*(Q(4,5)+Q(1,22))<2*Q(99,100) and Q(99,100)**2<1-Q(1,512)
assert sum(Q(1,i) for i in range(5,10))<Q(3,4)
t=Q(1,2)
lo=t-t*t+3*t**3/8
assert lo==Q(19,64)
# derivative of u-u^2+3u^3/8 is (1-u)^2+u^2/8
arity=2 if '--red' in sys.argv else 3
high=max(max(group(L)) for L in product((lo,Q(1)),repeat=arity))
assert high<Q(1,2),'two independent coins need not admit the bounded repair'
assert high==Q(2025,4096)
rows=[]
probs=[]
n=8192
cost=0
for j in range(8,14):
    N=2**(j+1)
    u=sum(Q(1,i) for i in range(n//N+1,2*n//N+1))
    d,p=band(N,u)
    cost+=2*d*(2*n//N)
    assert cost<=cap*n
    if j<=10:assert p>=lo
    rows.append(dict(j=j,degree=2*d,mean=rat(u),success=interval(p)))
    probs.append(p)
p0,p1=group(probs)
assert max(p0,p1)<=high
c=(p1-p0)/(1-p0-p1)
assert abs(c)<1
def bias(L):
    a,b=group(L)
    return a-b+c*(1-a-b)
assert bias(probs)==0
# A mark of size one occupies the sole group when q=1.
after=bias(probs[:-1]+[band(2**14,Q(1),1)[1]])
assert after!=0
if '--red-mark' in sys.argv:
    assert after==0,'one group does not cancel the signed mark of size one'
data=dict(level=rat(cap),lower=rat(lo),upper=rat(high),n=n,degree_cost=cost,
          bands=rows,repair=interval(c),empty_bias=rat(Q(0)),one_mark_bias=interval(after))
dst=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:dst.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(dst.read_text())==data
print('PASS',n,cost,interval(c),interval(after))
