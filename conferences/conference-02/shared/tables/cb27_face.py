"""Cell 10. Invert the equality conditions from CB27 028 on the original low domains."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def check(c,u,v,w):
    a,d,e=[F(t,100) for t in (30*c+24*u-33*v,60*c-12*u+24*v,10*c-12*u+9*v)]
    x,y,z=(a+2*d+3*e)/3,d/3+e,e
    b=c-w
    A,B,D=5*x,10*y,10*z
    assert a+d+e==c and 3*x-3*y+z==c
    assert A-2*B+3*D==-u and 2*A-3*B+3*D==-v
    assert c+2*A+4*B-8*D-2*b==9*c+2*u+v+2*w
    assert 50*(b-x)==20*c+6*u-7*v-50*w
    return [a,d,e,x,b,b-x,9*c+2*u+v+2*w]
for k in range(4):check(*(int(k==j) for j in range(4)))
u,v,w=F(1),F(1),F(19,50)
r=check(1,u,v,w)
assert min(r)>=0 and r[-2]==0 and r[-1]==F(319,25)
assert 6*u/5+11*v/10+5*w/2>1
bad=check(1,u,v,F(39,100))
assert bad[-2]==-F(1,100)
if '--red' in sys.argv:assert min(bad)>=0,'sixth marginal too small'
doc=dict(fields='u v w q1 q2 q3 singleton sixth sixth_only price'.split(),
         witness=list(map(rat,[u,v,w]+r)),red=list(map(rat,[u,v,F(39,100)]+bad)))
p=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print('PASS four linear coefficient checks, 319/25 sharp, red mass -1/100')
