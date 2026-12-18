"""Exact finite checks of the fixed-point tests in the endpoint cycle law."""
import json, sys
from math import factorial
from fractions import Fraction as Q

def rat(x):
    return {'num':x.numerator,'den':x.denominator}

def T(d,n):
    x=1-Q(2*n,d*d)
    a,b=1,x
    for i in range(d):
        a,b=b,2*x*b-a
    return a

def alt(k):
    return sum(Q((-1)**j,factorial(j)) for j in range(k+1))

def cos_hi(n):
    return sum(Q((-4*n)**j,factorial(2*j)) for j in range(7))

upper=[Q(-41,100),Q(-94,100),Q(-85,100),Q(-32,100)]
angles=[]
for n,c in enumerate(upper,1):
    assert max(T(3,n),cos_hi(n))<c
    angles.append(dict(n=n,T3=rat(T(3,n)),cos_upper=rat(cos_hi(n)),bound=rat(c)))
assert alt(5)>Q(366,1000) and alt(8)<Q(368,1000)
bound=Q(368,1000)+Q(366,1000)*sum(c/factorial(j) for j,c in enumerate(upper,1))+Q(1,120)
assert bound<0
data=[]
for r in range(3,26):
    d=2
    while d*d<r:d+=1
    ex=total=0
    for n in range(r+1):
        p=alt(r-n)/factorial(n)
        z=T(d,n)
        assert abs(z)<=1
        ex+=p*z
        C=(Q(n*(n+r-4),r*(r-2))-1)/3
        A=C+Q(2,3)-Q(2*n,r)
        assert Q(-1,3)<=C<=Q(1,3) and -1<=A<=1
        total+=p*(A+C)
    assert total+Q(4,3*r)==0
    assert ex<=0
    data.append(dict(r=r,d=d,mean=rat(ex)))
if '--red' in sys.argv:
    assert abs(T(3,10))<=1,'r=10, d=3 loses the identity permutation'
print(json.dumps(dict(tier="Exact rational bounds and finite examples",framework="Endpoint, visible signed selections strictly below beta",
    angles=angles,mean_upper_d_ge_3=rat(bound),examples=data,red=rat(T(3,10))),indent=2))
