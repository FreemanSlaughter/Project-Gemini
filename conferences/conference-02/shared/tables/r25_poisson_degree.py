"""Exact bounds for Paper 05's fixed-point polynomial degree constant."""
from fractions import Fraction as Q
from math import factorial, floor, ceil
import json,sys

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def interval(pair):
    return [rat(Q(f(x*10**9),10**9)) for f,x in zip((floor,ceil),pair)]

def atan(q):
    a=[Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(13)]
    return sum(a[:-1]),sum(a)

a,b=atan(5)
c,d=atan(239)
pi0,pi1=Q(31415926,10**7),Q(31415927,10**7)
assert pi0 < 16*a-4*d < 16*b-4*c < pi1
A,B=pi0**2/11,pi1**2/11
assert pi1/22<Q(1,7)
def series(l,h,s=0):
    # cos(sqrt u) or sinc(sqrt u), l <= u <= h
    assert 0<=l<=h<=30
    def trunc(k,b):
        return sum((-(h if (i%2)==b else l))**i/factorial(2*i+s) for i in range(k+1))
    return trunc(15,1),trunc(16,0)

samples=[]
for j,v,w,cost in [(1,319,Q(6,5),7),(2,895,Q(1),11)]:
    W=series(4*A*j,4*B*j)
    S=series(A*j,B*j,1)
    C=series(A*(j-Q(1,4)),B*(j-Q(1,4)))
    H=(2*j*S[0]*C[0],2*j*S[1]*C[1])
    assert W[0]>-Q(v,1000) and S[0]>0 and C[0]>0 and H[1]<w
    loss=w/97*(Q(1,3-j)+Q(1,81))
    assert loss<Q(cost,1000)
    samples.append(dict(j=j,W=interval(W),two_j_H=interval(H),loss_upper=rat(loss)))
assert sum(Q(1,factorial(i)) for i in range(8))+Q(2,factorial(8))<Q(2719,1000)
margin=1-Q(319+7,1000)-Q(895+11,2000)-Q(219,1000)
assert margin==Q(1,500)
def trial(c):
    vals=[series(4*c*c*j,4*c*c*j) for j in range(9)]
    return tuple(sum(x[i]/factorial(j) for j,x in enumerate(vals))+(2*i-1)*Q(2,factorial(9)) for i in (0,1))
good=trial(Q(962,1000))
bad=trial(Q(961,1000))
assert good[1]<-Q(8,10000) and bad[0]>Q(12,10000)
if '--red' in sys.argv:
    assert bad[1]<0,"c=.961 has strictly positive cosine mean"
print(json.dumps(dict(tier="Pure rational inequalities",framework="Fixed-point polynomials only, no arithmetic necessity claim",
    samples=samples,poisson_lower_times_e=rat(margin),cosine_962_times_e=interval(good),red_cosine_961_times_e=interval(bad)),indent=2))
