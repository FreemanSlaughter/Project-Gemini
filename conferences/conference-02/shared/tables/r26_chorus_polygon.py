"""R26. Two-sided well-factorable split with Maynard I Theorem 1.1, fixed shift. Uses r26_chorus_reference.json."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,sys
assert __debug__
H=35000
S=10**20
def up(n,d):return (n+d-1)//d
def buchstab():
    # Twice H*S times the integral-equation numerator. Grid chord error <= 3/(8H^2).
    e=up(3*S,8*H**2)
    L=U=2*H*S
    lo=[];hi=[]
    for i in range(H,12*H+1):
        if i>2*H:
            j=i-2*H
            L+=lo[j-1]+lo[j]-2*e
            U+=hi[j-1]+hi[j]+2*e
        lo.append(L//(2*i));hi.append(up(U,2*i))
    return Q(min(lo[-H-1:])-e,S),Q(max(hi[-H-1:])+e,S)
L,U=buchstab()
# rho endpoints from x*rho(x)=integral(x-1,x) of rho. Convex on each mesh cell.
# r''<=2 on open cells. Trapezoidal overprice <= 1/(4H^2) per unit.
def dickman():
    e=up(S,2*H)
    hi=[S]*(H+1);lo=hi[:]
    a=b=H*S
    for i in range(H+1,16*H+1):
        j=i-H
        lo.append(max(0,(2*a-lo[j]-e)//(2*i-1)))
        hi.append(up(2*b-hi[j],2*i-1))
        a+=lo[i]-lo[j];b+=hi[i]-hi[j]
        assert lo[i]<=hi[i]
    return lo,hi
lo,hi=dickman()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ref(k):
    t=json.loads(Path(__file__).with_name('r26_chorus_reference.json').read_text())['rationals'][k]
    return Q(t['num'],t['den'])
P,N=ref('positive'),ref('negative')
lim=Q(14,100)-P-3*N
# Limiting level. In applications use B-eps, eps>0 then eps -> 0.
A=Q(1,21);B=Q(10,21)
assert A+2*B==1 and 12*A+7*B==Q(82,21)<4 and 20*A+19*B==10
assert Q(7,15)<B and (A+2*B)+(20*A+19*B)==21*(A+B)==11
level=A+B
delta=level-Q(1,2)
assert level-Q(7,15)==Q(2,35) and Q(1,15)-delta==Q(3,70)
if '--red-level' in sys.argv:assert 21*Q(524,1000)<=11,'exceeds two-factor polygon'
assert Q(561459482,10**9)<L<=U<Q(561459485,10**9)
def price(t):
 a=t*(Q(1,30)+delta)
 c=t*(Q(1,15)-delta)-1
 assert t*(level-Q(1,15))-16>15
 assert Q(2,factorial(14))<Q(1,10**10)
 i=int(a*H)
 assert a*H==i and a+c==Q(t,10)-1
 def area(f):return Q(2*sum(f[i:])-f[i]-f[-1],2*H*S)
 err=t*Q(1,10**10)*Q(hi[i],S)
 lower=2*L*((a+c)*Q(lo[i],S)-(16+c)*Q(hi[-1],S)+area(lo)-Q(16-a,4*H**2))-err
 upper=2*U*((a+c)*Q(hi[i],S)+area(hi))+err
 tail=(t*level-16)*2*t*Q(hi[15*H],S)/16
 return lower,upper+tail,tail
rows={}
for i in (68000,68909,68910,69000,70000,126000):
 t=Q(i,1000)
 x,y,z=price(t)
 print(t,float(x),float(y),float(lim-y))
 rows[str(i)]={k:rat(v) for k,v in dict(lower=x,upper=y,tail=z,margin=lim-y).items()}
assert price(Q(68909,1000))[0]>lim>price(Q(6891,100))[1]
assert price(69)[1]<Q(3993,100000) and price(126)[1]<Q(613,10**8)
if '--red' in sys.argv:assert price(Q(68909,1000))[1]<lim,'68.909 fails'
doc=dict(scope='Maynard I Thm 1.1 and Lichtman Thm 2.10, 11/21 from below. Row keys are t in thousandths. Signed C_t lower bound remains open.',mesh=H,scale=S,level=rat(level),A=rat(A),B=rat(B),allowance=rat(lim),rows=rows)
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(dest.read_text())
