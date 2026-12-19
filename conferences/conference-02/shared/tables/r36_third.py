"""Exact elimination for lag three. Place r36_lag_exact.json and r36_words.json alongside."""
import json
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import factorial,prod
from pathlib import Path
r=json.loads(Path(__file__).with_name('r36_lag_exact.json').read_text())
def weight(p):
 a=[1,0,0,0,0]
 for j in p:
  for l in range(4,j-1,-1):a[l]-=a[l-j]
 z=prod(i**j*factorial(j) for i,j in Counter(p).items())
 return F(20*sum((5-i)*v for i,v in enumerate(a))**2,25*z)*F(p[0]**2,300)
tab=json.loads(Path(__file__).with_name('r36_words.json').read_text())
A=F(*r['A']);B=F(*r['B'])
def z(p):return prod(i**j*factorial(j) for i,j in Counter(p).items())
def coef(p,m):
 v=Counter(p)
 v.subtract(m)
 if min(v.values())<0:return 0
 return F(1,z(v.elements()))
def point(w):
 n=len(w)
 return F(sum(w),n),sum((A*(d-1)+B*w[i-1]+w[(i-2)%n])*d for i,d in enumerate(w))/n
words=tab['floor']+[[m+sg*d for d in w] for m in range(5,22) for sg in [1,-1] for w in tab['free'] if min(m+sg*d for d in w)>=0]
pts=dict(map(point,words))
slopes={(pts[y]-pts[x])/(y-x) for x,y in zip(sorted(pts),sorted(pts)[1:])}
C=Counter()
free=[]
for p,s,mix in r['rows']:
 W=weight(p);s=F(*s)
 mu=F(10,p[0])
 diff=W*mu*s-sum(F(*y)*coef(p,m) for m,y in r['marks'])
 loose=not diff and (not W or s in slopes)
 C[bool(W),bool(diff),s in slopes,len(mix)]+=1
 if loose:free.append((p,s,mix))
print(C,len(free))
free.sort(key=lambda a:bool(weight(a[0])))
def vals(w):
 l=len(w)
 return [F(sum(w),l), F(sum(i*(i-1) for i in w),l)]+[F(sum(v*w[(i-j)%l] for i,v in enumerate(w)),l) for j in [1,2,3]]
V={vals(w)[0]:vals(w) for w in words}
chords={(pts[y]-pts[x])/(y-x):(x,y) for x,y in zip(sorted(pts),sorted(pts)[1:])}
def col(p,s,mix):
 W=weight(p);mu=F(10,p[0])
 out=[coef(p,m) for m,y in r['marks']]
 if not W:return out+[0]*3
 x,y=chords[s];return out+[W*mu*(V[y][i]-V[x][i])/(y-x) for i in [1,2,4]]
cols=[col(*w) for w in free]
def reducecols(cols):
 bas={}
 for i,w in enumerate(cols):
  a={k:F(v) for k,v in enumerate(w[:-1]) if v};d={i:F(1)}
  while a:
   k=max(a)
   if k not in bas:
    h=a[k];bas[k]=({j:v/h for j,v in a.items()},{j:v/h for j,v in d.items()});break
   h=a[k]
   for dst,src in zip((a,d),bas[k]):
    for j,v in src.items():
     dst[j]=dst.get(j,0)-v*h
     if not dst[j]:del dst[j]
  else:yield d

assert len(chords)==len(pts)-1
deps=list(reducecols(cols))
assert len(deps)==15 and len(free)==156
for d in deps:
 pos={tuple(free[i][0]):v for i,v in d.items() if weight(free[i][0])}
 if pos:
  print('Positive projection',pos)
  assert pos=={(1,1,2,2,14):1,(1,1,2,2,7,7):-7}
 assert sum(cols[i][-1]*v for i,v in d.items())==0

# Where can predecessors and successors both branch?
def branches(w,v):
 P=defaultdict(set);Q=defaultdict(set)
 for u in (w,v):
  for i,b in enumerate(u):
   P[b,u[(i+1)%len(u)]].add(u[i-1])
   Q[b,u[(i+1)%len(u)]].add(u[(i+2)%len(u)])
 return any(len(P[k])>1 and len(Q[k])>1 for k in P)
by_mean={vals(w)[0]:w for w in words}
exception=[(x,y) for x,y in chords.values() if branches(by_mean[x],by_mean[y])]
print('Exceptional chords',exception)
special=[1,2,2,2,3,3,3,4]
X=[F(0)]*3;T=[F(0)]*3
for (p,s,mix),ds in zip(r['rows'],r['directions']):
 W=weight(p)
 if not W:continue
 if F(*s) in chords and chords[F(*s)] in exception:
  # If the slope matches and the mark price is slack, only t=0 or t=2mu is possible.
  if (p,F(*s),mix) in free:assert p==special
 for (w,v),d in zip(mix,ds):
  t=vals(w)[0]
  assert t in V and vals(w)[-1]==V[t][-1]
  for i,u in enumerate([v,*d]):
   X[i]+=W*F(*u)*vals(w)[-1]
   if p==special:
    assert W==F(1,1296000) and t in [0,F(1,3)]
    T[i]+=F(*u)*t
print('Upper',X,list(map(float,X)))
print('Special mean',T,list(map(float,T)))
assert T[0]-(abs(T[1])+abs(T[2]))/2500>0 and T[0]+(abs(T[1])+abs(T[2]))/2500<F(1,4)
print('Lower',list(map(float,[x-t/1296000 for x,t in zip(X,T)])))
