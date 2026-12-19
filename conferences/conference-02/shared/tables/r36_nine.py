"""Lag nine on the 026 face. Requires r36_lag_exact.json alongside."""
from fractions import Fraction as F
from math import factorial,prod,gcd
from collections import Counter
from pathlib import Path
import json
r=json.loads(Path(__file__).with_name('r36_lag_exact.json').read_text())
def weight(p):
 a=[1,0,0,0,0]
 for j in p:
  for l in range(4,j-1,-1):a[l]-=a[l-j]
 z=prod(i**j*factorial(j) for i,j in Counter(p).items())
 return F(20*sum((5-i)*v for i,v in enumerate(a))**2,25*z)*F(p[0]**2,300)
def pairs(w):
 return {(w[i-1],b):i for i,b in enumerate(w)}
def primitive(w):
 return w[:next(h for h in range(1,len(w)+1) if len(w)%h==0 and w==w[:h]*(len(w)//h))]
def corr(w,j):
 return F(sum(a*w[(i+j)%len(w)] for i,a in enumerate(w)),len(w))
def energy(w):
 return sum(F(v)**2 for v in w)/len(w)
def atoms(w):
 L=len(w);out={}
 for q in range(1,L+1):
  if L%q:continue
  b=[F(sum(w[i::q]),L//q) for i in range(q)]
  out[q]=energy(b)-sum(v for j,v in out.items() if q%j==0)
 return out
def project(mix):
 if len(mix)==1:return 'one',mix
 (a,r),(b,s)=mix
 X,Y=pairs(a),pairs(b)
 if not X.keys()&Y.keys():return 'apart',mix
 z=next(iter(X.keys()&Y.keys()))
 g=gcd(len(a),len(b))
 assert all((X[i]-X[z]-Y[i]+Y[z])%g==0 for i in X.keys()&Y.keys())
 u=[F(0)]*g
 for w,p in mix:
  T=pairs(w)
  for i,d in enumerate(w):
   u[(i-T[z])%g]+=p*d*g/len(w)
 return 'joined'+str(g),[(u,F(1))]
def limits(mix,j):
 if len(mix)==1 or not (pairs(mix[0][0]).keys() & pairs(mix[1][0]).keys()):
  y=sum(v*corr(w,j) for w,v in mix)
  return y,y
 A,B=[pairs(w) for w,v in mix]
 z=min(A.keys() & B.keys())
 words=[w[pairs(w)[z]:]+w[:pairs(w)[z]] for w,v in mix]
 t=sum(v*F(sum(w),len(w)) for w,v in mix)
 if min(map(len,words))<5:
  assert all(set(w)<={0,1} for w in words)
  if j!=9:return (F(0),t)
  if min(map(len,words))==1:
   assert t<F(1,4)
   return F(0),t
  assert F(5,9)<=t<=F(3,5)
  return 2*t-1,t
 points=[]
 for s in ['0','1','01','001','011','0011']:
  row=sum((words[int(i)] for i in s),[])
  points.append((F(s.count('1')*len(words[1]),len(row)),corr(row,j)))
 x=mix[1][1]
 vals=[v+(x-a)*(u-v)/(b-a) for a,v in points for b,u in points if a<=x<=b and a<b]
 return min(vals),max(vals)
for j in [7,9]:
 lo=hi=F(0)
 for p,s,law in r['rows']:
  W=weight(p)
  if not W:continue
  mix=[(primitive(w),F(*v)) for w,v in law]
  a,b=limits(mix,j);lo+=W*a;hi+=W*b
  if b>a and j==9:print(p,float(W*(b-a)))
 print(j,lo,hi,float(lo),float(hi))
 if j==7:assert hi<F("2.04908")
 else:assert F("2.09495459578")<lo<hi<F("2.09509704627")

# Forced part of 036 plus total residual mass. Modify just (5,15) for lag 42.
base=Counter()
residual=F(0)
returns=F(0)
for p,s,law in r['rows']:
 W=weight(p)
 if not W:continue
 mix=[(primitive(w),F(*v)) for w,v in law]
 _,fixed=project(mix)
 residual+=W*(sum(v*energy(w) for w,v in mix)-sum(v*energy(w) for w,v in fixed))
 for w,v in fixed:
  for k in range(len(w)):base[len(w),k]+=W*v*corr(w,k)
 if p==[5,15]:
  (a,u),(b,v)=sorted(mix,key=lambda pair:len(pair[0]))
  A,B=pairs(a),pairs(b)
  z=min(A.keys() & B.keys())
  a=a[A[z]:]+a[:A[z]];b=b[B[z]:]+b[:B[z]]
  assert (len(a),len(b))==(9,13)
  alpha=(v-F(13,22))/(F(39,57)-F(13,22))
  assert 0<alpha<1
  print(a,b,float(v),float(alpha))
  mix=[(a+b,1-alpha),(a+a+b+b+b,alpha)]
 returns+=W*sum(v*(corr(w,42)-corr(w,9)) for w,v in mix)
peak=max((sum(base[l,k%l] for l in range(1,19)),k) for k in range(3,42) if k not in (7,9))
print('other peak, lag, residual',float(peak[0]),peak[1],float(residual))
print('lag 42 excess',float(returns))
assert peak[0]+residual<F("2.09") and returns>F(".01552")
