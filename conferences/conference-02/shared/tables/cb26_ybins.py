"""Refine cb26_bins by visible merged size. --red forgets size."""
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
from collections import defaultdict
scale=2
tab=defaultdict(lambda:[Q(0)]*(grid//2))
cell=list(shapes(6,15))
for row in data['solved']:
 V,F,_=cell[row['cell']]
 high=row['high_triples']
 deg=[10-sum(i in T for T in high) for i in range(6)]
 weights={tuple(p):Q(w['num'],w['den']) for p,w in zip(data['pairs'],row['weights'])}
 if row["cell"]==10:
  weights={p: Q(1,8) if w==Q(5,16) else Q(7,16) for p,w in weights.items()}
 for T in high: assert sum(weights[p] for p in combinations(T,2))==1
 for (a,b),w in weights.items():
  if not w:continue
  d=sum(a in T and b in T for T in high)
  assert d>0
  def h(v,j):return grid*v[a]-j*(v[a]+v[b])
  def g(v,u):return scale*15*(v[a]+v[b])-u*sum(v)
  assert min(h(v,1) for v in V)>0
  for u in range(2*scale,7*scale):
   if max(g(v,u) for v in V)<=0 or min(g(v,u+1) for v in V)>=0: continue
   D=clip(*clip(V,F,lambda v:g(v,u)),lambda v:-g(v,u+1))
   for j in range(1,grid//2):
    if max(h(v,j) for v in D[0])<=0 or min(h(v,j+1) for v in D[0])>=0:continue
    C=clip(*clip(*D,lambda v:h(v,j)),lambda v:-h(v,j+1))
    tab[d,u][j]+=w*w*sum(price(t) for t in tri(*C,6))
def cost(d,row):
 S=sum(sq(up(m)*up(logup(Q((j+1)*(grid-j),j*(grid-j-1))))) for j,m in enumerate(row) if m)
 return S*S*(2 if d==1 else 1)
total=sum(cost(d,row) for (d,u),row in tab.items())
red=sum(cost(d,list(map(sum,zip(*(v for (i,u),v in tab.items() if i==d))))) for d in range(1,5))
limit=Q(8382,10**6)
assert (red if '--red' in sys.argv else total)<limit**2<red, 'forgetting merged size loses .008382'
print(json.dumps(dict(scope='cb26_bins weights and domain, visible size bins u=floor(30*y) in unit coordinates, d high pairs',
 grid=grid,scale=scale,rows=[dict(d=d,u=u,mass_atto={j:ceil(m*10**18) for j,m in enumerate(row) if m},squared=rat(cost(d,row))) for (d,u),row in sorted(tab.items())],
 squared_total=rat(total),upper=rat(limit),red_squared=rat(red)),indent=1))
