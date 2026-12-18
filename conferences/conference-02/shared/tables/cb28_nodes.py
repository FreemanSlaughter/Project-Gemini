"""Finite cycle-index and Newton increments for the even tent."""
from fractions import Fraction as Q
from math import comb,prod
import sys,json
from pathlib import Path
assert __debug__
def tent(n,m):
    return sum((-1)**j*comb(m,j)*comb(m+n-j-1,n-j)*abs(n-2*j) for j in range(min(n,m)+1))
def newton(r,m):
    return sum(2*m*m*prod(Q(k*k-m*m,k*k) for k in range(1,j))/Q(j*(2*j-1)) for j in range(1,r+1))
rows=[]
for r in range(1,17):
    for m in range(1,r+2):
        a=tent(2*r,m)
        assert a==tent(2*r+1,m)==newton(r,m)
        if m<=r or '--red' in sys.argv:assert a==2*m,'integer identity stops at floor(n/2)'
        else:assert a-2*m==4*(-1)**m*comb(2*r-1,r-1),'wrong first omitted difference'
    q=sum(Q(2,j*(2*j-1)) for j in range(1,r+1))
    rows.append(dict(r=r,first_omitted=a,H2=dict(num=q.numerator,den=q.denominator)))
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(rows,indent=2)+'\n')
assert json.loads(p.read_text())==rows
print('PASS',len(rows))
