"""Single-cell refinement of the six-part upper price. See r26_chorus_reference."""
import sys,json
from pathlib import Path
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r24_middle import *
from functools import lru_cache
from math import lcm
def cells(k):
 for j,(V,F,_) in enumerate(shapes(k,15)):
  A=list(map(sum,zip(*V)))
  K=[0]*k
  g=0
  for h in range(k+1):
   for J in combinations(range(k),h):
    if 15*sum(A[i] for i in J)<7*sum(A):
     g+=(-1)**h
     for i in J:K[i]+=(-1)**h
  assert g==0
  yield j,V,F,K
_,V,F,K=list(cells(6))[10]
def mass(d):
 total=Q(0)
 for P in bisect(V,d):
    k=6
    vol=Q(det(P),prod(sum(v) for v in P)*120)
    W=[[Q(x,sum(v))for x in v]for v in P]
    c=[sum(col)/6 for col in zip(*W)]
    Z=[[x/y-1 for x,y in zip(v,c)]for v in W]
    r=-min(map(min,Z))
    D=[sum(z)**2+sum(t*t for t in z)/(1-r)for z in Z]
    h=max(1/prod(v) for v in W)
    for v,z,w in zip(W,Z,D):
        x=-2*sum(a*b for a,b in zip(v,K))
        assert x>=0
        total+=x*vol/6*((1-sum(z)/7)/prod(c)+h*(sum(D)+2*w)/112)
 return ceil(total*10**12)
assert len(V)==6 and len(list(tri(V,F,6)))==1
assert K==[-2]*5+[4]
a=json.loads((root/'r26_chorus_reference.json').read_text())['rationals']
def t(k):
 v=a[k]
 return -Q(v['num']*10**12,v['den'])
assert (t('six10_lo'),t('six_signs_lo'))==(82960171,188103549)
d=12 if '--red' in sys.argv else 13
new=mass(d)
assert new<=82950200,'cell 10 budget lost'
upper=t('six_signs_lo')-(t('six10_lo')-1)+new
def rat(x):return dict(num=x.numerator,den=x.denominator)
doc=dict(depth=d,cell10=rat(new),total_six=rat(upper),unit='trillionth')
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(out.read_text())==doc
print('PASS',new,upper)
