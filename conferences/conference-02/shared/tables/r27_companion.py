"""Exact interpolation certificates for the eleven and twelve tiny splits.
--red asks for the strict eleven conclusion given just the two scalar cubics.
--red-pair drops one of the two extra empty quadratic contributions.
"""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
from math import comb
import json,sys
assert __debug__
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
def enc(weights):
    return {str(k):rat(v) for k,v in weights.items()}
def dot(w,f):return sum(a*f(t) for t,a in w.items())
p={1:Q(88,63),4:-Q(187,441),11:Q(4,147)}
s={0:Q(11,126),3:-Q(44,315),8:Q(11,210)}
z={0:-Q(3,63),8:Q(11,63),11:-Q(8,63)}
p12={1:Q(22,15),4:-Q(11,21),11:Q(2,35)}
z12={0:Q(44,324),3:-Q(88,324),9:Q(88,324),12:-Q(44,324)}
for w in [p,p12]:assert all((-1)**t*x<0 for t,x in w.items())
for w in [s,z]:assert all((-1)**t*x>0 for t,x in w.items() if t or w!=z)
for i in range(4):
    f=lambda t:t**i
    assert dot(p12,f)+(i==3)*dot(z12,f)==(i==0)
    assert dot(p,f)+(i>=2)*dot(s,f)==(i==0) if i<3 else dot(p,f)+3*dot(s,f)+dot(z,f)==0
    if i<2:assert dot(s,f)==0 and dot(z,f)==0
    if i==2:assert (1 if '--red-pair' in sys.argv else 2)*dot(s,f)+dot(z,f)==0,'missing an empty term'
# Also check every binomial term directly for every pairing of the six macros.
def pairings(A):
    if not A:yield [];return
    for j in A[1:]:
        for rest in pairings([x for x in A[1:] if x!=j]):yield [{A[0],j}]+rest
count=0
for parts in pairings(list(range(6))):
    for d in (0,1,2,3):
        for i in range(4 if d<2 else 4-d):
            for T in combinations(range(6),i):
                F=lambda t:comb(t,d)
                val=dot(p,F)+sum(set(T)<=pair for pair in parts)*dot(s,F)+(not T)*dot(z,F)
                assert val==(d==0)
                count+=1
def norm(w):return sum(map(abs,w.values()))
bound=1+norm(p)+3*norm(s)+norm(z)+2*z[0]
bound12=1+norm(p12)+norm(z12)
assert bound==Q(2896,735)<4 and bound12==Q(730,189)<4
# Eleven-copy relaxation, the giant z has the same leading term as P.
# P(0)>3 by itself violates cap four. For exact equality, mix with constant 1.
def P(t):return Q(-4*t**3+78*t*t-416*t+507,165)
def Z(t):return Q(-4*t**3+66*t*t-272*t+165,165)
assert P(0)==Q(169,55)
mix=Q(55,57)
assert mix*P(0)+(1-mix)==3
for t in range(12):
    assert abs(Z(t))<=1 and (not t or abs(P(t))<=1)
    assert 0<=1+(-1)**t*(mix*P(t)+1-mix)<=4
if '--red' in sys.argv:assert 1+mix*P(0)+1-mix<4,'two scalar polynomials permit four'
doc=dict(scope='Formal cubic projection on free six-cells with all pairs low. See r27_companion.md for translation and giant hypotheses.',
 eleven=dict(P=enc(p),S=enc(s),Z=enc(z),upper=rat(bound),gap=rat(4-bound),checks=count),
 twelve=dict(P=enc(p12),Z=enc(z12),upper=rat(bound12)),
 relaxed=dict(P=[rat(P(i)) for i in range(12)],Z=[rat(Z(i)) for i in range(12)],mix=rat(mix)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',count,bound,bound12,4-bound)
