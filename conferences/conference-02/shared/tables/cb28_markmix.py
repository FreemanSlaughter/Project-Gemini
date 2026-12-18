from fractions import Fraction as Q
from pathlib import Path
import sys,json
def rat(x):return dict(num=x.numerator,den=x.denominator)
reference=27*12**3*Q(8,7)*Q(4,3)
assert 2*reference+1<2**18
def margin(k):
    z=1-Q(1,16)-Q(k,2**22)*2**18-Q(1,8)
    return z*z-Q(1,2)
out=dict(scope='Scalar charges only',reference=rat(reference),green=rat(margin(1)),red=rat(margin(4)))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(p.read_text())==out
print(out)
assert margin(4)<0
assert margin(4 if '--red' in sys.argv else 1)>0,'prime margin'
