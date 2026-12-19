"""Replay the mark-error radii. Run next to r37_brackets.json, Python 3.10+."""
from fractions import Fraction as Q
from collections import Counter
from math import prod, factorial, floor
from pathlib import Path
from functools import lru_cache
import json

def parts(n,low=1):
    if n==0:
        yield ()
    for j in range(low,n+1):
        for v in parts(n-j,j):
            yield (j,)+v
def z(v):
    return prod(v)*prod(factorial(x) for x in Counter(v).values())
@lru_cache(None)
def setup(n):
    R=n//4
    rows=list(parts(n))[:-1]
    w={}
    for v in rows:
        a=list(range(R,0,-1))
        for j in v:
            for i in range(R-j):
                a[i]-=a[i+j]
        w[v]=Q(n*a[0]**2,3*R*R*z(v))
    assert sum(w.values())==1
    marks=[{tuple(sorted(p+r)):Q(1,z(r)) for r in parts(n-k) if p or len(r)>1}
           for k in range(n//2+1) for p in parts(k)]
    return rows,w,marks
def replay(d):
    n=d['n']
    V,w,M=setup(n)
    m,=map(int,d['caps'])
    limit=Q(d['caps'][str(m)])
    c=Q(d['ws'][str(m)])
    assert c>0
    y=list(map(Q,d['y']))
    assert len(y)==len(M)
    h={v:Q(t)*Q(d['scale']) for v,t in zip(V,d['h'],strict=True)}
    assert all(0<=t<=2 for t in h.values())
    norm=sum(map(abs,y))
    gap=sum(y)-c*limit
    price=Q(0)
    for v in V:
        b=Q(m*n,2*v[0])
        def term(t):
            j=int(b*t)
            return w[v]*j*(2*b*t-j-1)/b**2
        slope=sum(row.get(v,0)*a for row,a in zip(M,y))
        knots=[Q(0),Q(2)]
        if w[v]:
            knots.extend(j/b for j in range(1,1+int(2*b)))
        gap+=min(c*term(t)-slope*t for t in knots)
        price+=term(h[v])
    eps=max(abs(sum(r*h[v] for v,r in row.items())-1) for row in M)
    assert price<=limit and norm>0 and y[0]>0
    assert gap==Q(d['gap']) and eps==Q(d['upper']) and 0<gap/norm<=eps
    # Outward bounds in units of 1e-8.
    print(n,len(M),m,limit,floor(10**8*gap/norm),-floor(-10**8*eps),
          'twin lower at error .0005',floor(10**5*n*(gap-norm/2000)/y[0])/1e5)
if __name__=='__main__':
    for row in json.loads(Path(__file__).with_name('r37_brackets.json').read_text()):
        replay(row)
