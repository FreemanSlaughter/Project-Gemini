"""Shared triple perturbations and cancellation by five-part neighbors.
--red drops the merge of 47 and 70.
"""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json,sys
assert __debug__
A=(23,25,44,46,47,70)
B=(23,25,44,46,24,93)
L=tuple((i,) for i in range(6))
def subsets(row):
 return [T for k in range(len(row)+1) for T in combinations(row,k)]
def weight(X,T):return sum(X[i] for block in T for i in block)
def projection(X,row):
 assert weight(X,row)==255
 assert all(weight(X,T)<119 or weight(X,T)>136 for T in subsets(row))
 e=Counter()
 for S in subsets(row):
  if weight(X,S)>=119:continue
  for T in subsets(S):
   e[tuple(sorted(T))]+=(-1)**(len(S)-len(T))
 assert sum(e.values())==1
 return Counter({t:v for t,v in e.items() if v})
def merge(p):return tuple(b for b in L if b[0] not in p)+(p,)
def sign(row):return (-1)**len(row)
def rat(i):return dict(num=i,den=1)
def delta(T):
 return dict(zip(combinations((23,25,44,46),3),(2,2,-1,-1))).get(T,0)
def density(X,row):
 return 1+sign(row)*(1+sum(v*delta(tuple(sorted(weight(X,(b,)) for b in t))) for t,v in projection(X,row).items()))
def data(c):
 return [dict(blocks=t,coefficient=rat(v)) for t,v in sorted(c.items()) if v]
def scale(X):
 return sum(sign(T)*(2*weight(X,T)-255) for T in subsets(L) if weight(X,T)<119)
assert (scale(A),scale(B))==(-142,12)
assert all(0<=2+d<=4 for d in (2,2,-1,-1))
assert density(A,L)==4 and density(B,L)==0
assert density(A,merge((4,5)))==density(B,merge((4,5)))==-2
defects=[(0,2),(0,3),(1,2),(1,3),(2,3),(4,5)]
triples=[t for t in combinations(range(6),3) if sum(A[i] for i in t)<119]
def covers(S):return [sum(not set(t).intersection(p) for p in S) for t in triples]
assert len(triples)==10 and covers(defects)==[1]*10
assert all(sum(A[i] for i in p)<119 for p in combinations(range(6),2))
assert all(not all(v==1 for v in covers(S)) for k in range(6) for S in combinations(combinations(range(6),2),k))
def residual(S):
 c=projection(A,L)
 for p in S:c.subtract(projection(A,merge(p)))
 return {t:v for t,v in c.items() if v}
def rank(c):return max(map(len,c))
c=residual(defects)
red=residual(defects[:-1])
assert rank(c)==2 and rank(red)==3
norm=sum(abs(v) for t,v in c.items() if t)
assert density(A,L)-2+sum(density(A,merge(p)) for p in defects)==0
doc=dict(scope='Exact labelled shapes only. Independent giant values with a zero prime row. No completion law asserted.',
 A=A,B=B,delta=[2,2,-1,-1],shared=[t for t in combinations(A[:4],3)],projected=[4,0,-2],
 merges=defects,low_triples=triples,multiplicities=covers(defects),residual=data(c),norm=norm,
 red_triples=data({t:v for t,v in red.items() if len(t)==3}))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==json.loads(json.dumps(doc))
print('orders',rank(c),rank(red),'norm',norm,'merges',[density(A,merge(p)) for p in defects],'constant',c.get(()),'red triples',len(doc['red_triples']))
if '--red' in sys.argv:assert rank(red)<=2,'omitting (47,70) leaves an uncancelled triple'
