"""Exact examples for the cycle sum and deletion bounds in r28_cycles.md."""
from math import comb, factorial
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('assertions required')
def rat(x):return dict(num=x.numerator,den=x.denominator)
def parts(n):
    if not n:yield ();return
    for p in parts(n-1):
        yield p+(1<<(n-1),)
        for j,b in enumerate(p):
            yield p[:j]+(b|(1<<(n-1)),)+p[j+1:]
def cycleweight(p):
    v=1
    for b in p:v*=factorial(b.bit_count()-1)
    return v
def cancel(n,flat=False):
    return sum((-1)**len(p)*(1 if flat else cycleweight(p)) for p in parts(n))
values=[cancel(n) for n in range(9)]
assert values==[1,-1]+7*[0] and cancel(3,True)==1
# Selecting blocks fixes their cycles. Count signed completions per exact marked family.
from collections import Counter
T=Counter()
for p in parts(7):
    for s in range(len(p)+1):
        for v in combinations(p,s):
            T[v]+=(-1)**(len(p)-s)*cycleweight(p)
for v,w in T.items():
    u=7-sum(v).bit_count()
    assert w==cycleweight(v)*values[u]
# n = 2M - wT, h = M - wT + omitted - xi. Check parity, allowing even merged blocks.
for M in (20,22):
    for W in range(M):
        for r in range(W+1):
            for xi in (0,1):
                assert (-1)**(2*M-W+r+xi)==(-1)**(M-W+r-xi)
def D(n,m,h,q):
    return sum((-1)**(h+j)*2**j*comb(q,j)*Q(comb(n,j),comb(m,j)) for j in range(h+1))
worst=Q(0);cases=0
for n in range(3,26):
    for m in range(2,n):
        for h in range(1,m//2+1):
            for q in range(m+1):
                x=D(n,m,h,q);cases+=1
                if q<=h:
                    R=Q(comb(n,2*h),comb(m,2*h))
                    assert abs(x)<=R
                    worst=max(worst,-x/R)
                else:
                    assert x>=Q(q-h,q)*2**h*comb(q,h)
                    if q>=2*h:assert x>=Q(q,h)**h
assert D(20,10,4,3)<-1
if '--red' in sys.argv:assert cancel(3,True)==0,'plain partitions leave an uncancelled triple'
if '--red-loss' in sys.argv:assert D(20,10,4,3)>=-1,'multi-deletion needs an exponential allowance'
doc=dict(scope='Finite checks only. General proof in r28_cycles.md',cycle=values,flat3=cancel(3,True),
         marked_families=len(T),count_rows=cases,loss_fraction=rat(worst),red_loss=rat(D(20,10,4,3)))
p=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print(doc)
