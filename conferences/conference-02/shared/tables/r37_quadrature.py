"""Free intercept quadrature for pooled Fourier readings from the absolute half-difference counts in r37_D.json."""
from fractions import Fraction as Q
from pathlib import Path
import json
from math import sqrt

# Elements a+b*sqrt(3). Keep exact arithmetic for the quadrature signs.
class R:
    def __init__(self,a,b=0):
        self.a,self.b=Q(a),Q(b)
    def __add__(self,y):
        if not isinstance(y,R):y=R(y)
        return R(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return R(-self.a,-self.b)
    def __sub__(self,y):return self+-y
    def __rsub__(self,y):return y+-self
    def __mul__(self,y):
        if not isinstance(y,R):y=R(y)
        return R(self.a*y.a+3*self.b*y.b,self.a*y.b+self.b*y.a)
    __rmul__=__mul__
    def __truediv__(self,y):
        if not isinstance(y,R):y=R(y)
        return self*R(y.a,-y.b)*(1/(y.a*y.a-3*y.b*y.b))
    def pos(self):
        a,b=self.a,self.b
        if not b:return a>0
        if b>0:return a>=0 or 3*b*b>a*a
        return a>0 and a*a>3*b*b
    def __float__(self):return float(self.a)+sqrt(3)*float(self.b)

def cos(d):
    j=min(d%12,12-d%12)
    return [R(2),R(0,1),R(1),R(0),R(-1),R(0,-1),R(-2)][j]/2

def u(d):return (1-cos(d))/2
for tag,data in json.loads(Path(__file__).with_name('r37_D.json').read_text()).items():
    def avg(fn):
        return sum(Q(w,7363*sum(data[str(i)].values()))*sum(c*fn(int(d)) for d,c in data[str(i)].items())
                   for i,w in zip(range(6,10),[1287,1617,2002,2457]))
    A,B,C=[avg(lambda d:cos(j*d)) for j in [1,2,3]]
    print(tag,'cosines',*map(float,(A,B,C)))
    for knots in [[1,2],[0,3,4],[1,2,3,4],[0,1,2,4,5],[0,1,2,3,4,5],[0,1,2,3,4,5,6]]:
        for d in range(7):
            assert d in knots or sum(j>d for j in knots)%2==0
        val=R(0)
        for j in knots:
            def weight(d):
                r=R(1)
                for k in knots:
                    if k!=j:r=r*(u(d)-u(k))/(u(j)-u(k))
                return r
            mass=avg(weight)
            assert mass.pos()
            val+=mass*j*j
        print(knots,'best',float(val))
    easy=(131-151*A+23*B-3*C)/12
    assert (easy-Q('4.247')).pos()
    print('simple',float(easy),'folded',float(avg(lambda d:min(d%12,12-d%12)**2)))
