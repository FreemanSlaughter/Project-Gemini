"""Scalar endpoint price control. The red control asks for 26 instead of 27."""
from fractions import Fraction as F
from math import factorial
import json,sys
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
L=10
q=3
E=sum(F(L**i,factorial(i)) for i in range(13))
cost=(q-1)**2*(q+2)+(q-1)**3*L
lower=L*(q**3-cost/E)
assert lower>260
upper=L*(26 if '--red' in sys.argv else q**3)
assert lower<upper,'26 times lambda fails at lambda=10 and U=1'
doc=dict(scale=L,U=1,lower=rat(lower),upper=rat(F(upper)),exp_lower=rat(E))
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',lower,upper)
