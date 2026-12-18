"""Rational log bounds and Bernstein control of three padding lengths."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys,json
assert __debug__
def rat(v):
 return dict(num=v.numerator,den=v.denominator)
def read(v):
 return Q(v['num'],v['den'])
def log(x):
 if x<1:
  l,h=log(1/x)
  return -h,-l
 z=(x-1)/(x+1)
 lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(14))
 return lo,lo+2*z**29/(29*(1-z*z))
a=Q(26,100); e=Q(483,10000); b=e+Q(1,2); q=Q(6658,100000); p=Q(216,1000)
assert e<q<p*(a+e)
u=Q(3922,10000)
slope=2*b/(1+2*u)-2*a/(1-u*u)
L=a*log((1-u)/(1+u))[1]+b*log(1+2*u)[1]+abs(slope)
G=e*log(2*q/e)[0]+(q-e)*log(q/(q-e))[0]+b*log(b/(b-e))[0]-(a+e)*log((a+e)/a)[1]+e*log((b-e)/a)[0]
assert L<Q(1021,10000)<Q(1022,10000)<G
poly={0:Q(1),1:Q(-1781,1000),4:Q(1067,1000),17:Q(-197,1000)}
def bern(x,y):
 # degree 17 after z=x+(y-x)t
 r=[sum(poly[k]*comb(k,j)*x**(k-j) for k in poly if k>=j)*(y-x)**j for j in range(18)]
 return [sum(r[j]*Q(comb(i,j),comb(17,j)) for j in range(i+1)) for i in range(18)]
z=1-2*p
pieces=64
h=(1-z)/pieces
bounds=[bern(z+i*h,z+(i+1)*h) for i in range(pieces)]
lo=min(map(min,bounds));hi=max(map(max,bounds))
print('L,G,lo,hi in millionths',[(v*10**6)//1 for v in (L,G,lo,hi)])
assert 0<lo<=hi<Q(1,10)
root=Path(__file__).parent
def load(f):return json.loads((root/f).read_text())
xi=read(load('r27_entropy.json')['result']['xi'])
price=load('r26_chorus_reference.json')['rationals']
mass=-read(price['six_signs_lo'])
for k in (8,10):
 mass+=Q(next(r[4] for r in load('cb25_centroid.json')['rows'] if r[0]==k),10**12)
assert mass==Q(188104964,10**12)
cost=Q(2045,1000)*mass+xi/10
gap=read(load('r26_giant.json')['margin'])-cost
assert gap>0
red=sum(x*Q(56,100)**k for k,x in poly.items())
assert red>Q(1,10)
if '--red' in sys.argv:assert red<=Q(1,10),'same polynomial misses at p=.22'
if '--red-rate' in sys.argv:assert L<Q(102,1000),'loss exceeds tighter gate'
if '--red-price' in sys.argv:assert gap>xi/200,'residual .105 spends the margin'
doc=dict(scope='nonnegative half projection, low sign laws, tiny lifts through .76',p=rat(p),a=rat(a),
 e=rat(e),q=rat(q),u=rat(u),upper_loss=rat(L),lower_gain=rat(G),poly={str(k):rat(x) for k,x in poly.items()},
 pieces=pieces,minimum=rat(lo),maximum=rat(hi),mass=rat(mass),xi=rat(xi),cost=rat(cost),gap=rat(gap),red=rat(red))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',pieces*18,cost,gap)
