"""Three-mode rough ninth. CB27 018 and R28 companion note."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,sys,runpy
base=Path(__file__).resolve()
root=base.parent
if not (root/'r27_rough9_3mode_verify.py').exists():root=root/'../../shared/tables'
v=runpy.run_path(str(root/'r27_rough9_3mode_verify.py'))
p,P=v['PI']
h=F(1,2)
assert 9*P**2<89
def curvature(r,t):
    a=F(r,7)
    x=a+t*(F(r,9)-a)
    y=a+t*(F(r+2,9)-a)
    lo=hi=0
    for j,c in [(1,-2),(3,9),(5,25)]:
        l,u=v['cos_iv'](max(0,h-y)*p*j/2,(h-x)*P*j/2)
        lo+=min(c*l,c*u)
        hi+=max(c*l,c*u)
    lo=min(lo*p*p,lo*P*P)/4
    hi=max(hi*p*p,hi*P*P)/4
    if y>=h: lo,hi=min(lo,-89),max(hi,89)
    return hi if r==2 else -lo
n=32
co=[]
for r in (1,2,3):
    # Taylor integral on each slab uses the widest interval at its right endpoint
    z=sum(F(2*(n-i)+1,2*n*n)*curvature(r,F(i,n)) for i in range(1,n+1))
    co.append(-((-z*100)//1)/F(100))
A=sum(x*comb(5,i) for i,x in enumerate(co))
q=[F(0),F(0)]
for r in range(4):
    a=F(r,7)
    w=[(-1)**r*comb(7,r)*u for u in v['g_iv'](a,a,[2,-1,-1])]
    q[0]+=min(w)
    q[1]+=max(w)
H=F(9,7)**7
weights=[F(2**i*comb(7,i),1) for i in range(8)]
from math import factorial
w=[b*factorial(6)/factorial(6+i) for i,b in enumerate(weights)]
D=sum(w)
UD=sum(b*F(14+4*i,(7+i)*(8+i)) for i,b in enumerate(w))
L=(3+H-D)/(3*H)
UL=((3+H)/4-UD)/(3*H)
Z=F(4,81)*(UL-L/7)
assert A<0 and q[1]+A*F(4,81)*F(6,7)>0
cp=(q[1]*L+A*Z)/6300
e=(q[0]/D-8*89*Z)/6300
print(co,A,cp*10**9//1,e*10**9//1)
assert q[0]>0 and e>0 and cp<(F(2,10000) if '--red' in sys.argv else F(32,100000))
d={k:dict(num=x.numerator,den=x.denominator) for k,x in dict(r1=co[0],r2=co[1],r3=co[2],A=A,D=D,UD=UD,qlo=q[0],qhi=q[1],cp=cp,e=e).items()}
out=base.with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(d,indent=2)+'\n')
assert json.loads(out.read_text())==d
