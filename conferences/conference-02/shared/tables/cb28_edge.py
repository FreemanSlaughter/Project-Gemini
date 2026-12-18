"""Scalar checks only for cb28_edge.md. No Fourier identity is inferred by sampling."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__: raise RuntimeError('assertions required')
def rat(x): return dict(num=x.numerator,den=x.denominator)
H=Q(1,8)
rho=Q(1,21504)
low=Q(1,2)*Q(1,2)/3
mass=low*Q(1,8)*Q(1,2)
# q <= m. Near cost <= 2m. Far coefficient <= 4m^2 / j^2.
assert Q(4,3)<2
B=4
d=2*(1+2*3)
net=mass-B*d*rho
assert net==Q(1,384)
tail=net/(B+1)
k=43 if '--red' in sys.argv else 44
assert tail>Q(1,k**2),'tail norm threshold too ambitious'
assert H*rho<Q(1,400**2)
price=Q(1,2*k)-Q(1,400)
z=110 if '--red-pair' in sys.argv else 128
assert price>Q(1,z),'adjacent-mode loss not covered'
# Odd reciprocal kernel. Consecutive pairs cancel the 1/j term.
def kernel(n,j):
    return Q(1,n+j+1) if (n+j)%2==0 else Q(1,n-j)
for m in (8,9,15,24,47,128):
    q=m-m%2
    for j in range(m):
        assert sum(kernel(n,j) for n in range(m,m+q))>=2*low
    for j in (4*m,4*m+1,10*m,1000000):
        for n in range(m,m+q,2):
            assert abs(kernel(n,j)+kernel(n+1,j))<=Q(8*m,j*j)
doc={k:rat(x) for k,x in dict(max_h=H,max_mh2=rho,low=low,small_mass=mass,
        net=net,tail_square=tail,adjacent=price,projection_floor=Q(1,z)).items()}
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print('PASS',net,tail,price)
