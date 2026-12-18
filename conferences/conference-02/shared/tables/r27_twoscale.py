"""Integer replay. No LP. --red omits the second scale."""
import json,sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path
assert __debug__
def rat(q):
 q=Q(q)
 return dict(num=q.numerator,den=q.denominator)
def partial(n,d):
 # numerator with common denominator 4^n, z=3/4
 x=1
 for j in range(1,d+1):x=4*x+(-1)**j*comb(n,j)
 return x*4**(n-d)
N=2049
M=N//2
k=4
delta=Q(1,4)
L=comb(2*M,M+1)*Q(1,2)**(M+1)/(M+2)
assert L>3
ds=list(range(388,773,k))
assert ds[0]-k < Q(3,2)*(M+1)*delta<=ds[0]
assert ds[-1]-k < Q(3,2)*(M+1)*Q(1,2)<=ds[-1]
for d in ds:
 ell=(M-d)//k
 n=M+1+d
 assert d%2==0 and n%2==1 and n+k*ell==N and M-k*ell==d
 assert ell>=63 and Q(ell,N)<Q(2,25)
 assert Q(4*(d-k),3*(d+2))>=Q(5,4)
margin=delta**k/3-3**k*Q(2,3)**63
assert margin>Q(1,1024)
assert Q(5,4)**389*margin>3**k+1
equal=1-Q(partial(N,M),4**N)
assert 0<equal<1
d=ds[0]; ell=(M-d)//k; n=M+1+d
mix=1-sum(comb(k,j)*Q(-1,4)**j*Q(partial(n,M-j*ell),4**n) for j in range(k+1))
assert mix<0
if '--red' in sys.argv:assert equal<0,'equal parts alone allow z=3/4'
if '--red-scale' in sys.argv:assert mix>=0,'two scales detect z=3/4'
doc=dict(scope='independent tiny factors, total one, strict half',N=N,k=k,delta=rat(delta),d_values=ds,
 threshold=rat(Q(2,25)),tail_margin=rat(margin),equal_lower=rat(L),equal_density=rat(equal),
 mixed=dict(unit_count=n,larger_count=k,larger_units=ell,density=rat(mix)))
file=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:file.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(file.read_text())
print('PASS',len(ds),'cells, margin > 1/1024, mixed density <',mix.numerator//mix.denominator)
