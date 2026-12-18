"""R26 I2. Transfer interpolation and singleton endpoint. --red rounds rows independently."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(a,b):return -(-a//b)
def read(file):
 p=Path(__file__).with_name(file)
 return json.loads((p if p.exists() else Path('../../shared/tables')/file).read_text())
def q(x):return Q(x['num'],x['den'])
def row(r):
 f,g=q(r['f']),q(r['g'])
 h=(1-f)/g
 k=h//1
 w=g*k*(1-(h-k))
 b=g*(k+1)*(h-k)
 assert f+w+b==1 and w/k+b/(k+1)==g and w>=0 and b>=0
 return dict(f=rat(f),g=rat(g),k=k,w=rat(w),b=rat(b))
rows=[row(r) for r in read('r26_reroute.json')['rows']]
assert rows[1]['k']==3 and q(rows[1]['w'])==Q(3,20) and q(rows[1]['b'])==Q(2,5)
maxlen=(Q(7*126,15))//1
D=sum(2*(j-1) for j in range(1,maxlen+1))
assert D==3306
sp=read('r26_split.json')
unit=10**11
assert sp['den']==unit
L,U=Q(sp['full_lower'],unit),Q(sp['full_upper'],unit)
target,err=q(sp['target']),q(sp['error'])
H=120000
S=10**14
lo=[S]*(H+1);hi=lo.copy()
ls=(H-1)*S;hs=H*S
for i in range(H+1,16*H//5+1):
 lo.append(ls//(i-1));hi.append(up(hs,i))
 ls+=lo[i]-lo[i-H+1];hs+=hi[i]-hi[i-H]
def pq(i):return max(125*H,30*i),min(126*H,30*(i+1+H))
# r in [p/H, q/H] and s in [i/H,(i+1)/H]. Integrate in r by
# midpoint below and trapezoid above for a decreasing convex integrand.
def ratio(r,s):
 # r,s measured in half mesh units
 return 8*H*(2*H+s)*S,r*(r-4*H-2*s)
def upper(r,i):return up(*ratio(2*r,2*i))
ll=hh=area=0
for i in range(19*H//6,21*H//5):
 p,q0=pq(i)
 size=min(126*H,30*(i+H))-p+q0-max(125*H,30*(i+1))
 area+=size
 # actual midpoint <= (right p + right q)/2
 a,b=ratio(max(125*H,30*(i+1))+q0,2*i)
 mid=a//b
 # actual endpoint values bounded above at left p and left q
 trap=up(upper(p,i+1)+upper(min(126*H,30*(i+H)),i+1),2)
 assert 0<mid<=trap
 ll+=size*mid*(H*lo[i+1-H]//(i+1))
 hh+=size*trap*up(H*hi[i-H],i)
assert area==2*H**2
den=H**2*S**2
slo=ll*unit//den
shi=up(hh*unit,den)
assert 0<slo<shi<L*unit
def gate(k):
 f=Q(k,10**6)
 top=f*U+(1-f)*Q(shi,unit)+err
 bot=f*L+(1-f)*Q(slo,unit)-err
 return dict(f=rat(f),lower=bot*unit//1,upper=-((-top*unit)//1))
left=((target-err-Q(shi,unit))*10**6/(U-Q(shi,unit)))//1-1
right=((target+err-Q(slo,unit))*10**6/(L-Q(slo,unit)))//1+1
x,y=gate(left),gate(right)
assert x['upper']<target*unit<y['lower']
# Heights X=3/2,Y=1/2 at budget 1. Opposite shifts break feasibility.
def rnd(t,u):return (t+u)//1
a,b=Q(3,2),Q(1,2)
red=rnd(a,Q(3,4))-rnd(b,Q(1,4))
assert red==2 and a-b==1
doc=dict(scope='Independent incidence rows only. Unlimited two-part transfers at g=0 for singleton endpoint.',rows=rows,maxlen=maxlen,D=D,H=H,S=S,unit=unit,single_lower=slo,single_upper=shi,full_lower=rat(L),full_upper=rat(U),error=rat(err),target=rat(target),excluded=x,attained=y,independent_rounding_gap=red)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print(doc)
if '--red' in sys.argv:assert red<=1,'independent rounding violates the transfer constraint'
