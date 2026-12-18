"""Endpoint profile tests for Paper 05. The red control permits total selected weight r-1."""
import json, sys
from collections import Counter
from itertools import combinations
from math import factorial
from fractions import Fraction as Q

def rat(x):
    return {'num': x.numerator, 'den': x.denominator}

def partitions(n, lo=1):
    if not n:
        yield ()
    for i in range(lo,n+1):
        for p in partitions(n-i,i):
            yield (i,)+p

def solve(r):
    profiles=list(partitions(r))
    coeff={}
    columns={}
    for p in profiles:
        m=factorial(r)
        for j,a in Counter(p).items():
            m//=j**a*factorial(a)
        coeff[p]=(-1)**(r-len(p))*m
        columns[p]=Counter(s for k in range(len(p)) for s in combinations(p,k) if sum(s)<=r-1)
    tests=[s for i in range(r) for s in partitions(i)]
    def projection(s):
        return sum(coeff[p]*columns[p][s] for p in profiles)
    assert all(projection(s)==0 for s in tests if sum(s)<r-1)
    red=projection((1,)*(r-1))
    assert red==r
    # Independent rank check by recovering each shorter list using its largest-part deletion.
    restored={(1,)*r:1}
    for p in sorted(profiles,key=len,reverse=True)[1:]:
        s=p[:-1]
        assert sum(s)<r-1
        t=-sum(c*columns[q][s] for q,c in restored.items())
        restored[p]=Q(t,columns[p][s])
    assert restored==coeff
    defect=sum((-1)**(len(p)-1)*coeff[p] for p in profiles)
    assert defect==(-1)**(r-1)*factorial(r)
    return dict(r=r,profiles=len(profiles),strict_tests=sum(sum(s)<r-1 for s in tests),
                kernel={','.join(map(str,p)):rat(c) for p,c in coeff.items()},
                defect=rat(defect),red=rat(red))
rows=[solve(r) for r in range(3,13)]
if '--red' in sys.argv:
    assert rows[0]['red']['num']==0, 'At r=3 the newly visible pair has mass 3'
print(json.dumps(dict(tier="Exact rational finite examples",framework="Selected sublists have mass strictly below (r-1)/r",
                      red="Admit r-1 singleton cycles. Their projected coefficient is r.",rows=rows),indent=2))
