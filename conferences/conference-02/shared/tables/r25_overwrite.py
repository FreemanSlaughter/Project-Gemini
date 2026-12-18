"""AM-GM mass threshold and dual budget. No grid LP.
The red control moves down one odd n in the sufficient count bound.
"""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
n=213 if '--red' in sys.argv else 215
def rat(q):return dict(num=q.numerator,den=q.denominator)
mass=Q(9*(n-5)*(n-7),16*n*n)
c=Q(17,32)
assert n>7 and mass>=c,('AM-GM allowance',n,mass-c)
# Increasing product (1-5/n)(1-7/n) thereafter.
a=(1+c)/(2*c-1)
j=2*(1+a)
assert j==51
data=dict(scope='symbolic lower bound on ordered balanced triple mass and upper bound on dual absolute mass',
          first_odd=n,mass=rat(mass),required=rat(c),spare=rat(mass-c),
          singleton_upper=rat(a),absolute_upper=rat(j),red='AM-GM allowance fails at 213')
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(p.read_text())==data
print(data)
