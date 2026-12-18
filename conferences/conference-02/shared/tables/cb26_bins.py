"""Continuum weighted reverse merges. --red restores original cell 10."""
from pathlib import Path
from math import isqrt
import sys,json
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists():root=Path('../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import Q,combinations,shapes,clip,tri,det,prod,ceil,bisect
def rat(x):return dict(num=x.numerator,den=x.denominator)
def logup(r):
 z=(r-1)/(r+1)
 assert 0<z<1
 return 2*sum(z**i/i for i in range(1,16,2))+2*z**17/(17*(1-z*z))
def up(q):return Q(ceil(10**18*q),10**18)
def sq(q):return Q(1+isqrt(q.numerator*10**28//q.denominator),10**14) if q else Q(0)
data=json.loads((root/'cb26_routes.json').read_text())
k=6
grid=128
D={d:[Q(0)]*(grid//2) for d in range(1,5)}
def price(C):
 H=[Q(sum(v)**6,prod(v)) for v in C]
 L=[Q(2*sum((deg[i]-4)*v[i] for i in range(6)),sum(v)) for v in C]
 assert min(L)>=0
 vol=Q(det(C),prod(sum(v) for v in C)*120)
 a=sum(L)
 return vol*(sum(H)*(a*a+sum(x*x for x in L))+2*sum(h*x*(a+x) for h,x in zip(H,L)))/336
cell=list(shapes(6,15))
for row in data['solved']:
 V,F,_=cell[row['cell']]
 high=row['high_triples']
 deg=[10-sum(i in T for T in high) for i in range(6)]
 weights={tuple(p):Q(w['num'],w['den']) for p,w in zip(data['pairs'],row['weights'])}
 if row["cell"]==10 and "--red" not in sys.argv:
  weights={p: Q(1,8) if w==Q(5,16) else Q(7,16) for p,w in weights.items()}
 for T in high: assert sum(weights[p] for p in combinations(T,2))==1
 for (a,b),w in weights.items():
  if not w:continue
  d=sum(a in T and b in T for T in high)
  assert d>0
  def h(v,j):return grid*v[a]-j*(v[a]+v[b])
  for j in range(1,grid//2):
   if max(h(v,j) for v in V)<=0 or min(h(v,j+1) for v in V)>=0:continue
   cell1=clip(V,F,lambda v:h(v,j))
   C=clip(*cell1,lambda v:-h(v,j+1))
   D[d][j]+=w*w*sum(price(t) for t in tri(*C,6))
assert all(all(y==0 for y in x[:4]) for x in D.values())
cost=[]
for d,row in D.items():
 S=sum(sq(up(mass)*up(logup(Q((j+1)*(grid-j),j*(grid-j-1))))) for j,mass in enumerate(row) if mass)
 cost.append(S*S*(2 if d==1 else 1))
total=sum(cost)
assert total<Q(898,100000)**2,'cell 10 original weights miss the .00898 certificate'
print(json.dumps(dict(scope="Five all-pair-low negative cells. W-weighted pushforward in ordinary continuum reciprocal measure. Input cb26_routes.json with cell 10 changed.",grid=grid,
  cell10_by_d={"1":rat(Q(1,8)),"4":rat(Q(7,16))},mass_units="1e-18 rounded up, by d then bin index",
  bins={d:[ceil(m*10**18) for m in row] for d,row in D.items()},squared_by_d=list(map(rat,cost)),squared_total=rat(total),norm_upper=rat(Q(898,100000))),indent=1))
