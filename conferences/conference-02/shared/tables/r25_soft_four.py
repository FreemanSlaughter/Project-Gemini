"""Directed endpoint checks for the soft four-factor sign lemma, 0 <= phi(x) <= 64*x**6.
--red tries the same endpoint inequalities with multiplier constant 80.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
C=80 if '--red' in sys.argv else 64
p=Q(16,57)
r=Q(1,8)
z=Q(1,4)
m=Q(C,64)
# For h = 1 - 24 u^8/19 + 2 u^48/7 - 3 u^160/133,
# g''(x)/x^7 on 0 < x <= 3/8 has these bounds.
lo=Q(384*128,19)-Q(192*128,7)*Q(3,4)**40
hi=Q(384*128,19)
def rat(x):return dict(num=x.numerator,den=x.denominator)
checks={}
def gt(label,x,y):
    assert x>y,(label,x,y)
    checks[label]={'lhs':rat(x),'rhs':rat(y),'slack':rat(x-y)}
gt('curvature_lower',lo,2500)
gt('curvature_upper',2600,hi)
gt('curvature_ratio',Q(1,10),Q(2600,2500)*Q(2,3)**7)
gt('tiny_c',2250,2*C*C*r**4+Q(C*C,2)*r**3)
gt('error_under_quarter',260,C*(1+3*m+Q(C,2)*z**5))
gt('tiny_b',2250*(r+r/2)**7,260*r**5)
gt('middle_left',1,2*p+Q(260*64,4**8))
gt('middle_right',(1-Q(3,4)**8)**3/2,p+Q(260,4**6))
# b*a^5 <= 1/4096, b^6 <= 1/729
large=m*Q(C,729)+(1+2*m+Q(C,2*243))*Q(C,4096)
gt('large_left',1,2*p+large)
gt('large_right',(1-Q(24,19)*Q(3,4)**8)/2,p+large)
data=dict(bound=C,checks=checks,red='C=80 exceeds the 260 allowance',scope='scalar endpoint checks only')
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(path.read_text())==data
print('passed',len(checks),'endpoint checks')
