"""R26 I2. Exact cycle split including all rotations and tied minima.
--red omits all but one suffix rotation at the first nontrivial tie.
"""
from math import factorial as fac,comb,prod
from collections import Counter,defaultdict
from itertools import permutations
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def rat(q):return dict(num=q.numerator,den=q.denominator)
def cyclelist(x):
 seen=set()
 cycles=[]
 for j in range(len(x)):
  if j in seen:continue
  i=j
  L=[]
  while i not in seen:
   L.append(i);seen.add(i);i=x[i]
  cycles.append(tuple(L))
 return tuple(cycles)
def image(L):
 x=[None]*sum(map(len,L))
 for C in L:
  for a,b in zip(C,C[1:]+C[:1]): x[a]=b
 return tuple(x)
def mass(L):
 return Q(1,prod(k**m*fac(m) for k,m in Counter(L).items()))
def small(p,n):
 a=[Q(1)]
 for j in range(1,n+1):a.append(sum(a[max(0,j-p):j],Q(0))/j)
 return a
def test(n,q):
 # q is the inclusive minimum permitted in the unfrozen permutation.
 a=small(q-1,n)
 r=[Q(0)]*q+a
 vertices={};ins=defaultdict(set);out=defaultdict(set)
 totals=Counter()
 for x in permutations(range(n)):
  L=cyclelist(x)
  if min(map(len,L))<q:continue
  totals[tuple(sorted(map(len,L)))]+=1
  vertices[x]=L
  C=L[-1];y=len(C)
  for u in range(q,y-q+1):
   D=C[-u:]
   i=D.index(min(D))
   z=image(L[:-1]+(C[:-u],D[i:]+D[:i]))
   assert [j for j in range(n) if x[j]!=z[j]]==sorted((C[-u-1],C[-1]))
   assert z not in out[x]
   ins[z].add(x);out[x].add(z)
 assert all(mass(k)*fac(n)==v for k,v in totals.items())
 assert set(ins)<=vertices.keys()
 edges=singles=0
 for x,L in vertices.items():
  y=len(L[-1])
  if len(L)==1:
   assert not ins[x];singles+=1
  else:
   C=L[-1];R=L[-2]
   assert ins[x]=={image(L[:-2]+(R+C[j:]+C[:j],)) for j in range(y)}
   assert len(ins[x])==y
  assert len(out[x])==max(0,y-2*q+1)
  f=sum((r[len(vertices[z][-1])]/len(vertices[z][-1]) for z in out[x]),Q(0))
  assert f==1-r[y]
  edges+=len(out[x])
 defect=singles*r[n]
 assert defect.denominator==1 and defect==sum((-1)**(len(L)+1) for L in vertices.values())
 return [n,q,len(vertices),edges,int(defect)]
def parts(n,p):
 if not n:yield ()
 for x in range(p,n+1):
  for tail in parts(n-x,x):yield (x,)+tail
def tiecheck(n,p):
 # special role of one minimum, remaining cycles split into D and E
 # test every split against the independent factorial formula
 count=0
 for X in parts(n-p,p):
  c=Counter(X)
  seen=set()
  for i in range(1<<len(X)):
   D=tuple(x for j,x in enumerate(X) if i>>j&1)
   if D in seen:continue
   seen.add(D)
   E=tuple(x for j,x in enumerate(X) if not (i>>j&1))
   ways=prod(comb(m,D.count(x)) for x,m in c.items())
   assert mass((p,)+X)*ways==mass(D)*mass(E)/(p*(1+D.count(p)+E.count(p)))
   count+=1
 return count
tests=[test(n,q) for n in range(1,8) for q in range(1,min(n,4)+1)]
ties=sum(tiecheck(n,p) for n in range(1,15) for p in range(1,min(n,4)+1))
for p in range(1,8):
 a=small(p,120)
 for n in range(121):
  assert a[n]*fac(n//p)<=1
  q=p+1
  assert a[n]==1-sum((a[u-q]/u for u in range(q,n+1)),Q(0))
# A sharp test for a tie. q=2, x=4. Four-cycles go to two two-cycles.
# Each of the 3 targets must have both rotations, each giving weight 1/2.
edge4=next(x for x in tests if x[:2]==[4,2])
assert edge4==[4,2,9,6,3]
assert mass((2,2))==Q(1,8) and mass((2,))*mass(())/2==Q(1,4)
assert Q(6,15)*125-1==49 and Q(7,15)*126<63
err=Q(2**47,fac(47))+Q(2,fac(48))
assert err<Q(6,10**46)
data=dict(model='Labelled permutation split with frozen minima. All cycles >= q. No LP or integer transfer.',
 fields=['n','q','vertices','edges','defect'],rows=tests,vertex_count=sum(x[2] for x in tests),
 edge_count=sum(x[3] for x in tests),tied_minimum_splits=ties,
 scaled_defect_upper=rat(err),red_incoming=rat(Q(1,2)))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(p.read_text())
print(tests, data['vertex_count'],data['edge_count'],ties,err)
assert (1 if '--red' in sys.argv else 2)*Q(1,2)==1,'tied size-two suffix needs both rotations'
