"""Verify by integer arithmetic. --red uses the excluded pair 23 and 47."""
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
assert len(c)==len(doc['coeff'])==283 and D>0
assert all(1<=len(t)<=3 and tuple(sorted(t))==t and t[0]>0 and sum(t)<=118 for t in c)
def P(L):
 if 0 in L:return (-1)**L.count(0)*P(tuple(x for x in L if x))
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
def basis(a,b):
 S={(a+b,)}
 for i in (a-1,a):
  for j in (b-1,b):
   for x in range(i//2+1):
    for y in range(j//2+1):
     S.add(normal((x,i-x,y,j-y)))
 for n in range(a+b-1,a+b+2):
  for x in range(a+1):
   for y in range(min(b,n-x)+1):
    S.add(normal((x,y,n-x-y)))
 for n in (a+b-1,a+b):
  for x in range(n//2+1):S.add((x,n-x))
 return set(tuple(x for x in t if x) for t in S)
def extend(Z,L,a,b):
 T=tuple(x for x in L if x not in (a,b))
 for X in sorted(basis(a,b)):
  Z.update(coarse(normal(X+T)))
  if coarse.cache_info().currsize>4000:coarse.cache_clear()
def cover():
 Z=set()
 for L in (A,B):
  for i,m in enumerate(L):
   T=L[:i]+L[i+1:]
   for n in [m,m-1]:
    for x in range(n//2+1):
     Z.update(coarse(normal(T+((x,n-x) if x else (n,)))))
  for j in (25,44,46):extend(Z,L,23,j)
 return Z
assert score(A)==4*D and score(B)==score((255,))==0
from math import comb
old=normal((1,22,19,25,25,46,47,70))
bad=normal((1,22,23,24,25,44,46,70))
assert all(abs(P(t))<=D for k in range(9) for t in combinations(bad,k) if sum(t)<=127)
assert score(bad)<0
lo,hi,e=Q(39,100),Q(41,100),Q(4,25)
assert hi+e<1 and e<lo and 2*hi+e<1 and 3*(1-lo)+e<2
assert Q(255,2)-8*(1-lo)-e>118 and Q(255,513)+hi<1
for t in range(13):
 assert score((0,)*t+A)==4*D and score((0,)*t+B)==0
 assert sum(comb(t,k)*(-1)**(t-k)*P((0,)*k) for k in range(t+1))==(-2)**t*D
tiny=1-sum(comb(513,k)*(-2)**k for k in range(257))
assert tiny<0
soft=1-sum(comb(513,k)*Q(-2,3)**k for k in range(257))
assert soft<0 and Q(1275,10)<217*Q(59,100)
for t in range(13):
 assert sum(comb(t,k)*(-1)**(t-k)*Q(1,3)**k for k in range(t+1))==Q(-2,3)**t
 for x in (0,4):
  assert 0<=1+Q(-1,3)**t*(x-1)<=4
if '--red-soft' in sys.argv:assert soft>=0,'soft extension fails at 513'
if '--red' in sys.argv:assert score(bad)>=0,'splitting 23 and 47 together fails'
if '--red-tiny' in sys.argv:assert tiny>=0,'513 equal small parts fail'
result=dict(cover=1800534,at_A=rat(score(A)),at_B=rat(score(B)),old_red=rat(score(old)),new_red=rat(score(bad)),tiny_density=rat(tiny*D),soft_density=rat(soft*D),bias_lo=rat(lo*D),bias_hi=rat(hi*D),tolerance=rat(e*D))
assert result==doc['result']
Z=cover()
assert len(Z)==result['cover'] and old in Z and bad not in Z
assert all(0<=score(L)<=(2 if L[-1]>=127 else 4)*D for L in Z)
print('PASS',len(Z),len(c),result['old_red'],result['new_red'])
