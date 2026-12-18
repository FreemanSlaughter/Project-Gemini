"""R26. Anchored subcube transform of Walsh-ball weights. Exact finite checks."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys,json
assert __debug__
def rat(x):
 x=Q(x)
 return dict(num=x.numerator,den=x.denominator)
def check(N,k):
 m=(N-k-1)//2
 H=sum(comb(N,i) for i in range(m+1))
 def c(n,i):return comb(n,i) if 0<=i<=n else 0
 def w(t):
  b=sum((-1)**i*c(t,i)*c(N-t,j-i) for j in range(m+1) for i in range(j+1))
  return Q(b*b,2**N*H)
 def beta(d):
  return 2**d*sum((-1)**(t-d)*comb(N-d,t-d)*w(t) for t in range(d,N+1))
 bs=[beta(d) for d in range(N+1)]
 def signed(d):
  if d<=k:return Q(0)
  return Q((-1)**(N-d)*sum(c(N-d,i)*c(d-1,m-i)*c(d-1,m-N+d+i)
                             for i in range(N-d+1)),H)
 assert bs==[signed(d) for d in range(N+1)]
 if (N,k)==(5,2):
  assert bs[4]==-1 and bs[3]==Q(1,3) and bs[5]==Q(8,3)
  if '--red' in sys.argv:assert bs[4]>=0,'a four-face deficit can pay'
 assert all(abs(x)<=2**d and (d>k or x==0) for d,x in enumerate(bs))
 assert sum(comb(N,d)*x for d,x in enumerate(bs))==1
 # Compare the coefficient of each possible nonempty input and of the empty spike.
 for t in range(N+1):
  a=sum(comb(N-t,d-t)*bs[d]/2**d for d in range(t,N+1) if '--red-empty' not in sys.argv or t)
  assert a==w(t),(N,k,t,a,w(t),'lost the empty spike')
 assert w(0)==Q(H,2**N)
 return dict(N=N,k=k,weights=list(map(rat,bs)))
data=[check(n,k) for n in range(1,19) for k in range(n)]
margin=Q(677,4000)*Q(591,100)-1
rate=Q(5**4,1920)*Q(10,11)**2
assert margin==Q(107,400000)>0
assert rate>(Q(721 if '--red-rate' in sys.argv else 720,1000))**4,'sampling exponent too large'
doc=dict(model='Anchored averages including the empty padding. N and N-1 samples from 64N, k=floor(sqrt(10N/11)).',margin=rat(margin),fourth_power=rat(rate),checks=data)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
print('PASS',len(data),'margin',margin,'rate fourth power',rate)
