import json
from fractions import Fraction as F
from collections import Counter
from math import factorial,prod,lcm
from pathlib import Path
r=json.loads(Path(__file__).with_name('r36_lag_exact.json').read_text())
A=F(*r['A']);B=F(*r['B'])
def weight(p):
 a=[1,0,0,0,0]
 for j in p:
  for l in range(4,j-1,-1):a[l]-=a[l-j]
 z=prod(i**j*factorial(j) for i,j in Counter(p).items())
 return F(20*sum((5-i)*v for i,v in enumerate(a))**2,25*z)*F(p[0]**2,300)
def test(s,w,fee):
 b=sum(A*k*(k-1)+B*w[i-1]*k+w[i-2]*k-s*k for i,k in enumerate(w))/18
 assert [[s.numerator,s.denominator],[b.numerator,b.denominator]] in r["lines"]
 d=lcm(A.denominator,B.denominator,s.denominator,b.denominator,fee.denominator)
 M=int(s/(2*A))+1
 M=max(M,max(w))
 while 2*A*M-s<3*fee:M+=1
 I=range(M+1);c=int(fee*d)
 good={(w[i-2],w[i-1],w[i]) for i in range(18)}
 assert len({(x,y) for x,y,z in good})==18
 a,l,q,u=[int(f*d) for f in (A,B,s,b)]
 E=[((i,j),(j,k),a*k*(k-1)+l*j*k+d*i*k-q*k-u-c*((i,j,k) not in good)) for i in I for j in I for k in I]
 p={(i,j):0 for i in I for j in I}
 for _ in range(75):
  done=True
  for x,y,v in E:
   if p[x]+v<p[y]:p[y]=p[x]+v;done=False
  if done:return True
 return False
total=F(0)
count=0
for p,s,mix in r['rows']:
 if len(mix)==1 and len(mix[0][0])==18 and weight(p):
  w=mix[0][0]
  fee=F(1,10000)
  assert test(F(*s),w,fee)
  total+=weight(p)*fee
  count+=1
print(count,total,total/17,float(total/17))
