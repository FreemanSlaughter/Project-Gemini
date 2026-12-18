"""Verify the full sign law terminal bound and a low-list-only obstruction."""
from fractions import Fraction as Q
from math import comb
import json,sys
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
N,M,r,l=4097,2048,4,497
n=N-r*l
h=[M-j*l for j in range(r+1)]
d=h[-1]
assert d==60 and n==2109 and (n+r)%2==1 and all((j+t)%2==0 for j,t in enumerate(h))
P=[1]*(M+1)
mins=[1]*len(h)
gain=2**r*2**(d-1)
pmax=Q(1+3**r,gain)
assert pmax<Q(1,10**17)
minfull=None
for q in range(n+1):
 H=[(-1)**t*P[t] for t in h]
 for i,x in enumerate(H):
  assert x>=-1
  mins[i]=min(mins[i],x)
 if q>=2*d: assert H[-1]>=2**(d-1)
 for v in range(r+1):
  S=sum(comb(v,j)*2**j*H[j] for j in range(v+1))
  good=v==r and q>=2*d
  assert S>=-3**r+int(good)*gain
  if good:minfull=S if minfull is None else min(S,minfull)
 if q<n:P=[1]+[x-2*y for x,y in zip(P[1:],P)]
# exchangeable low signs, exactly one minus in each observed pair
local=[Q(1),Q(1,2),Q(0)]
value=sum(comb(5,j)*(-2)**j*local[j] for j in range(3))
assert value==-4 and 1-value==5 and 5*local[1]>1
if '--red' in sys.argv:assert value>=-1,'low sign laws do not imply the full signed bound'
if '--red-prob' in sys.argv:assert pmax<Q(1,10**18),'coarse geometric gate alone loses this digit'
sharp=Q(1+3**r,minfull+3**r)
assert sharp<Q(7,10**53)
doc=dict(minimum_based_upper=rat(sharp),total=N,unit_count=n,other_units=l,other_count=r,cutoffs=h,vertex_minima=mins,threshold=2*d,
 gain=gain,coarse_probability_upper=rat(pmax),minimum_on_event=minfull,
 low_red=dict(negative_moments=list(map(rat,local)),signed_value=rat(value),density=rat(1-value)))
file=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:file.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(file.read_text())
print('PASS',len(h)*(n+1),'rows, probability <=',pmax,'minimum on event',minfull)
