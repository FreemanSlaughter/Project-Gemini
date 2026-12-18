"""Rational exponents for r28_dilate.md and r28_energy.md."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def row(c,a):
    threshold=3-2/c
    s=(threshold-a)/2
    freq=1/c+a/2
    assert s+freq==F(3,2) and s>0 and freq<2
    return {k:rat(v) for k,v in dict(weight=c,energy=a,critical=threshold,
                saving=s,harmonic=freq,mode_saving=s/3).items()}
c=F(7,5)
limit=(3-2/c-c)/2
assert limit==F(3,35)
q=limit if '--red' in sys.argv else F(1,12)
assert q<limit, 'endpoint gives zero saving'
assert (3-F(3,2)-F(4,3))/2==F(1,12)
data=dict(cap=row(F(3,2),F(3,2)),unit=row(F(1),F(9,10)),
          singular=row(c,c+2*q),q=rat(q),boundary=rat(limit))
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(out.read_text())==data
print('PASS. Singular width exponent', (limit-q))
