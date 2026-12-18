"""Scalar gates for the fixed rough-ninth background, signed counts through r=3,4,5."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError
here=Path(__file__).resolve().parent
if not (here/'cb25_dials.json').exists():here=here/'../../../shared/tables'
lo,hi=(Q(x['num'],x['den']) for x in json.loads((here/'cb25_dials.json').read_text())['drift'])
D=Q(109,25)
assert lo<hi<D and 4*D<27
def rat(v):return dict(num=v.numerator,den=v.denominator)
def check(r):
    B=1+sum(Q(1,j) for j in range(1,r+1))
    A=D*B/3
    m=2*r+5
    assert 3*(r+1)>m and 3*r<=m+1
    assert A>2 and A*A<=4*(A+1) and A+1>D
    partners=[r+5,r+6,r+7,r+8]
    assert max(partners)<=m and (r+1)+min(partners)>m
    ceiling=10+(m-r-6)
    assert ceiling==r+9 and B*lo>ceiling
    return dict(r=r,degree=m+1,lower_slack=rat(B*lo-ceiling),A=rat(A),axis_slack=rat(1-A*A/(4*(A+1))))
rows=[check(r) for r in (3,4,5)]
if '--red' in sys.argv:check(6)
print(json.dumps(dict(scope='Scalar gates only. Fixed rough-ninth background from cb25_dials. Red asks the same quadratic to reach r=6.',D=rat(D),rows=rows),indent=1))
