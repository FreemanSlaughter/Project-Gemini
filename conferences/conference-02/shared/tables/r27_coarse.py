"""Local giant projection on companion coarsenings. --red adds one refinement."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
import sys,json
assert __debug__
A=(23,25,44,46,47,70)
B=(23,24,25,44,46,93)
def normal(L):return tuple(sorted(L))
def coarse(L):
 if not L:
  yield ();return
 a,*tail=L
 for x in coarse(tail):
  yield normal((a,)+x)
  for i,t in enumerate(x):
   yield normal(x[:i]+(t+a,)+x[i+1:])
from functools import lru_cache
def subsets(L):
 for r in range(len(L)+1):yield from combinations(L,r)
def free(L):
 return all(sum(T)<119 or sum(T)>136 for T in subsets(L))
def sign(L):return (-1)**len(L)
@lru_cache(None)
def P(T,box):
 def m(v):
  r=Q(1,8) if box else (1 if v in (47,70) else 0)
  return sum(x==v or abs(x-v)<r for x in T)
 return 1+m(25)*(m(70)+m(47)*(m(23)+m(44)+m(46))-2)
@lru_cache(None)
def coeff(T,box):
 return sum(sign(T)*sign(S)*max(-1,min(1,P(S,box))) for S in subsets(T))
def density(L,box=False):
 assert sum(L)==255
 return 1+sign(L)*sum(coeff(T,box) for T in subsets(L) if 2*sum(T)<255)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def split(x):return normal((23,25,44,46,x,117-x))
def test(L,box):
 grid=list(coarse(L))
 assert len(grid)==203 and free(L)
 for X in grid:
  assert 0<=density(X,box)<=4 and density(X,box)==1+sign(X)*P(X,box)
  assert all(abs(P(T,box))<=1 for T in subsets(X) if 2*sum(T)<255)
 return set(grid)
rows=test(A,True)|test(B,True)
assert 6*Q(1,64)<Q(1,8)<1-6*Q(1,64)
hist=Counter(density(X,True) for X in rows)
assert hist=={0:134,1:12,2:114,4:1}
samples=[]
# Fixed core. Endpoints and one midpoint of every integer interval.
for i in range(34,118):
 x=Q(i,2)
 L=split(x)
 assert free(L)==(23<x<25 or 46<x<48)
 if not free(L):continue
 test(L,False)
 assert density(L)==(4 if x>46 else 0)
 samples.append([rat(x),rat(density(L))])
assert density(A)==4 and density(B)==0 and density((255,))==0
assert density((23,25,44,46,117))==2
bad=(23,25,31,39,44,46,47)
assert density(bad)==density(bad,True)==-1
if '--red' in sys.argv:assert density(bad)>=0,'refining 70 into 31 + 39 costs one negative unit'
print(json.dumps(dict(scope='Local coarsenings and all giant lists. Signed projection only. No global law.',
 rows=[dict(L=X,density=rat(density(X,True))) for X in sorted(rows)],
 histogram=hist,fixed_core_samples=samples,red=dict(L=bad,density=rat(density(bad)))),indent=1))
