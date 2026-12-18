"""CB26 035. Upper harmonic rectangles for two or three unobserved coordinates."""
import sys,json
from pathlib import Path
from math import isqrt
from fractions import Fraction as Q
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'cb26_visible.json').exists():root=Path('../../shared/tables').resolve()
data=json.loads((root/'cb26_visible.json').read_text())
def read(k):return Q(data[k]['num'],data[k]['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def upper(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
D,E,b=map(read,['D','E','b'])
def bound(H):
 S=10**12
 w=[0]*H+[(S+i-1)//i for i in range(H,5*H)]
 acc=[0]
 for x in w:acc.append(acc[-1]+x)
 def interval(l,r):return max(0,acc[max(0,min(5*H,r))]-acc[max(0,min(5*H,l))])
 two=three=0
 for i in range(H,5*H):
  for j in range(H,min(5*H,7*H-i)):
   v=w[i]*w[j]
   if i+j+2>3*H:two+=v
   u=min(5*H,7*H-max(i,j))
   # The triple misses [7,8]. An open box can meet the high region
   # only when i+j+k+3>8H.
   three+=v*(interval(H,min(u,7*H-i-j))+interval(max(H,8*H-i-j-2),u))
 A=Q(three,6*S**3);B=Q(two,2*S**2)
 return dict(H=H,three=rat(A),two=rat(B),cost=rat(upper(D*A)+upper(E*b*B)))
green=bound(128);red=bound(4)
print(green,red)
doc=dict(scope='CB26 035 same five cells, all pairs low and triples off band. Coefficient for fitted giant pair errors only.',green=green,red=red)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
def price(t):return Q(t['cost']['num'],t['cost']['den'])
assert price(green)<Q(26566,10**6)<price(red)
if '--red' in sys.argv:assert price(red)<Q(26566,10**6),'mesh 1/4 misses .026566'
