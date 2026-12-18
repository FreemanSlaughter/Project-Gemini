"""Rational gates for the giant-part estimate. --red increases the support."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
p=Q(22,7)/4
r=3-p*p
assert r>Q(7,3) and Q(7,3)**4>25
# y = 1-x, 1/(1-y) <= 1 + B*y on [0,a].
def moment(a,B,k):return a**(k+1)/(k+1)+B*a**(k+2)/(k+2)
a=Q(1,2) if '--red' in sys.argv else Q(9,25)
b=Q(1,3)
c=moment(a,1/(1-a),3)
d=81*p*(moment(b,Q(3,2),3)-3*moment(b,Q(3,2),4))
hi=p**4*(c+d)/9
print(float(hi))
assert hi<Q(619,250000)
obj={k:rat(v) for k,v in dict(ratio=r,first=c,third=d,charge=hi).items()}
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(obj,indent=2)+'\n')
assert obj==json.loads(path.read_text())
