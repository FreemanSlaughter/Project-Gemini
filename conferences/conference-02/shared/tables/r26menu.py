"""Full split discrepancy lower certificates. Run beside r23_caustic_verify."""
from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
from fractions import Fraction as Q
from math import comb,prod
from collections import Counter
import sys,json
from pathlib import Path
assert __debug__
def setup(n):
 global P,A,z,R,groups,band
 P=list(partitions(n)); idx={p:i for i,p in enumerate(P)}
 z=[n*cycle_weight(p) for p in P]
 R=exact_R1_intervals(P,[Q(1,n)]*len(P),n,pi_bracket())
 band=range((5*n+18)//19,7*n//19+1)
 def row(C,j):
  for B in partitions(n-sum(C)):
   L=tuple(sorted(B+C,reverse=True)); k=len(B)
   signs=(1,(-1)**k,1 if k==1 else -1,(-1)**(k//2),(-1)**((k+1)//2))
   yield idx[L],prod(comb(L.count(i),v) for i,v in Counter(C).items())*signs[j]
 A=[dict(row(C,0)) for s in range(n//2+1) for C in partitions(s)]
 groups=[[ [dict(row(C,j)) for C in partitions(n-s)] for j in range(5)] for s in band]
def rat(x):return dict(num=x.numerator,den=x.denominator)
def read(x):return Q(x['num'],x['den'])
def check(n,obj):
 y=list(map(read,obj['multipliers']))
 s=read(obj['frequency'])
 assert s>=0
 v=[Q(0)]*len(P)
 def add(row,c):
  for i,m in row.items():v[i]+=m*c
 for r,c in zip(A,y):add(r,c)
 j=len(A)
 for block in groups:
  cost=Q(0)
  for g,group in enumerate(block):
   cs=y[j:j+len(group)];j+=len(group)
   cost+=max(map(abs,cs))
   if '--red' in sys.argv and g>=2: continue
   for r,c in zip(group,cs):add(r,c)
  assert cost<=1
 assert j==len(y)
 pad=max([Q(0)]+[s*h-u for (_,h),u in zip(R[1:],v[1:])])
 bound=sum(w*(s*l-u-pad) for w,(l,_),u in zip(z,R,v))
 print(n,'millionths floor',bound*10**6//1,'pad',float(pad))
 return bound
if __name__=='__main__':
 path=Path(__file__).with_suffix('.json')
 gen='--generate' in sys.argv
 doc={} if gen else json.loads(path.read_text())
 for n,target in [(19,12249210),(21,5742986),(23,4798135)]:
  setup(n)
  if gen:
   import numpy as np
   vec=np.load('menu%d.npy'%n)
   raw=[round(float(x)*10**12) for x in vec[:-5*len(band)]]
   j=len(A);den=10**12
   for block in groups:
    cost=0
    for group in block:
     cost+=max(map(abs,raw[j:j+len(group)]));j+=len(group)
    den=max(den,cost)
   doc[str(n)]=dict(multipliers=[rat(Q(x,den)) for x in raw[:-1]],frequency=rat(Q(raw[-1],den)),lower=rat(Q(target,10**6)))
  obj=doc[str(n)]
  assert check(n,obj)>read(obj['lower'])==Q(target,10**6),'menu bound failed'
 if gen:path.write_text(json.dumps(doc)+'\n')
