"""Signed boundary cost for the three-length test. Uses r29_three_lengths.json."""
import json, sys
from pathlib import Path
from math import factorial
from fractions import Fraction as F
assert __debug__
base=Path(__file__).resolve()
data=json.loads(base.with_name("r29_three_lengths.json").read_text())
def read(k):return F(data[k]['num'],data[k]['den'])
def atan(n):
    v=sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(14))
    return v,v+F(1,29*n**29)
p=F(314159265358979,10**14)
q=p+F(1,10**14)
assert p<16*atan(5)[0]-4*atan(239)[1]<16*atan(5)[1]-4*atan(239)[0]<q
assert 28*(q/2)**3<110 and 2*q*q<20
# Integer evaluation of Taylor polynomial of order 24 at p*(1-2b)/4.
N=4096
B=p.denominator*8*N
L=factorial(23)
co=[(-1)**i*(L//factorial(2*i+1))*(1-3**(2*i+2))*B**(22-2*i) for i in range(12)]
def deriv(n):
    t=p.numerator*n
    h=0
    for v in reversed(co):h=h*t*t+v
    return p*t*h/(2*L*B**23)
# derivative in pi is bounded by 2+5*pi/4, Taylor sine remainder <=(3q/4)^25/25!
err=6*(q-p)+2*q*(3*q/4)**25/factorial(25)
assert err<F(1,10**12)
zero=deriv(2*N)
U=10**9
pos=neg=0
for i in range(1,2*N,2):
    x=F(i,4*N)
    value=(deriv(2*N-i)-zero)/(x*(1-x))
    pos+=max(0,value*U//1)
    neg+=max(0,-value*U//1)
pos=F(pos,2*N*U)
neg=F(neg,2*N*U)
mid=F(190,16*N)+F(1,2*U)+8*N*err
# Ordered simplex at a=0, including factor 1/2.
def sinc3(f):
    l,h=f*p/4,f*q/4
    assert 3*h*h<20
    lo=hi=0
    for j in range(14):
        r=sum(F(1,(2*i+1)*(2*t+1)*(2*(j-i-t)+1)) for i in range(j+1) for t in range(j-i+1))
        def term(x):return (2*x)**4*x**(2*j)*r/(12*factorial(2*j+2))
        if j%2:
            lo-=term(h)
            if j<13:hi-=term(l)
        else:
            lo+=term(l)
            hi+=term(h)
    return lo,hi
a,b=sinc3(1)
c,d=sinc3(3)
D=F(1,3750)
assert sum(F(33,4)**i/factorial(i) for i in range(22))>3750
e2=(20+F(2222,1000))*D/(2*(1-D))
assert -zero+err<F(2222,1000)
e3=D/2*(20*F(35,4)/(1-D)+20/(1-2*D)+41)
assert 20/(1-D)+20<41
e4=D/2*(2+6/(1-D)+3*q/4)*((3*q/2)**4+(q/2)**4)/24
pl,pu=F(2702,1000),F(278,100)
nl,nu=F(16184,1000),F(16314,1000)
assert pl<-zero+pos-(e2+e3+mid+err)<-zero+pos+(e2+e3+mid+err)<pu
assert nl<c-b+neg-(e3+e4+mid)<d-a+neg+(e3+e4+mid)<nu
ceiling=read("T")+read("margin")
assert ceiling==F(121772006,10**8)
T=F(121485,10**5)
loss=read("lo")+(3*pl+nl)*D-ceiling
assert loss>0
cut=D if '--red' in sys.argv else F(1,4000)
ref=read("hi")+(nu-pl)*cut
gain=ceiling-T-4*pu*cut
assert ref<T and gain>0, 'cutoff cannot retain both margins'
assert gain==F(9006,10**8)
doc={k:dict(num=v.numerator,den=v.denominator) for k,v in
     ((k,globals()[k]) for k in "pos neg mid e2 e3 e4 pl pu nl nu ceiling T cut ref gain D loss".split())}
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print("PASS",ref,gain,loss)
