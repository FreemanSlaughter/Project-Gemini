"""Scalar replay for cb28_holder.md. --red replaces exponent eight by seven."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
p=7 if '--red' in sys.argv else 8
d=F(23,48)
s=F(99,70)
assert s*s>2
a=F(3,2)-s
q=F(40,41)
S=dict(center=12*q*a-1,holder=12*(1-q)*d-F(1,p),
       direct=12*(1-q)*d+2*d-1,dyadic=d-F(p-1,4*p))
assert S['holder']>0, 'order seven loses the Holder margin at bandwidth M^12'
assert list(S.values())==[F(1,287),F(5,328),F(97,984),F(25,96)]
assert all(v>0 for v in S.values())
doc=dict(order=p,shape=rat(d),width_power=rat(q),sqrt2_upper=rat(s),
         savings={k:rat(v) for k,v in S.items()})
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(out.read_text())
print('PASS',S)
