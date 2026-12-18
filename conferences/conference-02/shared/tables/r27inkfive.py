"""Degree eight, unbalanced k=5. Exact simplex moments and positive-part bounds."""
from fractions import Fraction as Q
from math import factorial as fac,isqrt
from itertools import product
from pathlib import Path
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def moment(powers):
    s=0
    for pick in product(range(4),repeat=len(powers)):
        a=[0]*4
        for i,p in zip(pick,powers):a[i]+=p
        s+=fac(a[0])*fac(a[1])*fac(a[2])*fac(a[3])
    return Q(6*s,fac(3+sum(powers)))
# z=x/2+sum b_i U_i, U uniform [-1/2,1/2]. x=1-y, b_i=y Y_i.
# P=E g''''(z)/120, written in powers of y and symmetric moments of Y
terms=[((),[Q(-23,40)+Q(9,4)-Q(7,8),-1,Q(-3),Q(7,2),Q(-7,8)]),
       ((2,),[0,0,-1,Q(7,2),Q(-7,4)]),
       ((2,2),[0,0,0,0,Q(-7,24)]),
       ((4,),[0,0,0,0,Q(7,60)])]
# Independent finite difference at (3/5,1/10,1/10,1/10,1/10)
def g(z):return Q(31,16)*z**2-Q(23,8)*z**4+3*z**6-z**8
def test(x,b):
    score=sum((-1)**sum(bits)*g(Q(1,2)-sum(i*j for i,j in zip(bits,b))) for bits in product(range(2),repeat=4))
    from math import prod
    y=1-x
    approx=sum(sum(c*y**i for i,c in enumerate(a))*prod(sum((j/y)**p for j in b) for p in powers) for powers,a in terms)
    assert score==120*prod(b)*approx
test(Q(3,5),[Q(1,10)]*4)
test(Q(2,3),[Q(i,30) for i in (1,2,3,4)])
def poly(k):
    out=[Q(0)]*(1+4*k)
    for group in product(terms,repeat=k):
        v=[moment(sum((p for p,a in group),()))]
        for p,a in group:
            w=[Q(0)]*(len(v)+4)
            for i,c in enumerate(v):
                for j,d in enumerate(a):w[i+j]+=c*d
            v=w
        out=[x+y for x,y in zip(out,v)]
    return out
N=2048
polys=[poly(k) for k in range(3)]
def primitive(y):return [sum(c*y**(i+4)/(i+4) for i,c in enumerate(a)) for a in polys]
lo=hi=Q(0);old=primitive(0)
for j in range(1,N+1):
    y=Q(j,2*N);new=primitive(y)
    m,a,b=[v-u for u,v in zip(old,new)];old=new
    assert a*a<=m*b
    scale=10**24
    root=Q(isqrt((m*b*scale**2)//1)+1,scale)
    lo+=max(0,a)/(1-y+Q(1,2*N))
    hi+=(a+root)/(2*(1-y))
mult=Q(1 if '--red' in sys.argv else 5,6)
lo*=mult;hi*=mult
print(lo*10**9//1,hi*10**9//1+1)
assert hi-lo<Q(1,10000)
obj=dict(scope='unbalanced k=5 only, degree eight',bins=N,lower=rat(Q(lo*10**9//1,10**9)),upper=rat(Q(hi*10**9//1+1,10**9)),moments=[[rat(x) for x in p] for p in polys])
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(obj,indent=2)+'\n')
assert obj==json.loads(path.read_text())
