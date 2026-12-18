"""Exact finite checks of the half tent and the aggregated Charlier identity.
Run without switches for replay. --red doubles the odd last coefficient.
--red-gram omits centering. The general result is proved in Appendix A.
"""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import combinations_with_replacement
from collections import Counter
from pathlib import Path
import json,sys

if not __debug__:
    raise RuntimeError('assertions required')

def partitions(n,m):
    if not n:
        yield ()
    for j in range(1,min(n,m)+1):
        for t in partitions(n-j,j):
            yield (j,)+t

def weight(L):
    d=1
    for x,k in Counter(L).items():
        d*=x**k*factorial(k)
    return Q(1,d)

def check(n):
    h=(n-1)//2
    # [z^s u^k] (1-z)^(-u) by differentiating in z
    T=Counter({(0,0):Q(1)})
    for s in range(1,h+1):
        for k in range(1,s+1):
            T[s,k]=(T[s-1,k-1]+(s-1)*T[s-1,k])/s
    assert sum(3**k*c for (s,k),c in T.items())==comb(h+3,3)
    gram=Counter()
    count=0
    for L in partitions(n,n):
        count+=1
        w=weight(L)
        C=Counter({(0,0):Q(1)}) if '--red-gram' in sys.argv else T.copy()
        D=Counter({0:1})
        for j in L:
            for (s,k),c in list(C.items()):
                if s+j<=h:C[s+j,k+1]-=c
            for s,c in list(D.items()):
                if s+j<=h:D[s+j]-=c
        raw=sum((n-2*s)*v for s,v in D.items())
        assert raw*(1-(-1)**len(L))==2*n*int(len(L)==1),'prime identity'
        if '--red-gram' not in sys.argv:
            assert raw==sum((2 if '--red' in sys.argv else min(2,n-2*s))*v
                            for (s,k),v in C.items()),'odd endpoint'
        for a,b in combinations_with_replacement(sorted(C),2):
            gram[a,b]+=w*C[a]*C[b]
    for a,b in combinations_with_replacement(sorted(T),2):
        assert gram[a,b]==(T[a] if a==b else 0),'centered Gram identity'
    # squared norms after deleting every order below q
    def rat(x):return dict(num=x.numerator,den=x.denominator)
    bounds=[]
    for q in range(1,h+2):
        raw=sum(((n-2*s)*c for (s,k),c in T.items() if k>=q),Q(0))
        cap=sum((min(2,n-2*s)**2*c for (s,k),c in T.items() if k>=q),Q(0))
        assert 3**q*raw<=n*comb(h+3,3) and 3**q*cap<=4*comb(h+3,3)
        bounds.append(dict(q=q,raw=rat(raw),square=rat(cap)))
    return dict(n=n,partitions=count,gram_entries=len(gram),bounds=bounds)

rows=[check(n) for n in range(3,17)]
n=8192
h=(n-1)//2
mass=comb(h+3,3)
assert 3**21<=mass<3**22
assert 2*3**28<=n*mass<2*3**29
data=dict(small_grids=rows,example=dict(n=n,h=h,mass=mass,uncapped_q_max_bound=28,cap_two_q_max_bound=21))
dst=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:dst.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(dst.read_text())==data
print('PASS',sum(r['partitions'] for r in rows),'lists',sum(r['gram_entries'] for r in rows),'Gram entries')
