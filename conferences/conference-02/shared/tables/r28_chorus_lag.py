"""Exact checks for r28_chorus_lag.md. The uniform analytic estimate is on paper."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
a=Q(1,128); b=Q(1,32); z=a*b
gap=3*z/25
eps=Q(1,60000)
L=(3/b+8)*a/(1-a)
target=(23,25,44,46,47,70)
r=Q(1,5100)
centers=tuple(Q(i,255) for i in target)
def mark(x):
    return next((v for v in centers if abs(x-v)<r),None)
def subs(v):
    for i in range(len(v)+1):
        yield from combinations(v,i)
def term(v):
    k=len(v)
    if k==0:return Q(1)
    if '--red' in sys.argv:return Q(0)
    return (-z)**k*6*max(Q(0),1-sum(v)/b)**(k+3)/factorial(k+3)
def c(v):
    if not v:return Q(1)
    M=[t for t in v if mark(t)]
    U=[t for t in v if not mark(t)]
    if len(v)==1 and M:return M[0]*(M[0]-1+eps)
    if len(M)==2 and (mark(M[0])!=mark(M[1]) or '--red-repeat' in sys.argv) and sum(M)+b<Q(1,2):
        return 2*M[0]*M[1]*term(U)
    return Q(0)
def density(v):
    assert sum(v)==1
    return 1+(-1)**len(v)*sum((c(u) for u in subs(v) if sum(u)<Q(1,2)),Q(0))
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
assert L==Q(104,127)<1 and (1-Q(7,25))*gap>eps
assert min(centers)-r>Q(2,25) and max(centers)+r<Q(7,25)
assert sum(centers[1:])+5*r<1 and 2*Q(2,25)**2>eps
assert centers[-1]+centers[-2]+2*r+b<Q(1,2)
assert 2-4*a*b>0 and 2/(1-a*b)<3 and 2**7*a==1
def checkODE(n):
    co=[(-1)**k*Q(6*comb(n,k),factorial(k+3)) for k in range(n+1)]+[Q(0)]
    for k in range(n+1):
        assert (k+1)*(k+4)*co[k+1]+(n-k)*co[k]==0
    assert co[1]==Q(-n,4)
    f=sum(v*z**k for k,v in enumerate(co))
    assert abs(f)<=1-gap
    return rat(f)
ode=[checkODE(n) for n in (1,2,5,15,64,128,256)]
sums=[(len(u),sum(u)) for u in subs(target)]
assert all(x<119 or x>136 for k,x in sums)
K=sum((-1)**k*(2*x-255) for k,x in sums if x<119)
assert K==-142
d=density(centers)
assert d==2+eps
x=Q(1,10**8)
pad=(centers[0]-x,)+centers[1:]+(x,)
dp=density(pad)
assert dp>=0,('one tiny padding makes density negative',dp)
repeat=tuple(Q(t,255) for t in (44,47,47,47,70))
dr=density(repeat)
assert dr>=0,('odd repeat makes density negative',dr)
assert c((centers[0],centers[1],x))<0
doc=dict(scope='Half projection with tiny laws, failure of global cap two',alpha=rat(a),
    width=rat(b),loss=rat(L),gap=rat(gap),reserve=rat((1-Q(7,25))*gap-eps),
    zero_shift_polynomials=ode,center=list(target),denominator=255,K=rat(Q(K,255)),
    density=rat(d),padded=rat(dp),odd_repeat=rat(dr))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',rat(d),rat((1-Q(7,25))*gap-eps))
