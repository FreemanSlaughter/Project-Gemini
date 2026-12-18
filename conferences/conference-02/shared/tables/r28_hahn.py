"""Finite checks for r28_hahn.md."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__: raise RuntimeError("assertions required")
def rat(x):return dict(num=x.numerator,den=x.denominator)
rows=[]
for d in range(8,16):
    l=4**d
    A=(2*d+1)**2
    m=(2*d+1)*2**(d-2)
    lam=m*(m+2*A-1)
    c=Q(lam,A*l)
    assert Q(1,16)<c<Q(1,8) and l>=128*A and 4*m<l
    def r(j):return Q(lam-j*(j+2*A-1),2*(A+j)*(l-j))
    assert r(m)==0
    if '--red' in sys.argv:assert r(m)>0,'no positive tail'
    for j in range(m):
        a,b=r(j),r(j+1)
        assert 0<=b<a and a-b<Q(1,2*A)
        assert 1-a>=(A-1)*(a-b)
    if '--red-flat' in sys.argv:
        assert 1-r(0)>=(l-1)*(r(0)-r(1)), 'uniform variance fails'
    assert (1-Q(13,8)*c)<(1-c/4)*(1-Q(16,15)*c)
    rows.append(dict(d=d,l=l,A=A,m=m,singleton=rat(c/2)))
# Small finite recurrence illustration with the same scalar inequalities.
l,A,m=2048,64,64
lam=m*(m+2*A-1)
c=Q(lam,A*l)
def B(j):return (j+A)*(l-j)
def D(j):return j*(l+A-j)
p=[Q(1)]
for j in range(m):p.append(p[-1]*Q(lam-j*(j+2*A-1),2*(A+j)*(l-j)))
from math import comb
F=[sum((-2)**i*comb(j,i)*p[i] for i in range(min(j,m)+1)) for j in range(l+1)]
for j in range(l+1):
    assert abs(F[j])<=1 and F[l-j]==F[j]
    if 0<j<l:assert B(j)*(F[j+1]-F[j])-D(j)*(F[j]-F[j-1])==-lam*F[j]
    if 0<j<=l//2:
        E=F[j]*F[j+1]+B(j)*(F[j+1]-F[j])**2/lam
        if j==1:assert E<=1-Q(13,8)*c
        else:assert E<=prev*(1+Q(B(j)-D(j),B(j))*Q(lam,4*B(j-1)-lam))
        prev=E
doc=dict(scope='finite ratios and direct Hahn recurrence illustration',rows=rows,
         direct=dict(l=l,A=A,m=m,tests=len(F),singleton=rat(p[1])))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',rows[0],rows[-1],len(F))
