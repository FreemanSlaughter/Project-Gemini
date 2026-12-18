"""Exact scalar replay for pinning errors on pair and balanced-triple rows."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('assertions required')
def rat(x):return dict(num=x.numerator,den=x.denominator)
left=Q(1,4)
m=Q(1,3)
b=Q(7,20)
h=Q(1,12)
assert m-h==left and m+h<Q(1,2)
assert left<m-Q(1,150)<m+Q(1,150)<b
def sample(e):
    u=Q(4,3)-e
    if '--red-right' in sys.argv:u=e
    r=Q(2,3)-e
    assert (2-2*e-u,2-e-2*u)==(r,-r),'wrong right deviation'
    assert min(1+e,1+u,1+r,1-r,3-3*e)>=0
    return {k:rat(v) for k,v in [('pair',e),('right',u),('narrow',r),('wide',2-3*e)]}
a=Q(1,3)
z=Q(1,2)
if '--red' in sys.argv:a=z
assert 3*(a+a)==2 and 3*z+z==2,'wrong uniform threshold'
results=dict(narrow_uniform=rat(a),wide_uniform=rat(z),halfwidth=rat(h),
    examples=[sample(v) for v in (Q(0),a,z,Q(2,3))])
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(results,indent=1)+'\n')
assert json.loads(p.read_text())==results
print('PASS',a,z)
