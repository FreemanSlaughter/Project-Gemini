"""Exact order masses in the forced discrete spectrum of the lag-2 optimum.
Read with r36_lag_exact.json in the same directory (note 026), base caps."""
from fractions import Fraction as F
from math import factorial,prod,gcd,lcm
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
def energy(w):
 return sum(F(v)**2 for v in w)/len(w)
def atoms(w):
 L=len(w);out={}
 for q in range(1,L+1):
  if L%q:continue
  b=[F(sum(w[i::q]),L//q) for i in range(q)]
  out[q]=energy(b)-sum(v for j,v in out.items() if q%j==0)
 return out
def pairs(w):
 return {(w[i-1],b):i for i,b in enumerate(w)}
def primitive(w):
 return w[:next(h for h in range(1,len(w)+1) if len(w)%h==0 and w==w[:h]*(len(w)//h))]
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
tot=Counter();counts=Counter();full=Counter()
for p,s,law in r['rows']:
 W=weight(p)
 if W==0:continue
 mix=[(primitive(w),F(*v)) for w,v in law]
 assert len(mix)<=2 and all(len(pairs(w))==len(w) for w,v in mix)
 if len(mix)==2:assert sum(mix[0][0])*len(mix[1][0])!=sum(mix[1][0])*len(mix[0][0])
 name,projected=project(mix)
 if p in ([1,1,2,2,7,7],[1,1,2,2,14]):
  assert name in ('one','apart')
  if name=='apart': assert all(not pairs(w).keys() & pairs(mix[1-i][0]).keys() for i,(w,v) in enumerate(mix))
 counts[name]+=1
 for words,table in [(projected,tot),(mix,full)]:
  for w,v in words:
   for j,e in atoms(w).items():table[j]+=W*v*e
print(counts)
print('order forced original')
for q in sorted(full):print(q,float(tot[q]),float(full[q]))
t=sum(tot.values());f=sum(full.values());a=t-tot[1]
print('second moment',float(f),'forced',float(t),'forced positive-order',float(a),'residual',float(f-t),'fraction',float(a/(f-tot[1])))
print('period',lcm(*(q for q in tot if tot[q])))
def corr(w,k):
 return F(sum(a*w[(i+k)%len(w)] for i,a in enumerate(w)),len(w))
spect=Counter()
for p,s,law in r['rows']:
 W=weight(p)
 if not W:continue
 mix=[(primitive(w),F(*v)) for w,v in law]
 name,projected=project(mix)
 for w,v in projected:
  for k in range(len(w)):
   spect[len(w),k]+=W*v*corr(w,k)

assert all(tot[q]>0 for q in (1,2,3,5,7,9,11,13,15))
assert all(not tot[q] for q in (6,10,14,18))
print('lower bound at multiples of 90090',float(2*t-f))
assert 2*t-f>F('2.07097')
for k in range(1,5):
 c=sum(spect[j,k%j] for j in tot)
 print('lag',k,'forced component',float(c))
# Individual frequencies, for display only
from math import tau,cos
for q in sorted(tot):
 for i in range(1,q//2+1):
  if gcd(i,q)!=1:continue
  e=sum(float(spect[j,k])*cos(tau*i*k/q)/j for j in tot if j%q==0 for k in range(j))
  if e>.001:print('frequency',i,q,'approx mass',e)
