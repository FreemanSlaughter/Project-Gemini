"""Ten R26 negative six-part cells. Exact cancellation and ordinary reverse mass.
--red cuts the log-envelope ceiling to .566 (fails the bound, no sharpness claim).
"""
from pathlib import Path
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists(): root=Path('../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import shapes, Q, combinations
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
def logbounds(r):
 z=(r-1)/(r+1)
 assert 0<=z<1
 s=2*sum(z**i/i for i in range(1,33,2))
 return s,s+2*z**33/(33*(1-z*z))
P=list(combinations(range(6),2))
third=Q(1,3)
def choose(i,d):
 if not d:return Q(0)
 if i==1:return [0,Q(1,25),third,2*third-Q(1,25),third][d]
 if i==5:return Q(1,25) if d in (1,3) else Q(23,25)
 if i==10:return Q(5,16) if d==1 else Q(11,32)
 return third
ids=[i for k,i,_,_ in json.loads((root/'r26_fit.json').read_text())['cells'] if k==6]
solved=[];blocked=[];ranges=[]
for i,(V,_,_) in enumerate(shapes(6,15)):
 if i not in ids:continue
 A=list(map(sum,zip(*V)))
 def high(t):
  h=2*sum(A[j] for j in t)>sum(A)
  for v in V:
   assert 15*sum(v[j] for j in t)>=8*sum(v) if h else 15*sum(v[j] for j in t)<=7*sum(v)
  return h
 highs=[p for p in P if high(p)]
 triples=[t for t in combinations(range(6),3) if high(t)]
 assert len(triples)==10 and not any(high([j]) for j in range(6))
 if highs:
  # The complement of H is a low four-set. It forces w(H)=1.
  # Disjoint p introduce a unique fused low triple. Incident p != H
  # share a high triple with H so must also have zero weight.
  H=highs[0]
  other=next(t for t in triples if not set(H)<=set(t))
  for p in P:
   if p==H:continue
   if set(H)&set(p):assert tuple(sorted(set(H)|set(p))) in triples
   else:assert sum(A[j] for j in range(6) if j not in H)*15<7*sum(A)
  blocked.append(dict(cell=i,high_pair=H,missed_high_triple=other))
  continue
 w={}
 for p in P:
  d=sum(set(p)<=set(t) for t in triples)
  w[p]=choose(i,d)
  if not w[p]:continue
  a,b=p
  r=[Q(v[b],v[a]) for v in V]
  ranges.append((d,min(r),max(r),w[p]))
 covers=[sum(w[p] for p in combinations(t,2)) for t in triples]
 assert covers==[1]*10
 assert sum(w.values())<=Q(155,32)
 solved.append(dict(cell=i,high_triples=triples,outgoing=rat(sum(w.values())),weights=[rat(w[p]) for p in P]))
assert len(solved)==len(blocked)==5
bounds=[]
for d in range(1,5):
 points=sorted({x for j,a,b,w in ranges if j==d for x in (a,b)})
 parts=[];lo=hi=Q(0)
 for l,r in zip(points,points[1:]):
  w=max([w for j,a,b,w in ranges if d==j and a<=l and b>=r]+[Q(0)])
  if w==0:continue
  times=2 if d==1 else 1
  a,b=logbounds(r/l)
  lo+=times*w*a;hi+=times*w*b
  parts.append(dict(left=rat(l),right=rat(r),weight=rat(w)))
 bounds.append(dict(high_pairs=d,slots=times,pieces=parts,lower=rat(Q(lo*10**9//1,10**9)),upper=rat(Q(ceil(hi*10**9),10**9))))
print([(x['high_pairs'],x['lower'],x['upper']) for x in bounds])
assert all(Q(x['upper']['num'],x['upper']['den'])<Q(567,1000) for x in bounds)
last=bounds[-1]['lower']
assert Q(last['num'],last['den'])>Q(566,1000)
data=dict(scope='R26 fit cell indices. Nonnegative one-pair weights in labelled coordinates. Ordinary incoming mass on the five successful cells only. No W or remainder bound assumed.',pairs=P,solved=solved,blocked=blocked,bounds=bounds)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(p.read_text())==json.loads(json.dumps(data))
if '--red' in sys.argv:assert Q(last['num'],last['den'])<Q(566,1000),'four-high-pair envelope exceeds .566'
