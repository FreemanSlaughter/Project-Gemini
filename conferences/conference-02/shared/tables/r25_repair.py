"""Exact finite examples of truncation and repair of odd cycle laws."""
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as F
from math import factorial,prod,comb
from itertools import product
from pathlib import Path
import json,sys
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
@lru_cache(None)
def parts(n,m=1):
    if n==0:return ((),)
    return tuple((j,)+C for j in range(m,n+1,2) for C in parts(n-j,j))
@lru_cache(None)
def U(C):
    return F(2**len(C),prod(i**m*factorial(m) for i,m in Counter(C).items()))
@lru_cache(None)
def sub(C):
    cnt=Counter(C)
    return [(tuple(i for i,u in zip(cnt,v) for _ in range(u)),prod(comb(m,u) for m,u in zip(cnt.values(),v))) for v in product(*(range(m+1) for m in cnt.values()))]
def shift(d,sign,h):
    out=defaultdict(F)
    for C,x in d.items():
        for B,b in sub(C):
            if sum(B)<h:out[B]+=x*b*sign**(len(C)-len(B))
    return out
def projection(E,h):
    a=shift(E,1,h)
    g=defaultdict(F)
    for D,v in a.items():
        for size in range(h-sum(D)):
            for B in parts(size):g[tuple(sorted(D+B))]+=v*U(B)*(-1)**len(B)
    b=shift(g,-1,h)
    R=defaultdict(F)
    for B,v in b.items():
        for C in parts(2*h-sum(B)):R[tuple(sorted(B+C))]+=v*U(C)/2
    return R
def run(h,k):
    import sympy as sp
    Cs=parts(2*h)
    long=[C for C in Cs if len(C)>k]
    q={C:U(C)/2 for C in Cs}
    P=[projection({C:F(1)},h) for C in long]
    matrix=sp.eye(len(long))-sp.Matrix([[col[C] for col in P] for C in long])
    sol=list(map(F,matrix.inv()*sp.Matrix([q[C] for C in long])))
    y={C:q[C]+sum(x*col[C] for x,col in zip(sol,P)) for C in Cs if len(C)<=k}
    assert shift(y,1,h)==shift(q,1,h)
    lo=min(x/q[C] for C,x in y.items())
    hi=max(x/q[C] for C,x in y.items())
    mx=max(x*2**len(C)/U(C) for C,x in y.items())
    step=F(1,2**k)
    ratios=[]
    for C in Cs:
        m=C.count(h)
        mass=y.get(C,0)
        if m:
            R=list(C);R.remove(h)
            mass-=U(tuple(R))/2
        ratios.append((C,2*h*m+step*mass*(C.count(1)+1)/w(C)))
    peak=max(v for C,v in ratios)
    if '--red' in sys.argv:
        assert lo>=0,'aggressive truncation gives a negative coefficient'
    if k==h+1:
        assert lo<0
    else:
        assert lo>0 and peak<4*h and min(x for C,x in ratios)>=0
        assert peak<4*h*F((2*h+1)*2**(2*h-1),(2*h+1)*2**(2*h-1)+2*(h-1))
    print(h,k,len(long),float(lo),float(hi),float(peak))
    return dict(h=h,k=k,tail=len(long),lo=rat(lo),hi=rat(hi),peak=rat(mx),step=rat(step),full_peak=rat(peak),sol=[rat(x) for x in sol])
def w(C):return U(C)/2**len(C)
doc=dict(tier='Finite truncation and repair',framework='Odd unscaled exchanges. k=h+1 rows are negative controls.',
         rows=[run(h,k) for h in (5,7,9) for k in (h+1,h+3)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
