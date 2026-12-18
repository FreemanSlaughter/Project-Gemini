"""Rational scalar checks for the combined Type I inequality."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
assert Q(6,7)**4>Q(1,2)
assert 2*sum(Q(6,7)**j for j in range(8)) < 14
eps=Q(1,128 if '--red' in sys.argv else 256)
fixed_loss=Q(1,16)+16*eps
left=1-Q(1,8)-fixed_loss
assert left>0 and left**2>Q(1,2),"the scalar bound no longer gives one eighth"
def enc(x):return dict(num=x.numerator,den=x.denominator)
d={'ratio_upper':enc(Q(6,7)),'coefficient':enc(eps),'fixed_loss':enc(fixed_loss),'square_margin':enc(left**2-Q(1,2))}
path=Path(__file__).with_suffix('.json')
if '--emit' in sys.argv:path.write_text(json.dumps(d,indent=2)+'\n')
assert d==json.loads(path.read_text())
print('PASS',d)
