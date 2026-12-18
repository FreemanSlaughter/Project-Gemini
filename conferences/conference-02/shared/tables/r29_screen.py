"""Signed Laplace majorant for the two-mode tail. See r29_screen.md."""
from fractions import Fraction as F
from math import factorial as fac
from pathlib import Path
import json, sys
assert __debug__
base=Path(__file__).resolve()
def read(k):
    p=base.with_name('r29_'+k+'.json')
    if not p.exists(): p=base.parents[3]/'shared'/'tables'/p.name
    return json.loads(p.read_text())
def get(d,k):return F(d[k]['num'],d[k]['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(x,s=10**8):return F(-((-x*s)//1),s)
A=[700,151039,-2691836,20138745,-66218037,80000000,30539077,-80000000,-80000000,52404799,80000000,80000000,-45309520,-80000000,-80000000,6472242,80000000,80000000,-75492054]
D=10000
def verify():
    H,S=10000,10**24
    h=F(1,2*H)
    e=sum((-h)**j/fac(j) for j in range(8))*S//1
    assert h**8*S<fac(8)
    z=S
    slack=D*S
    for i in range(25*H+1):
        v=0
        for a in reversed(A): v=a*S+v*z//S
        if i<=H:
            slack=min(slack,v+sum(D*S*i**j//(H**j*fac(j+2)) for j in range(7)))
        if i>=H:
            slack=min(slack,v-D*S*H*(H+i)//(i*i)-1)
        z=z*e//S
    err=F(75*H*sum(j*abs(a) for j,a in enumerate(A)),D*S)
    L=8+F(sum(j*j*abs(a) for j,a in enumerate(A)),4*D)
    margin=F(slack,D*S)-err-L/(8*H**2)
    print('interpolation margin in 1e-8 units',margin*10**8//1)
    assert margin>0
    assert A[1]>0 and F(A[0],D)-F(sum(map(abs,A[2:])),D)*F(10,27)**25>F(26,625)
    return margin
def atan(n):
    a=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(16))
    return a,a+F(1,33*n**33)
a,b=atan(5)
c,d=atan(239)
p=F(3141592653589793238,10**18)
q=p+F(1,10**18)
assert p<16*a-4*d<16*b-4*c<q
al,ah=4/q,4/p
assert 1<al<ah<2 and ah/(8*p*p)*(50+F(1,3600))<1
def logs(x):
    if x>2:
        a,b=logs(x/2)
        c,d=logs(F(2))
        return a+c,b+d
    t=(x-1)/(x+1)
    assert 0<=t<=F(1,3)
    v=2*sum(t**j/j for j in range(1,39,2))
    return v,v+2*t**39/(39*(1-t*t))
def power(x,lo,hi):
    l,h=logs(x)
    b=-up(-l*lo,10**15)
    c=up(h*hi,10**15)
    assert 0<=b<=c<=6
    def poly(t,n):return sum((-t)**j/fac(j) for j in range(n+1))
    return -up(-poly(c,61),10**14),up(poly(b,60),10**14)
# Bound the common leading constant before applying the signed estimate.
logC=ah*(logs(2*q)[1]+sum(logs(F(j+1,j))[1]/(2*j+1) for j in range(1,65))+F(1,128))
r=F(2951,1000)
assert logC<r and sum(r**j/fac(j) for j in range(25))+r**25/fac(25)/(1-r/26)<F(96,5)
U=3000
margin=verify()
T=(1+F(1,50*U**2))/(2-ah)
loss=F(0)
for j,a in enumerate(A):
    l=1+F(j,2)
    assert l/U<=F(1,60)
    lo,hi=power(l,al,ah)
    if a>0:T+=F(a,D)*hi*(1+(l/U)**2/50)
    else:
        T+=F(a,D)*lo
        loss-=F(a,D)*l/(2*U**3)
assert T>0
factor=F(1001,1000)/(4*F(14142,10000))*(1+F(1,4*U))**3
assert F(14142,10000)**2<2
far=up(factor*(F(48,5)*power(F(U),2-ah,2-al)[1]*T+loss))
tail,prev=read('three_split'),read('three_lengths')
old=get(tail,'far')
assert tail['U']==U and old==F(84257,5000000)
B=get(prev,'B')-old+far
ceiling=get(prev,'E')-4*get(prev,'C5')-get(prev,'six')-2*(B+get(prev,'S'))-get(prev,'even')
assert ceiling==get(prev,'ceiling')+2*(old-far)
print('1e-8 units far, B, ceiling',*(x*10**8//1 for x in (far,B,ceiling)))
assert far<F(14,1000) and ceiling>F(1223,1000)
assert far<F(1,100) and ceiling-F(123,100)==F(142416,10**8)
delta=F(1,2600)
target=F(1225,1000)
ref=get(prev,'hi')+35*delta
gain=ceiling-target-F(82,5)*delta
assert ref<target and gain>F(116,10**6)
if '--red-cut' in sys.argv:assert get(prev,'hi')+F(35,2500)<target,'1/2500 loses reference comparison'
if '--red' in sys.argv:assert ceiling>F(124,100),'1.24 exhausts this budget'
doc=dict(A=A,D=D,U=U,**{k:rat(globals()[k]) for k in ('margin','T','loss','far','old','B','ceiling','delta','target','ref','gain')})
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS')
