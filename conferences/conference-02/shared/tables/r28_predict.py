"""Exact algebra checks for r28_predict.md. No test of continuum positivity."""
from fractions import Fraction as Q
from pathlib import Path
import json, sys
if not __debug__: raise RuntimeError("assertions required")
def rat(q): return dict(num=q.numerator,den=q.denominator)
def r(k):return Q(k+1,k+2)
def f(i,k):return r(k)*Q(i,k+i+2)
checks=0
for i in range(1,44):
    for k in range(128):
        v=r(k)*(r(k+1)-r(k))
        assert v==Q(k+1,(k+2)**2*(k+3))
        t=Q(k+1,k+2)-Q(k+1,k+2+i)
        assert t==f(i,k)
        cross=Q(k+1,k+3)-Q(k+1,k+3+i)-t*r(k)
        assert cross==r(k)*(f(i,k+1)-t)
        assert cross**2<=t*(1-t)*v
        assert (k+3)**2*(r(k+1)-r(k))>=1
        if '--red' in sys.argv:assert cross>=0,'predictor can move down'
        checks+=1
rows=[]
for i in (4,16,64,256,1024,4096):
    high=f(i*i,i)
    low=f(i,i*i)
    assert low<Q(1,i) and high>1-Q(2,i)
    if '--red-uniform' in sys.argv:assert low>=Q(1,4),'no uniform lower bound'
    rows.append(dict(i=i,high=rat(high),low=rat(low)))
doc=dict(scope='rank-dependent Bernoulli mixture, scalar variance tests only',
         variance_checks=checks,opposite_scales=rows)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',checks,rows[-1])
