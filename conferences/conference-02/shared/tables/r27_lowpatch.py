"""Padding by 20 and 21 with all low companions. --red demands success at 20."""
from fractions import Fraction as Q
from math import comb, lcm
from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("assertions required")

def ratio(x):
    return dict(num=x.numerator,den=x.denominator)

def integerize(xs):
    den=lcm(*(x.denominator for x in xs))
    return dict(nums=[int(x*den) for x in xs],den=den)

def solve(M,y):
    aug=[list(map(Q,[*r,b])) for r,b in zip(M,y,strict=True)]
    for i in range(len(y)):
        j=next(k for k in range(i,len(y)) if aug[k][i])
        aug[i],aug[j]=aug[j],aug[i]
        a=aug[i][i]
        aug[i]=[x/a for x in aug[i]]
        for k in range(len(y)):
            if k!=i:
                a=aug[k][i]
                aug[k]=[x-a*z for x,z in zip(aug[k],aug[i])]
    return [r[-1] for r in aug]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

# C_r counts exact macro marks on a given r-subset. Terms in t are monomials.
basis=[(r,k) for r in range(4) for k in range(4-r)]
def row(j,t):
    return [(comb(j,r) if j<4 else [1,6,15,10][r])*t**k for r,k in basis]

def witness(n,tight):
    coeff=solve([row(j,t) for j,t in tight],[(-1)**(j+t+int(j==4)) for j,t in tight])
    assert coeff[0]==1
    a=integerize(coeff)
    polys=[[dot(row(j,1),[x*(k==m) for x,(_,k) in zip(a['nums'],basis)]) for m in range(4)] for j in range(5)]
    density=1+dot(row(4,0),coeff)
    margins=[]
    for j in range(5):
        margins.append([a['den']-(-1)**(t+j+int(j==4))*dot(row(j,t),a['nums']) for t in range(n+1)])
        assert min(margins[-1])>=0
    print(n,a,polys,density)
    return dict(N=n,coefficients=a,basis=list(basis),polynomial_nums=polys,margins=margins,density=ratio(density))

a=witness(20,[(0,0),(0,14),(1,15),(1,20),(2,0),(3,6),(3,15),(4,1),(4,6),(4,17)])
# Adding a linear term for the three-macro correction is allowed under 019.
basis.append((3,1))
c=witness(21,[(0,0),(0,16),(0,21),(1,6),(1,17),(2,0),(2,5),(2,16),(4,1),(4,6),(4,17)])
# P, Z, S as in companion. Z(0)=1.
def full(t):return [1,t,t*t,t**3,0,0,0,0,0]
def pair(t):return [0,0,t*t,3*t**3,0,0,2*t*t,1,t]
def empty(t):return [0,0,0,t**3,1,t,t*t,0,0]
ns=[1,6,17,0,5,16,16,21,0]
A=[fn(t) for fn,t in zip([full]*3+[pair]*3+[empty]*3,ns)]
dual=solve(list(zip(*A)),full(0))
assert all(dot(r,dual)==z for r,z in zip(zip(*A),full(0)))
assert all(x*s>0 for x,s in zip(dual,[1,-1,1,1,-1,1,1,-1,-1]))
bound=1+sum(map(abs,dual[:3]))+3*sum(map(abs,dual[3:6]))+sum(map(abs,dual[6:8]))+dual[-1]
print(integerize(dual),bound,sum(map(abs,dual[:3])))
assert bound==Q(39632,13475)<3
assert c['density']==ratio(bound)
assert a['density']['num']>3*a['density']['den']
if '--red' in sys.argv:
    assert a['density']['num']<3*a['density']['den'],'20 copies allow a pure cubic above three'
data=dict(scope='Local tests only, including every low giant completion',
    witnesses=[a,c],dual_nodes=ns,dual=integerize(dual),bound=ratio(bound),
    error_factor=ratio(sum(map(abs,dual[:3]))))
path=Path(__file__).with_suffix('.json')
if path.exists():
    assert json.loads(path.read_text())==json.loads(json.dumps(data))
else:
    path.write_text(json.dumps(data,indent=2)+'\n')
