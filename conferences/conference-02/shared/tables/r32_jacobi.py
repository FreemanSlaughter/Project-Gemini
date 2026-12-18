"""Exact tests of polynomial identities, moments and budgets in r32_jacobi.md."""
from math import comb, factorial
from fractions import Fraction as F
from pathlib import Path
import json, sys

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def fall(x,m):
    y=F(1)
    for j in range(m):
        y*=x-j
    return y

def polynomial(p,n):
    # Leibniz expansion of the Rodrigues expression after dividing by the weight.
    y=[F(0)]*(p+1)
    a=F(2*p-1,2)
    b=F(2*p+2*n+1,2)
    for j in range(p+1):
        v=(-1)**j*comb(p,j)*fall(a,p-j)*fall(b,j)/fall(a,p)
        for l in range(p-j+1):
            y[j+l]+=v*(-1)**l*comb(p-j,l)
    assert y[0]==1
    for j in range(p):
        assert (2*j+2)*(2*j+1)*y[j+1]+4*(p-j)*(p+j+n+1)*y[j]==0
    return y

def integral(y,n,d):
    # Power d. For even d divide the integral by pi.
    k=d//2
    if d%2:
        x=F(k+1)
        v=F(factorial(k),2)/fall(k+n+F(3,2),k+1)
    else:
        x=k+F(1,2)
        v=F(factorial(2*k)*factorial(2*n+2),
            2*4**(k+n+1)*factorial(k)*factorial(n+1)*factorial(k+n+1))
    total=F(0)
    for val in y:
        total+=v*val
        v*=x/(x+n+F(3,2))
        x+=1
    return total

def run(red):
    n=64
    rows=[]
    for p in (n,n+1,2*n):
        y=polynomial(p,n)
        cubic=integral(y,n,3)
        assert cubic==F(3,2*(2*p-1)*(2*p-3))/((p+n+F(3,2))*(p+n+F(5,2)))
        assert cubic>F(3,512*n**4)
        k=p-1
        leak=integral(y,n,2*k)
        assert leak==0
        full=integral(y,n,2*p)
        assert (-1)**p*full>0
        if red and p==n:
            wrong=integral(polynomial(n-1,n),n,2*k)
            if wrong:raise SystemExit('FAIL degree 126, nonzero integral divided by pi = '+str(wrong))
        vals=[]
        for i in range(p,p+3):
            vote=comb(2*i+n,i-p)-comb(2*i+n,i-p-1) if i>p else 1
            r=F(factorial(i)*factorial(2*i),4**i*factorial(i)*factorial(2*i+n))
            t=F(factorial(2*(p+n+1))*factorial(p)*4**p,
                2*4**(p+n+1)*factorial(p+n+1)*factorial(2*p)*(2*p+n+1))
            val=integral(y,n,2*i)
            assert (-1)**p*val==r*t*vote
            vals.append(dict(k=i,ballot=vote,scaled=rat(val)))
        rows.append(dict(p=p,cubic=rat(cubic),last_zero=2*k,tests=vals))
    c=F(9,1024)
    assert F(11,8)*512*F(3,4)**32<1
    assert F(65,64)**3*F(3,4)<1
    assert 1+F(11,7)*6*n<11*n
    assert F(3,16*512*256**4)*F(1,8)*F(3,512)==F(9,2**57)
    assert 48*3*(8*c)**(2*n)<1 and 48<n*n and (3*c/2)**2*3<F(1,8)
    assert c<F(1,8) and 96<2**24
    return dict(tier='Elementary identities and rational arithmetic',
        framework='Full marks with paired rectangles of r32_lastlog, no arithmetic transfer',
        n=n,samples=rows,c=rat(c),prefactor=rat(F(9,2**57)),
        outer_bound=rat(F(11,8)*512*F(3,4)**32))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    obj=run('--red' in sys.argv)
    f=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(obj,indent=2)+'\n')
    assert json.loads(f.read_text())==obj
    print('PASS')
