"""Coarsen cb25_joint on the 23-grid by one-sided rounding in the two parity coordinates."""
from fractions import Fraction as Q
import heapq, json, sys
from pathlib import Path
tables=Path(__file__).resolve().parent
if not (tables/'cb25_joint.py').exists():
    tables=tables.parents[1]/'shared/tables'
sys.path.insert(0,str(tables))
assert __debug__
red='--red' in sys.argv
if red: sys.argv.remove('--red')
from cb25_joint import doc, read, partitions, cycle_weight, rat
Y=list(map(read,doc['multipliers']))[195:]
C=[c for k in (16,15) for c in partitions(k)]
assert len(C)==407 and len(Y)==814
w=[23*cycle_weight(c) for c in C]
g={i:(a+b,a-b,w[i],[i]) for i,(a,b) in enumerate(zip(Y,Y[407:]))}
heap=[]
def offer(i,j):
    x,y,u,_=g[i]
    a,b,v,_=g[j]
    loss=(u+v)*(max(x,a)+max(y,b))-u*(x+y)-v*(a+b)
    heapq.heappush(heap,(float(loss),i,j))
for j in g:
    for i in range(j):offer(i,j)
k=len(g)
while len(g)>(32 if red else 64):
    _,i,j=heapq.heappop(heap)
    if i not in g or j not in g:continue
    x,y,u,l=g.pop(i)
    a,b,v,r=g.pop(j)
    g[k]=(max(x,a),max(y,b),u+v,l+r)
    for h in g:
        if h!=k:offer(h,k)
    k+=1

# Every C of size 15 or 16 has total reference split weight 23*w(C).
# Parity of B averages to zero since B is a permutation of 7 or 8.
assert sorted(i for _,_,_,l in g.values() for i in l)==list(range(407))
cost=A=B=Q(0)
for x,y,u,l in g.values():
    a,b=(x+y)/2,(x-y)/2
    A=max(A,abs(a))
    B=max(B,abs(b))
    for i in l:
        assert a-Y[i]>=abs(b-Y[i+407])
        cost+=w[i]*(a-Y[i])
margin=(read(doc['margin'])-cost)/(A+B)
print(len(g),'cells, millionths rounded down',margin*10**6//1)
assert margin>Q(9717,10000),'coarsened certificate lost the bound'
data=dict(grid=23, order='zero-based complements as in cb25_joint, 16 then 15',
          cells=[sorted(l) for _,_,_,l in g.values()], cost=rat(cost),
          A=rat(A),B=rat(B),lower=rat(margin))
path=Path(__file__).with_suffix('.json')
if '--write-cells' in sys.argv:path.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(path.read_text())
