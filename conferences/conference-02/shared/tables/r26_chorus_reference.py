"""Use alongside cb25_centroid.json, r24_middle.py. No LP. --red takes the optimistic .14 crossing."""
from r24_middle import *
from functools import lru_cache
from math import lcm
def cells(k):
 for j,(V,F,_) in enumerate(shapes(k,15)):
  A=list(map(sum,zip(*V)))
  K=[0]*k
  g=0
  for h in range(k+1):
   for J in combinations(range(k),h):
    if 15*sum(A[i] for i in J)<7*sum(A):
     g+=(-1)**h
     for i in J:K[i]+=(-1)**h
  assert g==0
  yield j,V,F,K
@lru_cache(None)
def layers(k,N):
 a=[(0,)*k]
 L=[]
 for m in range(N):
  cur=[]
  ix={}
  prev=[]
  for b in a:
   row=[]
   for i in range(k):
    c=b[:i]+(b[i]+1,)+b[i+1:]
    if c not in ix:ix[c]=len(cur);cur.append(c)
    row.append(ix[c])
   prev.append(row)
  L.append((prev,[(prod(map(factorial,b)),tuple(t+1 for t in b)) for b in a]))
  a=cur
 return L
def series(P,K,N):
 k=len(P)
 w=lcm(*map(sum,P));X=[[x*(w//sum(v)) for x in v] for v in P]
 Y=[max(z)+min(z) for z in zip(*X)]
 D=lcm(*Y)
 Z=[[(y-2*a)*(D//y) for a in v] for v,y in zip(zip(*X),Y)]
 R=Q(max(abs(v) for z in Z for v in z),D)
 B=[2*sum(x*y for x,y in zip(v,K)) for v in X]
 vol=Q(det(P),prod(map(sum,P))*factorial(k-1))
 scale=vol*(2*w)**k/prod(Y)/w
 cut=0
 old=[]
 for m,(prev,info) in enumerate(layers(k,N)):
  if not m:old=[[1] for _ in Z]
  else:
   new=[]
   for j,z in enumerate(Z):
    a=new[-1][:] if j else [0]*len(info)
    for row,val in zip(idx,old[j]):
     for i,v in zip(row,z):a[i]+=v*val
    new.append(a)
   old=new
  val=sum(t*f*sum(x*y for x,y in zip(b,B)) for t,(f,b) in zip(old[-1],info))
  cut=cut*(D*(k+m) if m else 1)+val
  idx=prev
 val=Q(cut*factorial(k-1),D**(N-1)*factorial(k+N-1))
 err=comb(N+k-1,k-1)*R**N/(1-R)**k*Q(sum(map(abs,B)),k)
 return scale*val,scale*err
def run(k,d,N):
 for j,V,F,K in cells(k):
  a=b=0
  for T in tri(V,F,k):
   for P in bisect(T,d):
    x,y=series(P,K,N)
    a+=x;b+=y
  yield j,a-b,a+b

def signed(k,d):
 pos=neg=0
 for j,V,F,K in cells(k):
  a=b=0
  def cut(v):return sum(x*y for x,y in zip(v,K))
  for sign in (1,-1):
   part=clip(V,F,lambda v:sign*cut(v))
   if not part:continue
   low=high=0
   for T in tri(*part,k):
    for P in bisect(T,d):
     H=[Q(sum(v)**k,prod(v)) for v in P]
     vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
     avg=[sum(Q(x,sum(v)) for x,v in zip(col,P)) for col in zip(*P)]
     c=[v/k for v in avg]
     Z=[[Q(x,sum(v))/y-1 for x,y in zip(v,c)] for v in P]
     r=-min(map(min,Z))
     D=[sum(z)**2+sum(t*t for t in z)/(1-r) for z in Z]
     for v,h,z,w in zip(P,H,Z,D):
      x=2*sign*Q(cut(v),sum(v))
      assert x>=0
      lo=vol*(k+1)**k/(k*prod(z+Q(y,sum(v)) for y,z in zip(v,avg)))
      hi=vol*(sum(H)+h)/(k*(k+1))
      hi=min(hi,vol/k*((1-sum(z)/(k+1))/prod(c)+max(H)*(sum(D)+2*w)/(2*(k+1)*(k+2))))
      assert lo<=hi
      low+=x*lo
      high+=x*hi
   if sign>0:pos+=high;a+=low;b+=high
   else:neg+=high;a-=high;b-=low
  yield j,a,b
 pair('six_signs',-neg,pos)
from pathlib import Path
import sys,json
assert __debug__
def quant(a,b):
 S=10**12
 return Q(a*S//1,S),Q(ceil(b*S),S)
P=Path(__file__).with_suffix('.json')
old=json.loads((P.parent/'cb25_centroid.json').read_text())
report={}
def pair(name,l,h):
 a,b=quant(l,h)
 report[name+'_lo']=rat(a)
 report[name+'_hi']=rat(b)
 print(name,float(a),float(b))
 return a,b
j4=[pair('four'+str(j),a,b) for j,a,b in run(4,7,16)]
j6=[pair('six'+str(j),a,b) for j,a,b in signed(6,9)]
tail=pair('tail',-Q(sum(t[4] for t in old['rows'] if t[0]>=8),10**12),Q(sum(t[3] for t in old['rows'] if t[0]>=8),10**12))
def price(name,terms):
 v=[Q(0),Q(0)]
 for c,row in terms:
  v[0]+=min(c*x for x in row)
  v[1]+=max(c*x for x in row)
 return pair(name,*v)
J=price('J',[(1,row) for row in j4+j6+[tail]])
def density(j):return Q(37,20)*(j!=6)+Q(67,10)*(j==10)
net=price('net',[(-density(j),row) for j,row in enumerate(j6)]+[(-Q(37,20),tail)])
both=price('combined',[(1,row) for row in j4]+[(1-density(j),row) for j,row in enumerate(j6)]+[(-Q(17,20),tail)])
fee=Q(400863402,10**10)
need=pair('needed_R',Q(14,100)-both[1],Q(14,100)-both[0])
deficit=pair('deficit',need[0]-fee,need[1]-fee)
def readq(key):
 t=report[key]
 return Q(t['num'],t['den'])
assert all(2*sum(x*y for x,y in zip(v,K))>=0 for j,V,F,K in cells(4) for v in V)
positive=sum(h for l,h in j4)+readq('six_signs_hi')+tail[1]
negative=-readq('six_signs_lo')-tail[0]
print('P,N',float(positive),float(negative),'cap',float(1+(Q(14,100)-fee-positive)/negative))
def margin(cap):return Q(14,100)-fee-positive-(cap-1)*negative
for key,q in [('positive',positive),('negative',negative),('fee',fee),('slack',margin(Q(5571,1000))),('red_slack',margin(Q(5572,1000)))]:report[key]=rat(q)
if '--red-cap' in sys.argv:assert margin(Q(5572,1000))>0,'5.572 exceeds this price'
assert margin(Q(5571,1000))>0>margin(Q(5572,1000))
if '--red' in sys.argv:assert deficit[0]<=0,'full rough allowance still insufficient'
assert deficit[0]>Q(1464,10000000)
doc=dict(framework='Two tests. Uncapped half-level prime-free model, r26_chorus_net limiting amplitudes without tapers. General 5.571 cap on negative free cells only, in CB25 009 comparison. Cell indices include all ordered cells.',rationals=report)
if '--generate' in sys.argv:P.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(P.read_text())
