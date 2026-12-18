"""Signed pairs below half, cap o(n). Scalar proof in drafts/lacuna-threefill.md."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import factorial,prod
assert __debug__
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
# Alternating four consecutive values of a quadratic have weighted sum zero.
from math import comb
stencil=[(-1)**i*comb(3,i) for i in range(4)]
assert all(sum(x*i**j for i,x in enumerate(stencil))==0 for j in range(3))
assert sum(map(abs,stencil))-1==7
# P(1)-P(0) with m=floor(k/2): linear part plus (1-m) times quadratic coefficient.
# |P(m)-P(0)| <= 14, |P(2m)-2P(m)+P(0)|<=28.
assert 3*(14+28//2)==84
s=Q(19,6)
space=Q(125,2)-6
leave=s-(s+6)/3
assert leave==Q(1,9) and Q(21,5)+6<space
# |A| in parts < 60, |c|<=2 and |q|<=8, so |g|<=482.
assert Q(126,2)-s<60
gap=(s-3)/2
inside=(6-Q(21,5))/3
assert gap==Q(1,12) and inside==Q(3,5)
g=1+1+2+2
g3=1+2+3+2+3*2
assert g==6 and g3==14
mid=Q(1,4*5*6)
logbound=Q(21,5)
expfloor=sum(logbound**k/factorial(k) for k in range(10))
assert expfloor>62
ratio=s/(2*s-1)
tail=Q(1,prod(range(4,10)))
assert ratio==Q(19,32)
tiny=Q(1,10**80)
split=ratio*((g+(g3-g)*mid+2*logbound)/space+(482+8)*tail)+tiny
transfer=ratio*(8/(2*space*(s+1))+16*tail)+tiny
assert transfer<Q(11,1000)
assert split < (Q(156,1000) if '--red' in sys.argv else Q(157,1000)), 'split gate'
out=dict(scope='Signed cycle-count polynomial through pairs supported on total <=h, M=o(n). Continuum width fractions, scalar checks only.',
         stencil=stencil,flip=84,space=rat(space),leave=rat(leave),g=g,g3=g3,mid=rat(mid),gap=rat(gap),inside=rat(inside),expfloor=rat(expfloor),
         ratio=rat(ratio),tail=rat(tail),tiny=rat(tiny),split=rat(split),transfer=rat(transfer),
         green=rat(Q(157,1000)),red=rat(Q(156,1000)),transfer_gate=rat(Q(11,1000)))
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(dest.read_text())
print('split and transfer rounded up in millionths',-(-split*10**6//1),-(-transfer*10**6//1))
