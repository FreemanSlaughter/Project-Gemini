"""Exact finite width bounds and independent small coefficient checks.
No partition LP.  --red lowers the width by one in the sufficient test."""
from math import comb, isqrt
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
def allowed(h):
    # w-mass at h+1 with no even part smaller than h.
    return F(comb(h+1,(h+1)//2),2**(h+1))+F(1,h+1)
def lower(h):
    a=[F(1)]
    J=[i for i in range(1,h+2) if i%2 or i>=h]
    for k in range(1,h+2):
        a.append(sum(a[k-j] for j in J if j<=k)/k)
    assert a[-1]==allowed(h)
    return dict(h=h,residual=rat(a[-1]),lower=rat(2**(h-1)/a[-1]))
def upper(h):
    def mgf(q):
        # (1+4h/q)^q * exp(q) majorizes the weighted sum through size 2h
        j=((4*h+q-1)//q).bit_length()
        assert 1+F(4*h,q)<=2**j
        return q*(1+F(7*j,10))
    def bound(z):return mgf(4*(z+1))+mgf(z)+F(5*h,4*z)
    z=min(range(1,isqrt(h)+1),key=bound)
    p=z+1
    A=bound(z)
    t=1+(3*A/4+F(1,2))//1
    exponent=lambda d:3*A/2-1-2*d
    assert exponent(t)<-2<=exponent(t-1)
    if '--red' in sys.argv:
        assert exponent(t-1)<-2,'one fewer unit fails the sufficient exponent test'
    assert t<h and 2**t>=2*h+1
    return dict(h=h,z=z,p=p,A=rat(A),t=t,K=h+t,
                exponent=rat(exponent(t)),previous=rat(exponent(t-1)))
# 2/3 < log 2 < 2/3 + (2/3) sum_{k>=1} 3^(-2k)/3
assert F(2,3)+F(2,9)*F(1,8)<F(7,10)
doc=dict(tier='Exact checks of scalar bounds',framework='Odd-cycle moment repair. The red test concerns sufficiency only.',
         lower=[lower(h) for h in range(3,38,2)],upper=[upper(2**i-1) for i in (10,12,14,16,20,24)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print([(r['h'],r['p'],r['t'],r['K']) for r in doc['upper']])
