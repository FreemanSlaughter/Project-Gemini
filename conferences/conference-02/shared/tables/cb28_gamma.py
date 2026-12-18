"""Exact scalar margins for cb28_gamma.md. Run --red for the failed bandwidth."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
from math import factorial
assert __debug__
lo,hi=F(141421,100000),F(99,70)
assert lo**2<2<hi**2
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def row(d,p):
    assert d<=F(23,48)
    assert p<lo
    gain=d*(p-1)-(F(3,2)-lo)
    assert gain>0
    return {k:rat(v) for k,v in dict(shape=d,power=p,tail_gain_lower=gain,
                  bandwidth_power_upper=p/(F(3,2)-hi)).items()}
rows=[row(F(1,3),F(9,7)),row(F(23,48),F(6,5))]
low=F(19,10)*(F(7,10)-F(1,25))-F(5,4)
assert low>0 and 4<F(25,16)*F(8,3)
assert F(1,4)-F(23,96)==F(1,96)
assert 297*100<sum(F(16**j,factorial(j)) for j in range(10))
high=F(19,10)/48-F(1,100)
assert high>0
m=13 if '--red' in sys.argv else 14
assert (F(3,2)-lo)*13<F(6,5)
assert m*(F(3,2)-hi)>=F(6,5),'13 cannot absorb this filter rate'
doc=dict(sqrt2=[rat(lo),rat(hi)],outer_low_margin=rat(low),
         outer_high_margin=rat(high),variants=rows)
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',low,high)
