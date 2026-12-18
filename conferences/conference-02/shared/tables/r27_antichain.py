"""R27 I2. Rational end inequalities, signed antichains and pure triples."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
assert __debug__
def rat(q):
    q=Q(q)
    return dict(num=q.numerator,den=q.denominator)
def exp_lb(x,m):
    return sum(x**i/factorial(i) for i in range(m+1))
s=Q(19,6)
e0=exp_lb(Q(3,4),4)
e1=exp_lb(Q(5,6),4)
assert e0*Q(475,1000)>1 and e1*Q(437,1000)>1
r0=s*(1+2*Q(475,1000))/(4*s-1)
r1=r0*(1+2*Q(437,1000))/(4*(s+1)-1)
r2=r1/(2*(s+2)-1)
r6=r0/60480
W=Q(57,100)
# w<2 implies u>60 and for m even w>=2 anyway
assert Q(125,2)-2>60
assert 2*r0/factorial(60)<Q(1,10**75)
eps=Q(1,10**70)
split=W*r0+eps
transfer=W*r1+eps
assert exp_lb(Q(21,5),9)>62
K=Q(21,5)/Q(113,2)
triple=2*(K*r1+r6)+eps
move=K*r1+r2/Q(113,2)+r6+eps
values=[split,transfer,triple,move]
for value in values:
    print(-(-value*10**6//1))
targets=[Q(302,1000),Q(37,1000),Q(95,10000),Q(5,1000)]
assert all(x<y for x,y in zip(values,targets))
assert triple<(Q(9,1000) if '--red' in sys.argv else targets[2]), 'triple red gate'
out=dict(scope='Continuum tagged strip. Signed antichain scalar gates, nonnegative laws without a density cap. No claim for nested mixed coefficients.',
         **{k:rat(v) for k,v in dict(s=s,exp0=e0,exp1=e1,r0=r0,r1=r1,r2=r2,r6=r6,W=W,K=K,eps=eps,
         split=split,transfer=transfer,triple=triple,move=move,red=Q(9,1000)).items()},
         thresholds=list(map(rat,targets)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(path.read_text())==out
