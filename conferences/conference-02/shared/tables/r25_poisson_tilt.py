"""Rational interval checks for the three speeds in Paper 05."""
from fractions import Fraction as Q
from math import factorial, floor, ceil
import json,sys

def rat(x):return dict(num=x.numerator,den=x.denominator)
class I:
    def __init__(self,x,y=None):
        if isinstance(x,I):self.l,self.h=x.l,x.h
        else:self.l,self.h=Q(x),Q(y if y is not None else x)
        assert self.l<=self.h
    def __add__(self,b):
        b=I(b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+-I(b)
    def __rsub__(self,b):return I(b)+-self
    def __mul__(self,b):
        b=I(b)
        v=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def inv(self):
        assert self.l>0
        return I(1/self.h,1/self.l)
    def __truediv__(self,b):return self*I(b).inv()
    def __rtruediv__(self,b):return self.inv()*b
    def rnd(self,n=10**12):return I(Q(floor(self.l*n),n),Q(ceil(self.h*n),n))
    def out(self):return [rat(self.rnd(10**8).l),rat(self.rnd(10**8).h)]
def series(x,name):
    x=I(x).rnd()
    assert 0<=x.l<=x.h<=4
    a=I(1)
    offset=1 if name=='sin' else 0
    step=-x if name=='decay' else -x*x
    z=I(0)
    for i in range(35):
        z+=a/factorial(i if name=='decay' else 2*i+offset)
        a*=step
    return ((z+I(-Q(4**35,factorial(35)),0))*(x if offset else 1)).rnd()
def C(x):return series(x,'cos')
def S(x):return series(x,'sin')
def E(x):return series(x,'decay')
def atan(d):
    s=sum(Q((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(12))
    return I(s,s+Q(1,25*d**25))
pi=(16*atan(5)-4*atan(239)).rnd()
s,v=Q(4,5),Q(3,5)
D,B=Q(824,1000),Q(702,1000)
for w,q,d in [(s,Q(192,1000),D),(v,Q(341,1000),B)]:
    assert w*w+q*q/(1-q*q)<d*d and (1-q)/(1+q)<d*d
sigma=Q(801,500)
T=pi/sigma
U=T/D
t=Q(17,10)
assert 1<t<T.l<T.h<U.l
h=E((s*s-v*v)*U*U)*(1+C(pi*B/D))
w=2*t/U*S(sigma*D*t)/pi/(1-t*t/(U*U))
f=1+C(sigma*D*t)+w*h
def shift(f):
    return (E((1-s*s)*t*t)*f-2*(1-s*s)*E(t*t))/(s*s)
g=shift(f)
R=S(sigma)/(t*S(sigma*t))*(T*T-t*t)/(T*T-1)
def net(g):return C(sigma)+(g-1-C(sigma*t))*R
margin=net(g)
red=net(shift(1+C(sigma*D*t)))
assert h.l>Q(21,1000) and f.l>Q(392,1000) and g.l>Q(154,1000)
assert R.l>0 and margin.l>Q(17,10000) and red.h<0
if '--red' in sys.argv:
    assert red.l>0,'dropping the inner tilt leaves a negative bound'
print(json.dumps(dict(tier="Exact rational enclosures",framework="Three-speed diagonal Poisson interpolation",
 sigma=rat(sigma),h=h.out(),weight=w.out(),f=f.out(),g=g.out(),R=R.out(),margin=margin.out(),red=red.out()),indent=2))
