"""Constant bounds in the two-copy proof. Run --red for an over-tight transfer bound."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,sys
assert __debug__
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
# n>=125. For small indices |c_i|<=12i/(n-3). Error on any exceptional list.
surrogate=6+12*Q(125,122)
assert surrogate < 19
exception=5*23*Q(2*125,120)
assert exception < 240
# i in [p,63p) fits six dyadic bins.
assert 63 < 2**6
signed=6*4
# integer floor R/p >= 65, hence (R-p)/p >= 64
assert Q(125,2)+Q(19,6)>65
# five steps of at most 1/2 from 16/5 reach 7/10
assert Q(16,5)-5*Q(1,2)<=1
width=2*Q(5,32)**5/Q(21,5)
assert width>Q(4,100000)
transfer=Q(7,factorial(64))
ratio=transfer/width
out=dict(scope='Cap four parity-additive tagged strip. Scalar bounds only.',
         surrogate=rat(surrogate),exception=rat(exception),signed=signed,
         oriented_error_n=240+signed,split_error_n=2*(240+signed),
         transfer_error_n=480,width_lower=rat(width),transfer=rat(transfer),
         ratio=rat(ratio),green=rat(Q(1,10**83)),red=rat(Q(1,10**85)))
assert ratio < Q(1,10**(85 if '--red' in sys.argv else 83)), 'transfer gate'
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
print(out)
