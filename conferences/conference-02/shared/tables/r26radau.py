"""Conditional on the signed unbalanced Beta(0,2) formula. Exact moment and integral endpoints."""
from fractions import Fraction as Q
import json,sys
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def H(t):
    # y=1-x, bracket = 2-6y+(3+t)y^2 decreasing for y<=1/2
    l,r=Q(0),Q(1,2)
    for _ in range(48):
        m=(l+r)/2
        if 2-6*m+(3+t)*m*m>=0:l=m
        else:r=m
    # Integrate y^3 times bracket times first 48 terms of 1/(1-y)
    a=Q(5,12)*sum(2*l**(4+j)/(4+j)-6*l**(5+j)/(5+j)+(3+t)*l**(6+j)/(6+j) for j in range(48))
    return a,a+Q(1,2**48)+(r-l)
mu=Q(2,5)
m2=Q(4*24+12*4,840)
def rule(a,b):
    p=(mu-a)/(b-a)
    assert 0<p<1 and (1-p)*a*a+p*b*b==m2,'second moment mismatch'
    return [(1-p)*x+p*y for x,y in zip(H(a),H(b))]
lo=rule(Q(1,4),Q(10,21))[0]
hi=rule(Q(2,5) if '--red' in sys.argv else Q(8,21),Q(1))[1]
print(lo*10**9//1, hi*10**9//1+1)
assert 0<lo<hi<Q(2343,10**6)
obj=dict(mean=rat(mu),second=rat(m2),low=rat(Q(lo*10**9//1,10**9)),high=rat(Q(hi*10**9//1+1,10**9)))
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(obj,indent=2)+'\n')
assert obj==json.loads(path.read_text())
