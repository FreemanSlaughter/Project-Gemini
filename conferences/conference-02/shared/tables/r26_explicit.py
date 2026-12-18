"""Check the canonical suffix transposition, for each labelled permutation.
--red replaces the qth-minimum convention by minimum-first."""
import json,sys
from pathlib import Path
from math import factorial as fac
from itertools import permutations
assert __debug__
def cyclelist(x,q,bad=False):
 seen=set()
 cycles=[]
 for j in range(len(x)):
  if j in seen:continue
  L=[]
  while j not in seen:
   L.append(j);seen.add(j);j=x[j]
  if len(L)<q:return None
  h=0 if bad else q-1
  cycles.append(tuple(L[-h:]+L[:-h]))
 return tuple(cycles)
def image(L):
 x=[None]*sum(map(len,L))
 for C in L:
  for a,b in zip(C,C[1:]+C[:1]): x[a]=b
 return tuple(x)
def rule(L,q):
 C=L[-1]
 # Right-to-left minima among letters after position q (one-based)
 stops=[];m=None
 for i in reversed(range(q,len(C))):
  if m is None or C[i]<m:
   stops.append(i+1);m=C[i]
 stops.append(q)
 for r,l in zip(stops,stops[1:]):
  if r-l>=q:
   return L[:-1]+(C[:r-q],C[r-q:])
 if len(L)>1:return L[:-2]+(L[-2]+C,)
 return L
rows=[]
for n in range(1,9):
 for q in range(1,min(n,5)+1):
  fixed=cut=join=0
  for x in permutations(range(n)):
   L=cyclelist(x,q)
   if not L:continue
   R=rule(L,q)
   y=image(R)
   assert cyclelist(y,q)==R
   assert rule(R,q)==L
   if x==y:
    assert len(L)==1;fixed+=1
   else:
    assert sum(i!=j for i,j in zip(x,y))==2
    assert abs(len(L)-len(R))==1
    cut+=len(L)<len(R);join+=len(L)>len(R)
  a=[1]
  for i in range(1,n-q+1):
   a.append(sum(fac(i-1)//fac(i-j)*a[i-j] for j in range(1,min(i+1,q))))
  assert fixed*fac(n-q)==fac(n-1)*a[n-q] and cut==join
  rows.append([n,q,fixed,cut,join])
# Wrong rotation on the two two-cycles (0 1), (2 3) for q=2.
x=(1,0,3,2);q=2
def apply(x,bad):
 return image(rule(cyclelist(x,q,bad),q))
y=apply(x,True);z=apply(y,True)
print('control',x,y,z)
assert z!=x
doc=dict(model='Canonical suffix transposition, all cycles of length at least q. Labelled permutations.',
 fields=['n','q','fixed','cut','join'],rows=rows,vertices=sum(sum(row[2:]) for row in rows),red=[list(x),list(y),list(z)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
print(rows,doc['vertices'])
assert apply(apply(x,'--red' in sys.argv),'--red' in sys.argv)==x,'minimum first is not involutory'
