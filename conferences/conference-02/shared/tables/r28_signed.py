"""Rational Mellin coefficients, four-mode full simplex. See r28_c5.md."""
from fractions import Fraction as F
from math import factorial,isqrt
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def atan(x):
    a=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(32))
    return a,a+F(1,65*x**65)
a,b=atan(5)
d,e=atan(239)
scale=10**25
p=F(int((16*a-4*e)*scale),scale)
q=p+F(1,scale)
assert p<16*a-4*e<16*b-4*d<q<F(22,7)
s=F(isqrt(2*scale**2),scale)
t=s+F(1,scale)
c=[19,-21,4,-2]
K,N=36,80
cos=[1,1,-1,-1,-1,-1,1,1]
def mul(x,y):
    z=[a*b for a in x for b in y]
    return min(z),max(z)
def coeff(j):
    a=F(sum(co*(2*i+1)**j*cos[(2*i+1-2*j)%8] for i,co in enumerate(c)),2**(j+1)*factorial(j))
    return mul((s*p**j,t*q**j),(a,a))
def charge(m):
    # m=1,2 for k=3,5. Polynomial in pi^2 and log t.
    z=F((-1)**m,factorial(2*m+1))
    lo,hi=mul(coeff(0),mul((z,z),(p**(2*m),q**(2*m))))
    norm=0
    for j in range(1,K+1):
        h1=h2=h3=u=v=F()
        for n in range(N):
            w=F(1,j+n)
            h1+=w
            h2+=w*w
            h3+=w*w*w
            u+=w*h1/2**(j+n)
            v+=w*(h1**3+3*h1*h2+2*h3)/2**(j+n)
        l,r=coeff(j)
        norm+=max(abs(l),abs(r))
        term=(-u,-u) if m==1 else ((p*p*u-v)/6,(q*q*u-v)/6)
        low,up=mul((l,r),term)
        lo+=low
        hi+=up
    # Taylor remainder / t <= U. For fixed j the omitted n terms use
    # sum (n+1)^3 2^(-n), since beta log^3 <= 6(n+1)^3/(j+n).
    U=sum(abs(co)*(F(11,7)*(2*i+1))**(K+1) for i,co in enumerate(c))/(2**K*factorial(K+1))
    assert F(N+2,N+1)**3/2<F(2,3)
    err=3*U+9*norm*(N+1)**3/2**N
    return (lo-err)*10**8//1,-((-(hi+err)*10**8)//1)
ans={}
for m in [1,2]:
    l,h=charge(m)
    ans[str(2*m+1)]=[rat(F(v,10**8)) for v in (l,h)]
    print('signed',2*m+1,l,h,'in units 1e-8')
    if m==2:
        assert l>=-337049000
        if '--red' in sys.argv:assert h>=-337048000,'signed fifth strictly below -3.37048'
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(ans,indent=1)+'\n')
assert ans==json.loads(path.read_text())
