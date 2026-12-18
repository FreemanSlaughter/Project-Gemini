"""Rational enclosures for the first two signed even tent integrals."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
def arct(q):
 terms=[Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(16)]
 return sum(terms),sum(terms[:-1])
# 4 atan(1/5)-atan(1/239) in (0,pi/2), tangent 1
a=2*Q(1,5)/(1-Q(1,25))
a=2*a/(1-a*a)
assert (a-Q(1,239))/(1+a*Q(1,239))==1
l,h=arct(5);u,v=arct(239)
pl=16*l-4*v;ph=16*h-4*u
ll=sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(16))
lh=ll+Q(2,33*3**33)*Q(9,8)
n=256
partial=sum(Q(1,i**3) for i in range(1,n+1))
zl=partial+Q(1,2*(n+1)**2)
zh=partial+Q(1,2*n**2)
assert 3<pl<ph<4 and 0<ll<lh<1
H2=4*ll,4*lh
H4=3*zl-Q(2,3)*ph**2*lh,3*zh-Q(2,3)*pl**2*ll
tail=2-H2[1]-H4[1],2-H2[0]-H4[0]
assert -Q(95456,100000)<H4[0]<H4[1]<-Q(95455,100000)
assert Q(18196,100000)<tail[0]<tail[1]<Q(18196 if '--red' in sys.argv else 18197,100000),'signed tail'
def enc(x):return dict(num=x.numerator,den=x.denominator)
D={k:list(map(enc,w)) for k,w in [('pi',(pl,ph)),('log2',(ll,lh)),('zeta3',(zl,zh)),('H2',H2),('H4',H4),('signed_even_ge6',tail)]}
p=Path(__file__).with_suffix('.json')
if '--emit' in sys.argv:p.write_text(json.dumps(D,indent=2)+'\n')
assert json.loads(p.read_text())==D
print('PASS -0.95456 < H4 < -0.95455, 0.18196 < signed tail < 0.18197')
