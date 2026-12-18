from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
from fractions import Fraction as Q
from math import comb,prod
from collections import Counter
import sys,json
from pathlib import Path
assert __debug__
n=23
P=list(partitions(n))
z=[n*cycle_weight(p) for p in P]
R=exact_R1_intervals(P,[Q(1,n)]*len(P),n,pi_bracket())
ix={p:i for i,p in enumerate(P)}
def row(C,parity=False):
    for B in partitions(n-sum(C)):
        L=tuple(sorted(B+C,reverse=True))
        yield ix[L],prod(comb(L.count(j),m) for j,m in Counter(C).items())*(-1 if parity and len(B)%2 else 1)
C=[p for i in range(12) for p in partitions(i)]
A=[dict(row(p)) for p in C]
G=[ix[(n-sum(p),)+p] for p in C]
D=[[dict(row(p,v)) for k in (16,15) for p in partitions(k)] for v in (False,True)]
def dot(r,x):return sum(x[i]*v for i,v in r.items())
if __name__=='__main__':
    laws=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert len(laws)==2
    if '--red' in sys.argv: laws[1]=laws[0]
    for sign,law in zip((-1,1),laws):
        x=[Q(0)]*len(P)
        for i,v in law.items():x[int(i)]=Q(v['num'],v['den'])
        assert min(x)==0 and x[0]==0
        f=[v-b for v,b in zip(x,z)]
        assert all(dot(r,f)==0 for r in A)
        costs=[sum(abs(dot(r,f)) for r in rows) for rows in D]
        assert max(costs)<Q(21,10)
        lo=sum(min(sign*v*l,sign*v*h) for v,(l,h) in zip(f,R))
        print(sign,[float(v) for v in costs],float(lo))
        assert lo>0,'missing sign bracket'
        hi=sum(max(sign*v*l,sign*v*h) for v,(l,h) in zip(f,R))
        assert Q(999999,10**11)<=lo<=hi<=Q(1000001,10**11)
        assert max(costs)<=Q(208086766 if sign<0 else 208125679,10**8)
    # Positive law coefficient = abs(Rminus)/(abs(Rminus)+Rplus).
    t=Q(1000001,2000000)
    assert ((1-t)*208086766+t*208125679)/10**8<Q(2081063,10**6)
    print('PASS common upper < 2.081063')
