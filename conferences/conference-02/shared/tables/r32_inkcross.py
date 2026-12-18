"""Exact geometry, gain and cubic stencil for paired rectangles."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import sys,json
u=h=Q(1,100)
v=Q(2,100)
w=Q(7,10) if '--red' in sys.argv else Q(3,4)
out=[]
for b,s,x in product(*[[Q(n,1000),Q(n+1,1000)] for n in (341,161,50)]):
    d=1-s-2*b-u
    e=s-2*x-h
    assert e>=Q(49,1000)
    if d-2*v>=w*d:raise SystemExit('FAIL rate comparison')
    for B in (b,b+v):
        D=1-s-2*B-u
        assert D>e+u+h
        t=Q(0)
        for i,j in product(range(2),repeat=2):
            r=B+i*u; z=x+j*h; c=1-s-r; y=s-z
            assert Q(1,3)<r<Q(39,100) and Q(45,100)<c<Q(1,2)
            assert Q(1,2)-c<z<y<Q(1,2)-r
            t+=(-1)**(i+j)*(-12)*(c*r*s+(1-s+2*r)*z*y)
        p=(D,e,u,h)
        moment=sum(prod(sign)*abs(sum(a*b for a,b in zip(p,sign)))**3 for sign in product((-1,1),repeat=4))/16
        assert moment==6*e*u*h and t==-4*moment
        out.append([D,e,t,moment])
gain=24*u*h*Q(49,1000)*(1-w)*Q(1,1000)**3
assert gain>Q(29,10**15)
assert 16*Q(1,1000)/27<Q(1,45) and Q(72,25)+Q(8,256)<4
def rat(x):return dict(num=x.numerator,den=x.denominator)
data=dict(weight=rat(w),gain_lower=rat(gain),corners=[[rat(x) for x in row] for row in out])
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
if data!=json.loads(path.read_text()):raise SystemExit('mismatch')
print('PASS',len(out),gain)
