"""Integer verifier for the one-deletion terminal estimate. No LP."""
from fractions import Fraction as Q
from math import comb,lcm
from pathlib import Path
import json,sys
assert __debug__
def rat(x): return dict(num=x.numerator,den=x.denominator)
def deleted(n,h):
 # D_h(q) via Pascal recurrence in q after clearing n-j denominators.
 D=lcm(*range(n-h,n+1))
 a=[(-1)**h*n*D//(n-j) for j in range(h+1)]
 vals=[]
 for q in range(n):
  vals.append(a[0])
  a=[x-2*y for x,y in zip(a,a[1:])]+[a[-1]]
 assert all(vals[q]==sum((-1)**h*(-2)**j*comb(q,j)*n*D//(n-j)
                         for j in range(h+1)) for q in (0,h-1,h,n-1))
 return D,vals
N,M,n=4097,2048,2108
special=[497]*4+[1]
assert 2*M+1==n+sum(special)==N
cost=0
H=set()
for mask in range(32):
 w=sum(x for j,x in enumerate(special) if mask>>j&1)
 h=M-w
 assert (h-mask.bit_count())%2==0
 cost+=2**mask.bit_count()*(1+(mask==31))
 if mask==31: assert h==59
 else:H.add(h)
assert cost==275 and 4*59<=n
D,K=deleted(n,59)
assert min(K)>=-2*D
# Minimum signed partial sum in each ordinary group.
P=[1]*(M+1)
low={h:1 for h in H}
gain=None
for q in range(n+1):
 for h in H:
  val=(-1)**h*P[h]
  assert val>=-1
  low[h]=min(low[h],val)
 if q>=120:
  x=16*P[60]
  gain=x if gain is None else min(gain,x)
 if q<n:P=[1]+[x-2*y for x,y in zip(P[1:],P)]
bound=Q(cost+1,gain)
assert 0<bound<Q(3,10**52)
B,red=deleted(60,20)
assert Q(red[19],B)<-2
five=1-(1-2*5*Q(1,4))
assert five==Q(5,2) and 5*Q(1,4)>1
if '--red-five' in sys.argv:assert five<=2,'proper lifts alone do not give a rowwise cap'
if '--red' in sys.argv:assert red[19]>=-2*B,'one third fails'
if '--red-prob' in sys.argv:assert bound<Q(2,10**52),'coarse sum loses this digit'
doc=dict(five_density=rat(five),total=N,designated=n,special=special,proper_min={str(h):low[h] for h in sorted(H)},
 deleted_min=rat(Q(min(K),D)),threshold=120,cost=cost,gain=gain,event_upper=rat(bound),
 red=dict(n=60,h=20,q=19,value=rat(Q(red[19],B))))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',len(H)*(n+1)+n,'rows',bound)
