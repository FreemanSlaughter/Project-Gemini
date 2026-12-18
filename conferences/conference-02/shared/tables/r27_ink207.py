"""CB27 030. Integer outward bounds on h via Taylor to degree 44."""
import sys,json,runpy
from math import factorial
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
root=Path(__file__).resolve().parent
if not (root/'r27_rough9_3mode_verify.py').exists(): root=root/'../../shared/tables'
a,b=runpy.run_path(str(root/'r27_rough9_3mode_verify.py'))['PI']
N=207
S=10**10
c=(-11,30,-32,18,-5)
assert sum(c)==0 and sum(abs(v)*j*j for j,v in zip(range(1,10,2),c))*(b/2)**2<5850
def h(i):
    u=F(abs(N-2*i),4*N)
    val=err=0
    for j,v in zip(range(1,10,2),c):
        t=a*u*j
        p=1
        for k in range(44,0,-2): p=1-p*t*t/(k*(k-1))
        val+=v*p
        err+=abs(v)*(t**46/factorial(46)+(b-a)*u*j)
    if 2*i>N: val=-val
    return (val-err)*S//1,-((err*-1-val)*S//1)
def parts(n,k,m=0):
    if k==1:
        yield (n+23,)
        return
    for i in range(m,n//k+1):
        for t in parts(n-i,k-1,i):yield (23+i,)+t
lo,hi=zip(*(h(i) for i in range(N+1)))
best=-10**30
for count,x in enumerate(parts(46,7),1):
    q=hi[0]-sum(lo[i] for i in x)+sum(hi[i+j] for i,j in combinations(x,2))-sum(lo[i+j+k] for i,j,k in combinations(x,3))
    if q>best: best,witness=q,x
grid=F(best,S)
cost=F(14*5850,N*N)
def rat(x):return dict(num=x.numerator,den=x.denominator)
d=dict(coeff=list(c),N=N,count=count,argmax_upper=list(witness),grid_upper=rat(grid),cost=rat(cost),continuum_upper=rat(grid+cost))
print(d)
assert grid<(-3 if '--red' in sys.argv else -2) and grid+cost<0
file=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:file.write_text(json.dumps(d,indent=2)+'\n')
assert json.loads(file.read_text())==d
