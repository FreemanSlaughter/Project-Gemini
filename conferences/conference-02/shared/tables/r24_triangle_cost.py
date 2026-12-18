"""Directed rational cost of the balanced triple outside a symmetric divisor band.
--red asks for a surviving wheel-only budget at r=10 (width 1/21).
"""
from fractions import Fraction as F
from pathlib import Path
import sys,json
assert __debug__
N=256
S=10**10
def q(x):return dict(num=x.numerator,den=x.denominator)
def series(z,kind):
    a=F()
    p=z
    if kind=='log':
        for i in range(N):
            a+=2*p/(2*i+1)
            p*=z*z
        return a,a+2*p/((2*N+1)*(1-z*z))
    for i in range(1,N+1):
        a+=p/(i*i)
        p*=z
    return a,a+p/((N+1)**2*(1-z))
def log(x):return series((x-1)/(x+1),'log')
def cost(r):
    a,b=series(r/(1+r),'li2')
    c,d=series(1/(1+r),'li2')
    e,f=log(r)
    g,h=log((1+r)/r)
    L=(a-d-f*h)*S
    U=(b-c-e*g)*S
    return L//1,-((-U)//1)
rows=[]
for r in list(map(F,range(2,11)))+[F(97467559,10**7),F(97467560,10**7)]:
    lo,hi=cost(r)
    assert 0<=lo<hi<=lo+2
    if r==10 and '--red' in sys.argv: assert hi<S,f'width 1/21 fails, triple cost >= {lo}/{S}'
    if r<F(97467560,10**7):assert hi<S
    else:assert lo>S
    print(r,lo,hi)
    rows.append(dict(r=q(r),width=q(1/(2*r+1)),lower=q(F(lo,S)),upper=q(F(hi,S))))
p=Path(__file__).with_suffix('.json')
doc=dict(series_terms=N,rows=rows,red='Cost at r=10 is greater than one')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
