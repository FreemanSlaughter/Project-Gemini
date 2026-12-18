"""Exact diagonal sign changes on the four-mode triple, DMS-2026-06 section 3.
For 0 < u < 1/4, use z = tan(pi u/4), D = 1+z^2. The normalized
score is 1-2g(u)/g(0)+g(2u)/g(0). Multiply by 34 D^14 and expand
cos(f*pi*u/2)+i sin(f*pi*u/2)=(1+iz)^(2f)/D^f. The endpoint satisfies
.15 < tan(pi/16) < .2 by tan(pi/8)=sqrt(2)-1 and the doubling formula.
Run --red to drop the two smallest roots, --red-sign to flip a sine sign.
"""
import json,sys
from math import comb
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError('assertions required')

def rat(x):return dict(num=x.numerator,den=x.denominator)
P=[0]*29
for i in range(15):P[2*i]=34*comb(14,i)
for f,c,C,S in [(1,19,1,1),(3,-21,-1,1),(5,4,-1,-1),(7,-2,1,-1)]:
    if f==5 and '--red-sign' in sys.argv:S=-S
    for r,a in [(f,-2),(2*f,1)]:
        for j in range(2*r+1):
            for k in range(15-r):
                P[j+2*k]+=a*c*[C,S,-C,-S][j%4]*comb(2*r,j)*comb(14-r,k)
assert P[:3]==[0,0,-40],'quadratic coefficient at zero'
def double(x):return 2*x/(1-x*x)
assert (1+double(Q(3,20)))**2<2<(1+double(Q(1,5)))**2
def value(t):return sum(c*t**i for i,c in enumerate(P))
def variations(a,b):
    # Coefficients of (1+x)^28 P((a+b*x)/(1+x)) times 1000^28.
    T=[0]*29
    for i,c in enumerate(P):
        for j in range(i+1):
            v=c*1000**(28-i)*comb(i,j)*a**(i-j)*b**j
            for k in range(29-i):T[j+k]+=v*comb(28-i,k)
    signs=[1 if t>0 else -1 for t in T if t]
    return sum(x!=y for x,y in zip(signs,signs[1:]))
pts=[0,21,22,48,49,148,149,200]
counts=[variations(a,b) for a,b in zip(pts,pts[1:])]
print(counts)
assert counts==[0,1,0,1,0,1,0]
assert sum(counts)==(1 if '--red' in sys.argv else 3),'interior root count'
roots=[]
for a,b,m in zip(pts,pts[1:],counts):
    lo,hi=Q(a,1000),Q(b,1000)
    assert value(hi)!=0
    if not m:continue
    assert value(lo)*value(hi)<0
    for _ in range(35):
        mid=(lo+hi)/2
        if value(mid)*value(lo)>0:lo=mid
        else:hi=mid
    assert value(lo)*value(hi)<0
    roots.append([rat(lo),rat(hi)])
data=dict(variable='z=tan(pi*u/4)',factor='34*(1+z^2)^14',numerator_ascending=P,
          edges=[rat(Q(x,1000)) for x in pts],variations=counts,roots_z=roots)
dst=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:dst.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(dst.read_text())==data
print('PASS')
