"""Rational enclosures for the odd-sample test in the endpoint cycle law."""
from fractions import Fraction as Q
from math import factorial, floor, ceil
from functools import cache
import sys, json

def rat(x):
    return {'num':x.numerator,'den':x.denominator}

def atan(n):
    terms=[Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(13)]
    return sum(terms[:-1]),sum(terms)

a,b=atan(5)
c,d=atan(239)
# Machin's formula
pi_min,pi_max=16*a-4*d,16*b-4*c
assert Q(3141592653589793,10**15)<pi_min<pi_max<Q(3141592653589794,10**15)
def enclose(l,h,den=10**12):
    return Q(floor(l*den),den),Q(ceil(h*den),den)

@cache
def H(k,j):
    # cosh(pi/sqrt(k)) or sinh(pi/sqrt(k))/(pi/sqrt(k)), j=0 or 1.
    lo,hi=enclose(pi_min**2/k,pi_max**2/k,10**16)
    assert 0 < lo <= hi < 10
    def partial(t):
        return sum(t**i/factorial(2*i+j) for i in range(18))
    return enclose(partial(lo),partial(hi)+2*hi**18/factorial(36+j))

def pair(bounds): return [rat(x) for x in bounds]

rows=[]
for D in range(1,6):
    h,Hh=H(2*D,0)
    s,S=H(2*D,1)
    E0,E1=H(D,0)
    u,U=H(D,1)
    cmax=max(0,(Hh-Q(5,3))/s)
    assert cmax<Q(2,D)
    assert (h>3 if D==1 else Q(5,2)<h and Hh<Q(23,9) if D==2 else
            Q(5,3)<h and Hh<2 if D in (3,4) else Hh<Q(5,3))
    rows.append(dict(D=D,cosh_b=pair((h,Hh)),cmax_upper=rat(enclose(0,cmax)[1])))
    for r in [3,4,8,9]:
        B=3-Q(4,r)
        c_lo=max(0,(h-B)/S)
        c_hi=max(0,(Hh-B)/s)
        low,high=enclose(2/(1+E1-c_lo*u),2/(1+E0-c_hi*U))
        assert 0<low<=high<1 and high-low<Q(1,10**9)
        rows[-1]['r'+str(r)]=dict(B=rat(B),gap=pair((low,high)))
if '--red' in sys.argv:
    assert H(4,0)[1] <= 3-Q(4,8), 'D=2, r=8: cosh(pi/2) exceeds 5/2'
print(json.dumps(dict(tier="Exact rational enclosures",framework="Sharp in the cycle relaxation for all rows. Arithmetic attainment proved here only for c=0.",
                     red="--red incorrectly extends the uncorrected D=2 curve to r=8",rows=rows),indent=2))
