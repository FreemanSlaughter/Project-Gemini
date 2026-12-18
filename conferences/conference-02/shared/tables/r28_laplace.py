"""Integer/Fraction replay for the all-odd high frequency tail. See r28_laplace.md."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
P=F(314159,100000)
Q=F(314160,100000)
def atan(x):
    a=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(16))
    return a,a+F(1,33*x**33)
a,b=atan(5)
d,e=atan(239)
assert P<16*a-4*e<16*b-4*d<Q
def logup(x,n=24):
    t=(x-1)/(x+1)
    assert 0<=t<1
    return 2*sum(t**j/j for j in range(1,2*n,2))+2*t**(2*n+1)/((2*n+1)*(1-t*t))
def expup(x,n=24):
    assert 0<=x<n+2
    return sum(x**j/factorial(j) for j in range(n+1))+x**(n+1)/factorial(n+1)/(1-x/(n+2))
N=64
L=logup(2*Q)+sum(logup(F(i+1,i),8)/(2*i+1) for i in range(1,N+1))+F(1,2*N)
assert 4/P<F(1274,1000)
assert 4/P*(L+F(1,60**2)/(8*P**2))<F(2951,1000)
assert expup(F(2951,1000))<F(96,5)
assert F(4,15)/P<F(1,10)
assert F(1,2)+F(21,10)+F(1,10)<3 and expup(F(3))<21
assert 21+F(9022,8*(16*76**2-49))<F(421,20)
def power_up(x,d):
    lo,hi=0,10**10
    n,m=d.numerator,d.denominator
    y=x**n
    while hi>lo+1:
        t=(hi+lo)//2
        if t**m*y.denominator<10**(10*m)*y.numerator:lo=t
        else:hi=t
    z=F(hi,10**10)
    assert z**m>=y
    return z
def bound(U):
    s=F(5,4*U)
    assert s<F(1,60)
    x=power_up(s,F(363,500))
    y=power_up(s,F(19,10))
    B=F(421,80)/P*(F(96,5)*x*(F(500,363)+F(36,25))+21*y*(F(10,19)+F(36,25)))
    print(U,-((-B*10**8)//1),'in 1e-8')
    return dict(x=rat(x),y=rat(y),B=rat(B)),B
doc={}
for U in [76,100,150,200,300,500,1000,1500,1800,2000,2400,3000,4000,5000,6000,8000,10000,12000]:
    doc[str(U)],B=bound(U)
    if U==6000:
        assert B<F(193,1000)
        if '--red' in sys.argv:assert B<F(192,1000),'pooled U6000 bound misses .192'
    if U==2000:assert B<F(428,1000)
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
