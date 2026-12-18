"""Incompatible split bins for the cb26_bins weights and cumulative prices."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from math import ceil,isqrt
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists():root=Path('../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import shapes
D=json.loads((root/'cb26_bins.json').read_text())
R=json.loads((root/'cb26_routes.json').read_text())
def rat(x):return dict(num=x.numerator,den=x.denominator)
def read(w):return Q(w['num'],w['den'])
def sqrtup(x):
 return Q(1+isqrt(x.numerator*10**30//x.denominator),10**15) if x else Q(0)
def logup(r):
 z=(r-1)/(r+1)
 assert 0<z<1
 return 2*sum(z**i/i for i in range(1,16,2))+2*z**17/(17*(1-z*z))
assert D['grid']==128
V=[v for v,_,_ in shapes(6,15)]
edges=[]
for row in R['solved']:
 i=row['cell']
 hi=row['high_triples']
 for a,b in R['pairs']:
  assert all(15*(v[a]+v[b])<=7*sum(v) for v in V[i])
  d=sum(a in t and b in t for t in hi)
  if d not in (2,4):continue
  z=[p for p in range(6) if p not in (a,b)]
  rank=sum(sorted((a,j,k)) in hi for j,k in combinations(z,2))
  vals=[Q(v[a],v[a]+v[b]) for v in V[i]]
  lo,up=min(vals),max(vals)
  if rank==3:assert lo>=Q(56,128)
  else:assert rank<3 and up<=Q(55,128)
  edges.append(dict(cell=i,pair=[a,b],d=d,rank=rank,lo=rat(lo),hi=rat(up)))

total=Q(0)
prices=[]
for d in range(1,5):
 M=D['bins'][str(d)]
 assert len(M)==64 and M[0]==0
 u=[Q(0)]+[sqrtup(Q(M[j],10**18)*logup(Q((j+1)*(128-j),j*(127-j)))) for j in range(1,64)]
 if d in (2,4):
  assert M[55]==0
  cap=6 if d==2 else 7
  offset=128//cap-1+int('--red' in sys.argv)
  assert cap*(offset+1)<=128,'the band gap no longer separates the two groups'
  start=56-offset
  last=40 if d==2 else 44
  blocks=[(u[j],u[j+offset]) for j in range(start,last)]
  A,B=sum(u[last:55]),sum(u[last+offset:])
  assert A>0 and B>0
  for j in range(last,55):
   assert sum(u[last:j+1])*B<=sum(u[last+offset:j+1+offset])*A
  blocks.append((A,B))
  price=(sum(u[:start])+sum(sqrtup(a*a+b*b) for a,b in blocks))**2
 else:price=read(D['squared_by_d'][d-1])
 total+=price
 prices.append(rat(price))
 print(d, float(price))
print('total',float(total), 'norm',float(total)**.5)
assert total<Q(8037,10**6)**2
doc=dict(scope='Continuum reciprocal measures on the five cells and weights of cb26_bins.json. Pair disjoint bins with offsets 20 and 17 for d=2,4 and pool tails from 40 and 44 respectively.',edges=edges,by_d=prices,total=rat(total))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
