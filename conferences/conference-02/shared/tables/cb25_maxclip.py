"""23 grid. Prefix sums 0..11. Two first signs. Complement indexed by size, maximum and length clipped at 4 or 5."""
import json,sys
from pathlib import Path
from math import prod,comb
from fractions import Fraction as Q
from collections import Counter
from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
assert __debug__
p=Path(__file__).with_suffix('.json')
def get(t):return [Q(x['num'],x['den']) for x in data[t]]
data=json.loads(p.read_text())
L=list(partitions(23))
index={v:i for i,v in enumerate(L)}
z=[23*cycle_weight(v) for v in L]
R=exact_R1_intervals(L,[Q(1,23)]*len(L),23,pi_bracket())
def rows(extreme):
 out={}
 for sign,sizes in [(0,range(12)),(1,(16,15)),(-1,(16,15))]:
  for k in sizes:
   for C in partitions(k):
    key=(sign,k,C if sign==0 else (min(len(C),extreme),max(C)))
    row=out.setdefault(key,Counter())
    for B in partitions(23-k):
     v=tuple(sorted(C+B,reverse=True))
     row[index[v]]+=prod(comb(v.count(i),m) for i,m in Counter(C).items())*(-1 if sign<0 and len(B)%2 else 1)
 return out.values()
A=rows(5 if '--red' in sys.argv else 4)
for s in (1,-1):
 x=get('min'+str(s))
 assert len(x)==len(z)==1255 and x[0]==0 and min(x)>=0
 d=[i-j for i,j in zip(x,z)]
 for row in A:assert sum(d[i]*m for i,m in row.items())==0,'wrong complement statistic'
 lo=sum(min(s*v*a,s*v*b) for v,(a,b) in zip(d,R))
 print(s,lo*10**6//1)
 assert lo>(Q(18,1000) if s==1 else 1)
B=rows(5)
y=get('max')
assert len(B)==len(y)==349
v=[Q(0)]*len(z)
for t,row in zip(y,B):
 for i,m in row.items():v[i]+=t*m
pad=max([Q(0)]+[b-u for (a,b),u in zip(R[1:],v[1:])])
ub=sum(m*(u+pad-a) for m,u,(a,b) in zip(z,v,R))
print('upper, millionths',-((-ub*10**6)//1))
assert ub<-Q(2499,100000)
