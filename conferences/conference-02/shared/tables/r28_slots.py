"""Exact finite arithmetic supporting r28_slots.md."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
def rat(x):return dict(num=x.numerator,den=x.denominator)
a=Q(1,10**6)
B=499998 if '--red' in sys.argv else 499997
bounded_ratio=a*(1+2*B+Q(4,3))
bounded_slots=a*(1+2*(1+B)+Q(4,3))
assert max(bounded_ratio,bounded_slots)<1,'the diagonal bound is spent'
# Example at the interface r roughly sqrt(L). Changing to L=O(r) must fail.
rows=[]
for t in (2,3,5,8,13,21,34,55):
    l=t
    u=Q(1,2*t)
    r=3*t*t
    L=r if '--red-linear' in sys.argv else r*r
    fresh=(r*l)//u
    assert fresh<=L,'fresh-slot budget too small'
    assert 1-u/(r*l)<fresh*u/(r*l)<=1
    rows.append(dict(l=l,u=rat(u),ratio=r,allowed=L,fresh=fresh))
# Check a concrete failure outside the budget via the 031 moments.
t,x=Q(1,128),Q(1,64)
L=10**24
r=10**16
y=Q(1,L*L)
def p(*s): return a**len(s)*(1-2*t-2*sum(s))**(4+len(s))/(1-2*t)**4
X,Y=p(x),p(y)
v=X-X**2+2*Q(L,r)*(p(x,y)-X*Y)+Q(L,r*r)*(Y+(L-1)*p(y,y)-L*Y**2)
assert min(r,Q(L,r))>B and v<0
doc=dict(scope='finite threshold arithmetic and illustrative counts for r28_slots.md',
         bound=B,alpha=rat(a),ratio_charge=rat(bounded_ratio),slots_charge=rat(bounded_slots),
         replication=rows,failing_ratio=r,failing_slots=L,failing_variance=rat(v))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',B,bounded_ratio,bounded_slots,'outside variance negative',v<0)
