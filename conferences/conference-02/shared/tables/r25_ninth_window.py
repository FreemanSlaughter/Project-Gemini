"""Rough-ninth single-window geometry. Lean verifies the width lower bounds.
--red lowers the strict window's upper endpoint by 1/270.
"""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
assert __debug__
def rat(q): return dict(num=q.numerator,den=q.denominator)
def row(a,b): return dict(left=rat(a),right=rat(b),width=rat(b-a))
a,b=Q(1,9),Q(1,4)
c,d=Q(4,27),Q(8,27)
assert b-a==Q(5,36) and d-c==Q(4,27) and 2*c==d and 3*d+a==1
assert 2*a>c and b+c<Q(2,5)
# For any ordered list of length >=4, (smallest, second) belongs to
# x >= a, y >= x, x+3y <= 1. Extreme vertices after splitting at y=c.
for p in [[(a,a),(a,c),(c,c)],[(a,c),(c,c),(b,b),(a,d)]]:
    assert all(a<=x<=b for x,y in p)
    assert all(c<=x+y<=d for x,y in p) or all(c<=y<=d for x,y in p)
red=d-Q(1,270)
t=(red+d)/2
quad=[1-3*t,t,t,t]
subsets=[sum(s) for k in (1,2,3) for s in combinations(quad,k)]
assert min(quad)>a and sum(quad)==1
assert not any(c<=u<=red for u in subsets)
assert any(c<=u<=(red if '--red' in sys.argv else d) for u in subsets),'missed rough quadruple'
out=dict(scope='subset-sum geometry only, analytic Type II left open',
         unrestricted=row(a,b),strict_lower_endpoint=row(c,d),
         red=row(c,red),missed_quadruple=list(map(rat,quad)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(path.read_text())==out
print(out)
