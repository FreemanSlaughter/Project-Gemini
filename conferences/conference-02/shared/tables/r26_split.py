"""R26 I2 014. Bound the variation required by a single divisor split.
--red raises the local allowance from 23 percent to 24 percent.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys,json
assert __debug__
def rat(q):return dict(num=q.numerator,den=q.denominator)
def up(n,d):return (n+d-1)//d
# CB24 halfwidth interval, with outward rounding at six digits.
base=json.loads(Path(__file__).resolve().with_name('cb24_halfwidth.json').read_text()) if Path(__file__).with_name('cb24_halfwidth.json').exists() else json.loads(Path('../../shared/tables/cb24_halfwidth.json').read_text())
a,b=base['interval']
assert 561458*base['scale']<=a*10**6<b*10**6<=561461*base['scale']
H=120000
S=10**14
assert H%30==0
# Dickman rho via decreasing right/left rectangles. Includes the
# rightmost rho itself in the lower bound, moved to the left.
lo=[S]*(H+1);hi=[S]*(H+1)
ls=(H-1)*S;hs=H*S
for i in range(H+1,16*H//5+1):
 lo.append(ls//(i-1));hi.append(up(hs,i))
 ls+=lo[i]-lo[i-H+1];hs+=hi[i]-hi[i-H]
assert 0<lo[-1]<=hi[-1]
# For s fixed, r runs from p to q. Average 2/15+2s/r on [p,q].
# Each cell length in r is affine. Use convex midpoint and trapezoid.
def pq(i):return max(125*H,30*i),min(126*H,30*(i+H))
def corners(i):
 p,q=pq(i);P,R=pq(i+1)
 size=q-p+R-P
 f=2*S//15+min((4*S*i)//(p+q),(4*S*(i+1))//(P+R))
 g=up(2*S,15)+max(up(S*i,p),up(S*(i+1),P))+max(up(S*i,q),up(S*(i+1),R))
 dl=H*lo[i+1-H]//(i+1)
 du=up(H*hi[i-H],i)
 return size,f*size,g*size,dl,du
cells=[corners(i) for i in range(19*H//6,21*H//5)]
assert sum(c[0] for c in cells)==2*H**2
err=Q(1,10**12)
assert Q(2,factorial(29))<err
target=Q(16738492,10**10)
def price(delta):
 den=2*H**2*10**6*S**2
 return (Q(561458*sum(f*min(x,delta) for _,f,g,x,y in cells),den),
         Q(561461*sum(g*min(y,delta) for _,f,g,x,y in cells),den))
L,U=price(S)
unit=10**11
def down(x):return (x*unit)//1
def over(x):return -down(-x)
normlo,normhi=528811,528840
rawlo,rawhi=34777,34779
def gate(lo,hi):
 v,w=over(lo+err),down(hi-err)
 assert v<target*unit<w
 return dict(upper_at_smaller=v,lower_at_larger=w)
ng=gate(U*normlo/10**6,L*normhi/10**6)
rg=gate(price(rawlo*S//(2*10**6))[1],price(rawhi*S//(2*10**6))[0])
# For a parent y>=Y, the unscaled sum on a simplex x>=Y+2
# is <= (1+1/Y)/(Y+2) by the first two intervals and propagation.
def local(Y,f):
 R=(1+1/Y)/(Y+2)
 assert Y>=2 and Y<=Q(125,15) and Q(7*125,15)-1-Q(126,15)>=Y+2
 return over(U*(f+(1-f)*2*R*10**6/561461)+err)
short=local(Q(25,3),Q(23,100))
six=local(Q(6),Q(1,60))
red=local(Q(25,3),Q(24,100))
assert max(short,six)<target*unit<red
data=dict(scope='R26 I2 independent strip incidence model. Pointwise oriented split gap and adjacent mean gap, cap four. No common law asserted.',mesh=H,scale=S,den=unit,target=rat(target),error=rat(err),full_lower=down(L),full_upper=over(U),norm_controls=[normlo,normhi],raw_controls=[rawlo,rawhi],control_den=10**6,norm=ng,raw=rg,short=short,six=six,red=red)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(p.read_text())==data
print(data)
if '--red' in sys.argv:assert red<target*unit,'24 percent fails this short-parent certificate'
