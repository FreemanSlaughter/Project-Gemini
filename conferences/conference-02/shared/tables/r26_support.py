"""Exact finite half-sampling gates for r26_support.md. --red samples the whole pool."""
import sys,json
from math import comb
from fractions import Fraction as Q
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
rows=[]
for m in (0,1,2,4,8,16,32,64):
    s=1+17*m*m
    pool=(1 if '--red' in sys.argv else 2)*s
    p=Q(comb(s,m+1),comb(pool,m+1))
    assert p<=Q(1,2**(m+1)) and 2**m*p<=Q(1,2),'union bound failed'
    assert 3*s*s<=867*(m+1)**4
    rows.append(dict(m=m,s=s,pool=pool,T=2**m,probability=rat(p)))
print(json.dumps(dict(scope='sampling s of 2s short lengths. Examples only, general proof by products.',
    rows=rows),indent=2))
