"""Exact alternation on positive partitions and Dirichlet moment arithmetic."""
from fractions import Fraction as F
from collections import Counter
from math import prod, factorial
from pathlib import Path
import sys,json
assert __debug__

def parts(n,k,lo=1):
    if k==1:
        if n>=lo:yield (n,)
        return
    for i in range(lo,n//k+1):
        for tail in parts(n-i,k-1,i):yield (i,)+tail

def frac(x):
    return dict(num=x.numerator,den=x.denominator)

def test(k):
    count=0
    for n in range(k,19):
        g=[]
        for m in range(n+1):
            s=F(n-2*m,2*n)**2
            g.append(s*(F(31,16)+s*(F(-23,8)+s*(3-s))) if 2*m<n else F(0))
        for p in parts(n,k):
            # All occurrences are distinct, including when the steps coincide.
            subs=[(0,1)]
            for j in p:subs+=[(t+j,-a) for t,a in subs]
            y=sum(a*g[t] for t,a in subs)
            z=F(prod(p),n**k)
            r=F(sum(i*i for i in p),n*n)
            factor=(1080-(0 if '--red-six' in sys.argv else 840)*r if k==6
                    else 0 if '--red' in sys.argv else -20160)
            assert y==factor*z,(p,y,factor*z)
            assert y>=240*z if k==6 else y<0
            count+=1
    return count

def cost(k,cut):
    d=1-k*cut
    s=k*cut**2+2*cut*d+d*d*F(2,k+1)
    price=(1080-840*s if k==6 else -20160)*d**(k-1)/(factorial(k)*factorial(k-1))
    return dict(k=k,minimum=frac(cut),second=frac(s),signed=frac(price),positive=frac(max(F(0),price)))

rows=[cost(k,u) for u in (F(0),F(1,9)) for k in (6,8)]
assert rows[0]['signed']==frac(F(7,720)) and rows[1]['signed']==frac(F(-1,10080))
doc=dict(scope='Unscaled degree-eight half projection on even simplexes. Positive integer partitions through 18.',six=test(6),eight=test(8),rows=rows)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print('PASS',doc)
