"""Exact local one-split certificate. --red also splits 23 and 46 together."""
from pathlib import Path
import json,sys
from fractions import Fraction as Q
assert __debug__
from itertools import combinations
from collections import Counter
from functools import lru_cache
A=(23,25,44,46,47,70)
B=(23,24,25,44,46,93)
def normal(L):return tuple(sorted(L))
@lru_cache(None)
def coarse(L):
 if not L:return {()}
 a,*tail=L
 r=set()
 for x in coarse(tuple(tail)):
  r.add(normal((a,)+x))
  for i,t in enumerate(x):
   r.add(normal(x[:i]+(t+a,)+x[i+1:]))
 return r
def split(L,i,j):return normal(L[:i]+L[i+1:]+(j,L[i]-j))
def sg(L):return (-1)**len(L)
path=Path(__file__).with_suffix('.json')
def rat(n):
 x=Q(n,D)
 return dict(num=x.numerator,den=x.denominator)
def subs(L):
 for j in range(len(L)+1):yield from combinations(L,j)
data=json.loads(path.read_text())
coeff=data['coeff']
D=data['denominator']
def get(q):
 v=Q(q['num'],q['den'])*D
 assert v.denominator==1
 return int(v)
assert D==2229371195400
c={tuple(r['parts']):get(r['value']) for r in coeff}
assert len(c)==len(coeff)==153 and all(t==normal(t) and min(t)>0 and sum(t)<=118 and 1<=len(t)<=3 for t in c)
@lru_cache(None)
def P(L):
 if 0 in L:return 0
 return D+sum(c.get(T,0) for k in (1,2,3) for T in combinations(L,k))
def score(L):return D+sg(L)*P(L)
def grid(X,i):
 return set().union(*(coarse(split(X,i,j)) for j in range(1,X[i]//2+1)))
sets=[grid(X,i) for X in (A,B) for i in range(6)]
Z=set.union(*sets)
assert len(Z)==28938 and score(A)==4*D and score(B)==score(split(A,5,31))==0
assert score((255,))==0
assert all(0<=score(L)<=4*D for L in Z)
small={T for L in Z for T in subs(L) if sum(T)<=128}
assert max(abs(P(T)) for T in small)<=D
# All zero-padded rows have P=0. A merge that absorbs zero restores an original coarsening.
assert all(coarse(X)<=Z for X in (A,B))
assert max(map(sum,c))+1<127
bad=(1,2,21,25,44,45,47,70)
assert normal(A)==normal((2+21,25,44,1+45,47,70))
assert all(abs(P(t))<=D for t in subs(bad) if sum(t)<=127)
assert score(bad)==-68861867105
if '--red' in sys.argv:assert score(bad)>=0,'two simultaneous splits lose nonnegativity'
doc=dict(scope='All coarsenings of any ONE split of either companion. No global positivity.',
 A=A,B=B,denominator=D,coeff=coeff,counts=[len(z) for z in sets],distinct=len(Z),
 nlow=len(small),n128=sum(sum(t)==128 for t in small),
 at_A=rat(score(A)),at_B=rat(score(B)),split_31_39=rat(score(split(A,5,31))),
 red_parts=bad,red_score=rat(score(bad)))
assert json.loads(path.read_text())==json.loads(json.dumps(doc))
print(len(Z),len(small),doc['n128'],doc['red_score'])
