"""Exact finite row-space and cap checks for additive laws. No optimisation.
The continuum packing argument is on paper (R19 I2 028)."""
import sys,json
from functools import lru_cache
from math import prod,factorial
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
@lru_cache(None)
def parts(n,j=1):
    if n==0:return ((),)
    return tuple((i,)+p for i in range(j,n+1) for p in parts(n-i,i))
def run(h):
    n=2*h+1
    # columns p_i, r_i; last coordinate stands for 1
    unit=sp.eye(2*n+1)
    e=unit.row(2*n)
    z=sp.zeros(1,2*n+1)
    p=lambda i:unit.row(i-1)
    r=lambda i:unit.row(n+i-1)
    def a(L):return sum((i*(p(i)+(-1)**len(L)*r(i)) for i in L),z)
    eqs=[a((n,))]
    for b in range(h):
        for B in parts(b):
            eqs.append(sum((i*p(i) for i in B),z)+sum((p(i) for i in range(1,n-b+1)),z)
                -(-1)**len(B)*(r(n-b)-r(n-b-1))-e)
    A=sp.Matrix.vstack(*eqs)
    R,piv=A.rref()
    def reduced(row):
        return row-sum((row[j]*R.row(i) for i,j in enumerate(piv) if row[j]),z)
    P=n*p(1)
    Y=lambda i:i*(p(i)-r(i))
    d=lambda i:i*(p(i)-p(1))
    pair=lambda i:a((i,n-i))
    for i in [*range(1,h),*range(h+3,n-1)]:
        assert reduced(p(i)-p(1))==z
    for i in range(h+1,n-1):assert reduced(r(i)-p(1))==z
    for i in range(1,h-1):assert reduced(pair(i)-2*P+Y(i))==z
    assert reduced(P+sum((d(i)/i for i in range(h,h+3)),z)-e)==z
    # Express the central loss as an exact nonnegative linear combination.
    def fill(i):
        t=n-i
        J=[2]*(1-t%2)+[1]*(t-2*(1-t%2))
        assert len(J)%2 and sum(J)==t
        return a([i]+J)+sum((Y(j) for j in J),z)
    assert reduced(a((1,1,n-2))-2*Y(1))==z
    assert reduced(a((2,2,n-4))-2*Y(2))==z
    assert reduced(fill(h)-pair(h)+d(h+1))==z
    assert reduced(fill(h-1)-pair(h-1)+d(h+2))==z
    lhs=(1-sp.Rational(1,h))*P+a((1,h,h))/(4*h)+pair(h)/(h+1)+pair(h-1)/(h+2)-e
    rhs=Y(1)/(4*h)+fill(h)*(sp.Rational(1,h+1)-sp.Rational(1,2*h))+fill(h-1)/(h+2)
    assert reduced(lhs-rhs)==z
    ramp=lambda L:1+(-1)**len(L)*(1-F(2*sum(i for i in L if i<=h),n))
    pad=lambda L:h*L.count(h)*(1-(-1)**len(L))
    vals=[]
    for f in [ramp,pad]:
        peak=max(map(f,parts(n)))
        price=sum(F(f((i,n-i)),n-i) for i in range(1,h+1))
        vals.append(dict(peak=rat(peak),price=rat(price)))
    assert vals[0]==dict(peak=rat(2),price=rat(F(2*h,n)))
    assert vals[1]==dict(peak=rat(4*h),price=rat(0))
    N=n-5
    coeff=(1-F(2,N-1))*F(h-2,h+4)
    assert 0<coeff<1-F(1,h)
    if '--red' in sys.argv:assert pad((1,h,h))<=4*h-1,'4h-1 excludes the zero-price endpoint'
    return dict(h=h,n=n,rows=A.rows,rank=len(piv),coeff=rat(coeff),witnesses=vals)
doc=dict(tier='Exact finite linear identities',framework='Odd n, prefix total < h, additive coefficients by length parity. Price = V log(2).',rows=[run(h) for h in (6,7,8,10,12,15)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print([(r['n'],r['rows'],r['rank']) for r in doc['rows']])
