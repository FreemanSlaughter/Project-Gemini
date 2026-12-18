"""Test the exact rational gates, and export the t=12 spectrum over Q(sqrt(2)) + Q(sqrt(2))/pi^2."""
from pathlib import Path
from math import comb
from fractions import Fraction as Q
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def sign(f):return 1 if f%8 in (1,7) else -1
def kernel(n,f):return comb(max(0,2*n+1-f),3)-4*comb(max(0,n+1-f),3)
def spectrum(t):
    n=6*t
    m=(n+3)//4
    assert 8*(m-1)+3<2*n and 4*m>=n
    D=kernel(n,0)
    assert 3*D==2*n**3+n and D-kernel(n,1)==n
    assert D+2*sum(kernel(n,f) for f in range(1,2*n))==n**4
    # Cleared pi^2: input is a+b sqrt(2); gather A=G(0), B=G(pi/4).
    p={}
    for f in range(1,2*n,2):
        z=Q(16*kernel(n,f),D*f*f)
        p[f]=(-z,sign(f)*z)
    a=sum(u for u,v in p.values())
    b=sum(v for u,v in p.values())
    c=sum(sign(f)*v for f,(u,v) in p.items())
    d=sum(sign(f)*u/2 for f,(u,v) in p.items())
    # Corrections are (e sqrt(2)*(1-B)-A)/2, e=1 or -1.
    weights={}
    for e,l in [(1,1),(-1,3)]:
        for j in range(1-m,m):
            f=abs(8*j+l)
            assert f not in weights and sign(f)==e and f<2*n
            weights[f]=Q(m-abs(j),m*m)
        assert sum(w for f,w in weights.items() if sign(f)==e)==1
    vals={}
    for f,(u,v) in p.items():
        w=weights.get(f,Q(0))
        e=sign(f)
        vals[f]=(e*w/2,u-w*(2*e*d+a)/2,v-w*(e*c+b)/2)
    for j in range(3):
        assert sum(x[j] for x in vals.values())==0
        assert sum(sign(f)*x[j] for f,x in vals.items())==int(j==0)
    return [dict(f=f,sqrt2=rat(h),inv_pi_sq=rat(u),sqrt2_inv_pi_sq=rat(v)) for f,(h,u,v) in vals.items()]
def margin(k):
    floor=1-Q(21,2*k*k)
    return dict(n_over_t=k,floor=rat(floor),square_gap=rat(floor**2-Q(1,2)))
assert Q(16*13,4)*Q(10,31)**2<Q(7,3)**2
assert Q(39)*Q(10,31)**2+Q(14,3)<Q(35,4)
assert 2*Q(3,5)*Q(35,4)/36==Q(7,24)
samples=spectrum(12)
for t in (3,9,126):assert len(spectrum(t))==6*t
green,red=margin(6),margin(5)
print('frequency count at t=12',len(samples),green,red)
assert red['square_gap']['num']<0
assert (red if '--red' in sys.argv else green)['square_gap']['num']>0,'gap two'
out=dict(scope='Rough Type I and offset between the two sign classes. 12t scalar bounds plus t=12 algebraic coefficients.',
         green=green,red=red,t=12,coefficients=samples)
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
