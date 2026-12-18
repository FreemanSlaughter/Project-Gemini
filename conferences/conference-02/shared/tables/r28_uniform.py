"""Finite arithmetic for r28_uniform.md. Only exact rational operations."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import sys,json
if not __debug__:raise RuntimeError("assertions required")
def rat(x):return dict(num=x.numerator,den=x.denominator)
a=Q(1,10**6)
lam=Q(1,4)
eps=5*a if '--red' in sys.argv else a
centers=[Q(i,255) for i in [23,25,44,46,47,70]]
rad=Q(1,5100)
assert sum(centers)==1 and all(y-x>2*rad for x,y in zip(centers,centers[1:]))
assert min(centers)-rad>Q(2,25) and max(centers)+rad<Q(7,25)
assert sum(centers[-2:])+2*rad<Q(1,2)
assert sum(centers[1:])+5*rad<1
assert Q(14,25)+eps<1 and eps<Q(1,32) and 2*Q(2,25)**2>eps
assert 5*a<1
R=100000
assert a*(1+4*R)<1
gamma=72*a/(1-6*a)**5
assert gamma<100*a
assert (1-100*a)/2-lam>0
for n in range(1,256):
    y=2*n*a
    assert y/(1-y)<1
    assert y*(Q(15,16)**4-y/(1-y))>a
assert 512*a/(1+512*a)-100*a>a
# Exact six-mark excess.
single=sum(-lam*x*(1-x-eps) for x in centers)
pair=sum(2*lam*x*y for i,x in enumerate(centers) for y in centers[:i])
excess=single+pair
assert excess==lam*eps
# Open seven-part failure if eps increased. Shrink the six centers proportionally.
v=a/1000
seven=lam*(1-v)*(eps-v)-a*(1-2*v)**4
assert seven<0, "one tiny padding makes density negative"
# A finite weighted failure. Condition on one part of size 1/128.
# Compare a fixed position 1/64 with the average of L new positions 1/L^2.
L=10**24
t=Q(1,128)
x=Q(1,64)
y=Q(1,L*L)
def cond(*us):
    return a**len(us)*(1-2*(t+sum(us)))**(4+len(us))/(1-2*t)**4
assert t+x+L*y<Q(1,2)
p,q=cond(x),cond(y)
vx=p*(1-p)
vy=(q+(L-1)*cond(y,y))/L-q*q
cov=cond(x,y)-p*q
w=Q(1,10**8)
if '--red-weight' in sys.argv:w=Q(1,L)
test=w*w*vx+2*w*cov+vy
assert vx>0 and vy>0 and cov<0 and test<0, 'two-weight variance does not separate'
assert vx+2*L*cov+L**2*vy>0
doc=dict(scope='finite constants, padded and unpadded scores and exact two-weight failure',
    alpha=rat(a),macro_scale=rat(lam),epsilon=rat(eps),centers=list(map(rat,centers)),
    gamma_bound=rat(gamma),counts=255,allowed_ratio=R,excess=rat(excess),padded_surplus=rat(seven),
    conditioning=rat(t),fixed=rat(x),fresh=rat(y),slots=L,weight=rat(w),variance=rat(test))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',excess,'negative variance',test<0)
