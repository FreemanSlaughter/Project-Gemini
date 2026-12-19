"""Sharp maximal lags nine and eleven and compulsory returns. Input from 026."""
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
for j in (9,11):
 S=D=U=R=F(0)
 table=Counter()
 def add(parts,factor):
  for word,pr in parts:
   for k in range(len(word)):table[len(word),k]+=factor*pr*corr(word,k)
 print("lag",j)
 for p,s,law in r['rows']:
  W=weight(p)
  if not W:continue
  mix=sorted([(primitive(w),F(*v)) for w,v in law],key=lambda pair:len(pair[0]))
  name,fixed=project(mix)
  e=sum(v*energy(w) for w,v in fixed)
  res=W*(sum(v*energy(w) for w,v in mix)-e)
  S+=W*e;R+=res
  base=sum(v*corr(w,j) for w,v in mix)
  U+=W*base
  add(fixed,W)
  if not name.startswith('joined'):continue
  (a,u),(b,v)=mix
  L,M=len(a),len(b)
  if L<5:
   t=sum(v*F(sum(w),len(w)) for w,v in mix)
   if L==1:assert 0<t<F(3,11)
   else:assert F(5,9)<t<F(3,5)
   U+=W*(t-base);D+=res
   continue
  A,B=pairs(a),pairs(b)
  z=min(A.keys() & B.keys())
  words=[w[pairs(w)[z]-1:]+w[:pairs(w)[z]-1] for w,v in mix]
  assert words[0][:2]==words[1][:2] and 2*L>=j-1
  gains=[]
  for seq in ('01','001','011','0011'):
   row=sum((words[int(i)] for i in seq),[])
   gains.append(len(row)*corr(row,j)-sum(len(words[int(i)])*corr(words[int(i)],j) for i in seq))
  print(L,M,*gains)
  if max(gains)<0:
   D+=res;add(mix,W);add(fixed,-W)
  elif max(gains)>0:
   assert (len(set(gains))==1 or (L==5 and M==10 and u/L<v/M and gains[0]==gains[2]==5))
   U+=W*max(gains)*min(u/L,v/M)
  else:assert not any(gains)
 print("max,extra,min limsup,return floor,remaining")
 for q in (U,D,S+D,S+2*D-R,R-D):print(float(q))
 if j==11:
  def anchor(k):
   return sum(table[l,k%l] for l in range(1,19))
  assert R-D+F(1,20000)<F('0.000292')
  free=F('0.000292')
  delta=F(3,1000000)
  early,i=max((anchor(k)+free+12*(F(21,13)*k+10)*delta,k) for k in range(3,308))
  late=anchor(308)-free-12*(F(21,13)*308+10)*delta
  print("early upper, lag, late lower",float(early),i,float(late))
  print("centers",float(anchor(i)),float(anchor(308)))
  assert early<F('2.1424') and late>F('2.1619')
  assert F('2.05197603987')<U<F('2.05197603988')
  assert S+2*D-R>F('2.22706583')
