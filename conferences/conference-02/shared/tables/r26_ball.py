"""R26 Walsh ball. Exact rational gates and small cube checks.
--red takes k^2*j/n <= 1/32. --red-degree raises k through a Walsh boundary.
"""
from fractions import Fraction as Q
from math import comb,factorial
from pathlib import Path
import json,sys
assert __debug__
def rat(a):
 a=Q(a)
 return dict(num=a.numerator,den=a.denominator)
def cent(a):
 return Q(16,25)*a*sum((-a/2)**i/(factorial(i)*(2*i+1)) for i in range(5))**2
# Dropped square nodes at k=20000. Round the running positive products down.
def square():
 t=[1+2*i*i+i%2 for i in range(20001)]
 S=10**150
 w=[]
 for i in range(160):
  h=S
  for j,u in enumerate(t):
   if j!=i:h=h*u//abs(t[i]-u)
  w.append(h)
 return Q((sum(w)*10**6)//S,10**6)
def cube(n,k):
 m=(n-k-1)//2
 h=sum(comb(n,i) for i in range(m+1))
 def c(n,i):return comb(n,i) if 0<=i<=n else 0
 def wal(t):
  return sum((-1)**j*c(t,j)*c(n-t,i-j) for i in range(m+1) for j in range(i+1))
 p=[Q(comb(n,t)*wal(t)**2,2**n*h) for t in range(n+1)]
 mu=sum(t*v for t,v in enumerate(p))
 assert sum(p)==1 and p[0]==Q(h,2**n)
 assert mu==Q((n-m)*comb(n,m),2*h)
 for i in range(k+1+int('--red-degree' in sys.argv)):
  z=sum((-1)**t*comb(t,i)*v for t,v in enumerate(p))
  assert z==0,(n,k,m,i,z,'parity leakage')
 return dict(N=n,k=k,m=m,origin=rat(p[0]),mean=rat(mu))
C=Q(comb(32,16),4**16)**2*(16+Q(1,3))
assert C<Q(8,25)
a=Q(30,32 if '--red' in sys.argv else 33)
c0=Q(1323,2000)
print('central squared',cent(a),'ceiling',c0*c0)
assert cent(a)<c0*c0,'central interval too large for the gate'
assert cent(2*a)<Q(17,20)**2
cap=Q(591,100)
assert (1-c0)*cap>2 and (1-Q(17,20))*14>2
assert Q(86,100)**4 < Q(6**4,1920)*a**2
base=json.loads((Path(__file__).parent/'r26_labels.json' if (Path(__file__).parent/'r26_labels.json').exists() else Path('../../shared/tables/r26_labels.json')).read_text())
def read(x):return Q(x['num'],x['den'])
gap=Q(14,100)-read(base['W'])-read(base['P'])-(cap-1)*read(base['N'])
assert gap==Q(171605376,10**14)>0
examples=[cube(n,k) for n in range(1,19) for k in range(n)]
failure=square()
assert failure>Q(4919,1000)
doc=dict(model='Nonnegative parity polynomial on odd permutations. Marked total below half. Uniform t-subset degree k, limsup k^2/N <= 10/11.',central_base=rat(C),central_squared=rat(cent(a)),longer_squared=rat(cent(2*a)),origin_lower=rat((1-c0)/2),free_cap=rat(cap),gap=rat(gap),square_nodes_lower=rat(failure),examples=examples)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',len(examples),'square lower',failure,'gap',gap)
