"""Exact arithmetic enclosures in r28_both.md. Counts use no enumeration."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__: raise RuntimeError('assertions required')
def rat(x): return dict(num=x.numerator,den=x.denominator)
B=41667 if '--red' in sys.argv else 41666
alpha=Q(1,10**6)
charge=alpha*(12*B+Q(13,3))
assert charge<Q(1,2),'posterior diagonal spent'
# Six distinct marks on a full list. A tiny part drops at least alpha/4.
lam=Q(1,4)
eps=alpha/2
assert lam*eps<alpha/4
assert (1-50*alpha)/2>lam
# k copies conditioned, k heavy and k^4 fresh at mass 1/8 each group.
k=10**12
L=k**4
c=alpha*Q(3,4)
u=Q(1,8*k)
v=Q(1,8*L)
assert max(u,v)<Q(1,32) and 2*k*u+L*v==Q(3,8)
x,y=2*u/Q(3,4),2*v/Q(3,4)
assert 1-(k+4)*x>Q(1,2) and 0<y<x
E2=Q(k+1,k+3)
variance=E2-Q(k+1,k+2)**2
assert Q(1,3*(k+3)**2)<=variance<=Q(1,k*k)
assert variance-x*E2<=-Q(1,12*k)
cov=-c*c/(48*k)
old=2*c/k
fresh=2*c*c/(k*k)
assert c/k+variance*c*c<=old and c/L+variance*c*c<=fresh
w=Q(1) if '--red-weight' in sys.argv else c/96
r=w*L/k
upper=w*w*old+2*w*cov+fresh
assert upper<0,'weighted separation lost'
assert min(k,r,L/r)>B
doc=dict(scope='diagonal and large-count variance enclosures',
    B=B,alpha=rat(alpha),charge=rat(charge),excess=rat(lam*eps),
    conditioning=k,heavy=k,light=L,ratio=rat(r),old_length=rat(u),light_length=rat(v),
    covariance_upper=rat(cov),variance_upper=rat(upper))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',charge,upper,r)
