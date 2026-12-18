"""Uniform scalar gates for a depressed tent at every finite integer roughness t."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def check(d):
    # N = d*m*t*2^t, delta=1/(m*t), m>=4. Coefficients bounded by 6/f^2.
    assert 4*12 < 6*3**2
    e=Q(14,2*d)
    return dict(multiplier=d,scaled_error=rat(e),negativity=rat(1-e),minimum_reference=rat(1-(1+e)/4))
good=check(16)
bad=check(7)
assert good['minimum_reference']==rat(Q(41,64))
assert 14<Q(16*4*3*8)
assert (bad if '--red' in sys.argv else good)['negativity']['num']>0,'strict negativity lost'
obj=dict(scope='Finite rough sectors, t integer >=3, m integer >=4, N=multiplier*m*t*2^t. Scalar sufficient conditions only.',
 green=good,red=bad,coeff_bound=6,norm_bound=13,defect=rat(Q(7,16)),examples=[dict(t=t,m=4,N=64*t*2**t,delta=rat(Q(1,4*t))) for t in [3,9,12,20,126]])
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(obj,indent=2)+'\n')
assert json.loads(dest.read_text())==obj
print(good)
