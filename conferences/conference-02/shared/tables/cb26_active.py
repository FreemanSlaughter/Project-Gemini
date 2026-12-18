"""Active pair merges on six-part free cells. --red keeps all merges."""
from fractions import Fraction as Q
from itertools import combinations
import json,sys
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def logbounds(r):
 t=(r-1)/(r+1)
 lo=2*sum(t**i/i for i in range(1,16,2))
 return lo,lo+2*t**17/(17*(1-t*t))
V=range(6)
p=list(combinations(V,2))
tr=list(combinations(V,3))
for t in tr:
 assert sum(Q(1,3) for e in p if set(e).isdisjoint(t))==1
x=Q(349,100);h=15-4*x
lo=x+h+x-7
hi=x-lo
assert 1<lo<hi<x and h>1 and 2*x<7 and hi+h+x==7
K=2*(1-4*(x+h)/15)
assert K==-Q(52,125)
A=[23,25,44,46,47,70]
assert sum(A)==255 and all(sum(A[i] for i in e)<119 for e in p)
T=[t for t in tr if sum(A[i] for i in t)<119]
active=[e for e in p if any(set(e).isdisjoint(t) for t in T)]
assert len(T)==10 and all(sum(1 for e in active if set(e).isdisjoint(t))==3 for t in T)
upper=Q(2,3)*logbounds(Q(3))[1]
bad=Q(4,3)*logbounds(hi/lo)[0]
assert upper<Q(733,1000)<1<Q(117,100)<bad
assert (bad if '--red' in sys.argv else upper)<1,'unpruned incoming mass exceeds one'
print(json.dumps(dict(scope='Continuum reciprocal measure, six parts, all pairs low, negative K. Reverse incoming mass without a K multiplier.',
 example=A,active=active,weight=rat(Q(1,3)),upper=rat(upper),
 neighbor=list(map(rat,[h]+[x]*4)),split=list(map(rat,[lo,hi])),K=rat(K),unpruned_lower=rat(bad)),indent=2))
