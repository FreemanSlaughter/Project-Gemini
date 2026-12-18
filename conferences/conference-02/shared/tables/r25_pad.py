"""Simultaneous reference laws for all ordinary prefixes. No grid LP."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial,prod
import json,sys
from pathlib import Path
assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
@lru_cache(None)
def parts(m,lo=1):
    if not m:return ((),)
    return tuple((i,)+p for i in range(lo,m+1) for p in parts(m-i,i))
@lru_cache(None)
def w(P):
    return Q(1,prod(i**m*factorial(m) for i,m in Counter(P).items()))
def mu(P):return (-1)**len(P)
def a(P,h,e):
    return h*P.count(h)*(1-e*mu(P))
@lru_cache(None)
def refs(H,j):
    parts_H=parts(H,j)
    mid=sum((w(P) for P in parts_H),Q(0))
    neg=-sum((w(P)*mu(P) for P in parts_H),Q(0))
    smooth=sum((w(P) for P in parts(H-j) if not P or P[-1]<j),Q(0)) if H>=j else Q(0)
    assert neg==smooth/H and neg>=0
    return mid,neg
def run(h):
    n=2*h+1
    cnt=tested=0
    for e in [1,-1]:
        assert max(a(P,h,e) for P in parts(n))==(4*h if e==1 else 2*h)
        assert not a((n,),h,e)
        assert sum(a((i,n-i),h,e) for i in range(1,h+1))==h*(1-e)
        for m in range(h):
            # For each possible parity build the actual completion masses.
            observed={}
            for B in parts(m):
                b=mu(B)
                if b not in observed:
                    A=[Q(0)]*(h+1)
                    for C in parts(n-m):
                        A[min(h,C[0])]+=w(C)*a(B+C,h,e)
                    for j in range(h-1,0,-1): A[j]+=A[j+1]
                    observed[b]=A
                else:
                    assert h not in B  # only parity and m survive in the trace
                assert observed[b][1]==1
                cnt+=1
                for j in range(1,h+1):
                    mid,neg=refs(h+1-m,j)
                    assert observed[b][j]==mid-e*b*neg
                    tested+=1
        boundary=sum(w(C)*a((h,)+C,h,e) for C in parts(h+1))
        assert boundary==h+1+e
    # With V=0, B=(1), j=h isolates (h,h). With no primes, B=(), j=h isolates (h,h+1).
    assert parts(2*h,h)==((h,h),(2*h,))
    assert parts(2*h+1,h)==((h,h+1),(2*h+1,))
    rhs=2*Q(1,h)
    peak=(rhs*w((h,h))**-1)
    assert peak==4*h
    if '--red' in sys.argv:assert (peak-1)*w((h,h))>=rhs,'even endpoint lost at 4h-1'
    return dict(n=n,h=h,prefix_checks=cnt,cutoff_checks=tested,even_terminal=rat(rhs),even_cap=rat(peak),
                odd_terminal=rat(Q(2,h+1)),odd_cap=2*h,boundary=[h+2,h])
rows=[run(h) for h in (2,3,5,7,10,12,15)]
doc=dict(tier='exact finite identities',framework='n=2h+1, prefixes of total < h, all j<=h. The padded parity laws are uncapped.',rows=rows)
print(rows[-1],sum(r['cutoff_checks'] for r in rows))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
