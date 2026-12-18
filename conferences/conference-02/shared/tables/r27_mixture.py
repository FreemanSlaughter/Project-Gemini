"""Exact finite arithmetic for the two-size mixture test. Python 3, no LP."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import sys,json
assert __debug__
def rat(q):
 q=Q(q)
 return dict(num=q.numerator,den=q.denominator)
def partial(n,h,b):
 # b is 0 or 1/8
 if not b:return Q(1)
 assert b==Q(1,8)
 v=1
 for j in range(1,h+1):v=v*8+(-1)**j*comb(n,j)
 return Q(v,8**h)
N,M,r,l=4097,2048,4,497
d=M-r*l
n=M+d
assert N==2*M+1==n+1+r*l and n+r+1==2113 and d==60
hs=[M-j*l-e for j in range(r+1) for e in (0,1)]
assert all((h+j+e)%2==0 for j in range(r+1) for e in (0,1) for h in [M-j*l-e])
# P_h(q) = truncated binomial sum for q nonzero vertex entries 2.
# Increment q using P_h(q+1)=P_h(q)-2P_{h-1}(q).
P=[1]*(M+1)
mins=[1]*len(hs)
for q in range(n+1):
 for i,h in enumerate(hs):
  v=(-1)**h*P[h]
  assert v>=-1
  mins[i]=min(mins[i],v)
 if q<n:P=[1]+[a-2*b for a,b in zip(P[1:],P)]
t=Q(1,8)
assert t*(n-d+1)>=4*d
gain=Q(3,4)*4**d*t**r
bound=(1+3**(r+1))/gain
assert bound<Q(1,10**28)
def density(x,y):
 return 1-sum(comb(r,j)*(-y)**j*partial(n+1,M-j*l,x) for j in range(r+1))
aligned=(density(t,t)+density(0,0))/2
separate=(density(t,0)+density(0,t))/2
assert aligned<0<separate<1
if '--red' in sys.argv:assert separate<0,'disjoint events evade this row'
if '--red-aligned' in sys.argv:assert aligned>=0,'common event breaks this row'
doc=dict(N=N,unit_count=n+1,heavy_count=r,heavy_units=l,unit_vertex_count=n+1,
 cutoff_indices=hs,vertex_minima=mins,threshold=rat(t),gain=rat(gain),joint_upper=rat(bound),
 matched_marginals={'aligned':rat(aligned),'disjoint':rat(separate)})
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',len(hs)*(n+1),'vertex tests, joint upper',bound,'aligned < 0 < disjoint')
