"""One-sided Chebyshev cardinal test. See r27_cardinal.md."""
import sys,json
from fractions import Fraction as Q
from math import factorial as fac,prod
from pathlib import Path
assert __debug__
def frac(q):return dict(num=q.numerator,den=q.denominator)
A=Q(1159,500)
lo,hi=Q(5719,1000),Q(5720,1000)
e=Q(19,1000) if '--red' not in sys.argv else 0
D=Q(5001,5000)
assert lo<Q(31415,10000)**2*A/4<Q(31416,10000)**2*A/4<hi
assert 2*Q(19**16,fac(32))<Q(1,10**12)
assert e**2*A*12/(12-hi)**2 < D**2-1
def test(x):
    C,S=[sum((-4*x/A)**m/fac(2*m+i) for m in range(16)) for i in (0,1)]
    vals=[(C+2*e*x*S/(x-L))/D for L in (lo,hi)]
    r=Q(3,10**12)
    l,h=min(vals)-r,max(vals)+r
    if x<0:assert l>Q(2001,1000),(x,l)
    elif '--red-absolute' in sys.argv:assert -1<=l<=h<=1,(x,h)
    else:assert (h if x%2==0 else -l)<Q(9999,10000)
    if x==6:assert h<-Q(1015,1000)
    return dict(x=x,lo=frac(Q(l*10**7//1,10**7)),hi=frac(Q(-((-h*10**7)//1),10**7)))
rows=[test(x) for x in range(-1,12)]
# Limiting upper, L=23/4, same normalization as r27_cosgrid.
K,J=256,640
T=[1+i%2+2*((23*i*i+4-4*(i%2))//8) for i in range(J+1)]
assert T[1]==6
U=0
for i in range(1,K+1,2):
    x=T[i]
    p=Q(prod(T)//x,prod(abs(x-t) for t in T if t!=x))
    p*=Q(fac(J-i)*fac(J+i),fac(J)**2)
    U+=-((-p*10**12)//1)
assert U==498265343443
r=Q(J,J**2-K**2)
coarse=2+2*(Q(U,10**12)/(1-r)+Q(16,3*2*255))
assert coarse>3
assert 2*Q(24,23)/(1-Q(16,69))*Q(4,3)/Q(57,10) < Q(2,3)
assert 23<Q(2331,1000)*Q(31415,10000)**2
price=2+2*(Q(U,10**12)/(1-Q(3,8)*r)+Q(1,3*255))
assert (coarse if '--red-coarse' in sys.argv else price)<3
doc=dict(scope='Asymptotic cutoff N(d) for scalar alternating tests. See r27_cardinal.md.',lower=frac(A),upper=frac(Q(2331,1000)),rows=rows,head=frac(Q(U,10**12)),price=frac(price),coarse=frac(coarse))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',rows[0],rows[7],price)
