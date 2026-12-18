"""Verify by integer arithmetic. --red changes the second split from 46 to 25."""
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as Q
import sys,json
assert __debug__
path=Path(__file__).with_suffix('.json')
doc=json.loads(path.read_text())
D=doc['denominator']
def rat(x):
 v=Q(x,D)
 return dict(num=v.numerator,den=v.denominator)
def read(q):
 v=D*Q(q['num'],q['den'])
 assert v.denominator==1
 return v.numerator
c={tuple(r['parts']):read(r['value']) for r in doc['coeff']}
assert len(c)==len(doc['coeff'])==248 and D>0
assert all(1<=len(t)<=3 and tuple(sorted(t))==t and t[0]>0 and sum(t)<=118 for t in c)
def P(L):
 if 0 in L:return 0
 return D+sum(c.get(t,0) for j in range(1,4) for t in combinations(L,j))
def score(L):return D+(-1)**len(L)*P(L)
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
def basis():
 S={(69,)}
 for a in (22,23):
  for b in (45,46):
   for x in range(a//2+1):
    for y in range(b//2+1):
     S.add(normal((x,a-x,y,b-y)))
 for n in (68,69,70):
  for x in range(24):
   for y in range(min(46,n-x)+1):
    S.add(normal((x,y,n-x-y)))
 for n in (68,69):
  for x in range(n//2+1):S.add((x,n-x))
 return set(tuple(x for x in t if x) for t in S)
def cover():
 Z=set()
 for L in (A,B):
  for i,m in enumerate(L):
   T=L[:i]+L[i+1:]
   for n in [m,m-1]:
    for x in range(n//2+1):
     Z.update(coarse(normal(T+((x,n-x) if x else (n,)))))
  T=tuple(x for x in L if x not in (23,46))
  for X in sorted(basis()):
   Z.update(coarse(normal(X+T)))
   if coarse.cache_info().currsize>6000:coarse.cache_clear()
 return Z
Z=cover()
assert len(basis())==2299 and all(0<=score(L)<=(2 if L[-1]>=127 else 4)*D for L in Z)
assert score(A)==4*D and score(B)==score((255,))==0
old=normal((2,21,25,44,1,45,47,70))
assert old in Z
bad=normal((1,22,1,24,44,46,47,70))
assert all(abs(P(t))<=D for k in range(9) for t in combinations(bad,k) if sum(t)<=127)
assert score(bad)==-203395566195345572494166415
if '--red' in sys.argv:assert score(bad)>=0,'splitting 23 and 25 together fails'
result=dict(cover=len(Z),at_A=rat(score(A)),at_B=rat(score(B)),old_red=rat(score(old)),new_red=rat(score(bad)))
print(result)
assert result==doc['result']
