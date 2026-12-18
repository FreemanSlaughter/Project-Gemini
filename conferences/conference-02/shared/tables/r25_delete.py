"""Finite tests of the deletion recursion for the critical grid. Run --red for the equal-thirds obstruction."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
import json, sys

def rat(v):
    return dict(num=v.numerator, den=v.denominator)

def parts(n, k, lo=1):
    if k == 1:
        if n >= lo:
            yield (n,)
        return
    for a in range(lo, n//k + 1):
        for rest in parts(n-a, k-1, a):
            yield (a, *rest)

def example(K, b, delta, mesh, red=False):
    @cache
    def price(S):
        if not S:
            return F(1)
        z=1-sum(S)
        if z<=b:
            return F(0)
        y=tuple(sorted((*S,z)))
        r=(-1)**(len(y)+1)-partial(y,len(S))
        return r*(z-b)/max(delta,sum(max(x-b,0) for x in y))
    def partial(y,n):
        return sum(price(I) for j in range(n) for I in combinations(y,j))
    counts=[]
    for k in range(1,K+1):
        count=0
        for nodes in parts(mesh,k):
            y=tuple(F(i,mesh) for i in nodes)
            assert partial(y,K)==(-1)**(k+1), (y,partial(y,K),(-1)**(k+1))
            count+=1
        counts.append(count)
    return dict(K=K,b=rat(b),delta=rat(delta),mesh=mesh,counts=counts)

rows=[example(k,F(2,2*k+1),F(1,k*(2*k+1)),36) for k in range(2,7)]
if '--red' in sys.argv:
    example(3,F(34,100),F(1,100),3)
print(json.dumps(dict(tier="Finite exact examples only",framework="Deletion weights on positive partitions of 36",rows=rows,
    red="--red uses b=0.34 on (1/3,1/3,1/3), score -5 vs +1"),indent=2))
