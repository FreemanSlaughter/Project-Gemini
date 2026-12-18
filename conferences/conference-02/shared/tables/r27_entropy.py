"""Exact local probability duals, barycentric cell signs, log gates and prices."""
from r24_middle import Q,shapes,comb
from pathlib import Path
import json,sys
assert __debug__
def rat(x):
 x=Q(x)
 return dict(num=x.numerator,den=x.denominator)
def read(x):return Q(x['num'],x['den'])
def logpair(x):
 y=(x-1)/(x+1)
 assert 0<=y<1
 a=2*sum(y**(2*j+1)/(2*j+1) for j in range(8))
 return a,a+2*y**17/(17*(1-y*y))
root=Path(__file__).parent
def load(f):return json.loads((root/f).read_text())
doc=load('r27_entropy.json')
tables={row['i']:row for row in doc['duals']}
price=load('r26_chorus_reference.json')['rationals']
def mass(i):return -read(price['six'+str(i)+'_lo'])
xi=15*mass('_signs')
ceilings={}
for i,(V,F,_) in enumerate(shapes(6,15)):
 A=list(map(sum,zip(*V)))
 def weight(x,j):return sum(v for u,v in enumerate(x) if j>>u&1)
 L=[j for j in range(64) if 15*weight(A,j)<7*sum(A)]
 assert len(L)==32
 def K(x):return sum((-1)**j.bit_count()*(2*weight(x,j)-sum(x)) for j in L)
 if min(map(K,V))>=0:continue
 row=tables[i]
 p={j:read(v) for j,v in zip(L,row['primal'],strict=True)}
 assert p[0]==1
 def prob(a,b):return {j:(-1)**(b^j).bit_count() for j in L if b&j==b and a&j==j}
 for a in L:
  for b in L:
   if b&a==b:assert sum(v*p[j] for j,v in prob(a,b).items())>=0
 coef={j:(-2)**j.bit_count() for j in L}
 val=sum(v*p[j] for j,v in coef.items())
 for a,b,x in row['terms']:
  w=read(x)
  assert a in L and b&a==b and w>=0
  for j,v in prob(a,b).items():coef[j]+=w*v
 assert coef[0]==val and all(coef[j]==0 for j in L[1:])
 ceilings[str(i)]=rat(val)
 if val>15:
  assert max(map(K,V))<=0
  xi+=(val-15)*mass(i)
assert len(ceilings)==len(tables)==10
tails=load('r26_giant.json')
for k in [8,10]:
 m=next(r[4] for r in load('cb25_centroid.json')['rows'] if r[0]==k)
 xi+=Q(m,10**12)*max(row[1] for row in tails['rows'][str(k)])
gap=read(tails['margin'])-Q(212,1000)*xi
assert gap>0 and read(tails['margin'])<Q(214,1000)*xi
c=Q(17,100);a=Q(1,2)-c
e=Q(2505,100000);n=e+Q(1,2)
assert 3*e/2 <Q(106,1000)*(n-c)
loss=n*logpair(n/a)[1]-n+a
gain=Q(25,1000)*(Q(3,2)*logpair(Q(3))[0]+logpair(n/(n-c))[0])
assert loss<Q(49,1000)<Q(50,1000)<gain
old=n*logpair(n/Q(32,100))[0]-n+Q(32,100)
assert old>Q(54,1000)
if '--red' in sys.argv:assert all(read(x)<=20 for x in ceilings.values()),'cells 5 and 11'
if '--red-price' in sys.argv:assert read(tails['margin'])>Q(214,1000)*xi,'deficit .214'
if '--red-rate' in sys.argv:assert old<Q(49,1000),'same loss gate fails at 82 percent'
result=dict(ceilings=ceilings,xi=rat(xi),gap=rat(gap),loss_upper=rat(loss),gain_lower=rat(gain),red_loss_lower=rat(old))
if '--make' in sys.argv:
 doc['result']=result
 (root/'r27_entropy.json').write_text(json.dumps(doc,indent=1)+'\n')
assert result==doc['result']
print('PASS',len(ceilings),'duals + primal witnesses',xi,gap)
