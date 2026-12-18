"""Finite controls only. No analytic estimate is tested."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def read(q):
    assert type(q['num']) is type(q['den']) is int and q['den']>0
    return Q(q['num'],q['den'])
d={k:read(x) for k,x in json.loads(Path(__file__).with_suffix('.json').read_text()).items()}
assert d['mean']==Q(70604,10**5) and d['limit']==Q(118,100)
assert d['strip_plus']==Q(9,2) and d['strip_minus']==63
assert 0<d['delta']<=Q(1,180)
eps=Q(2,5) if '--red' in sys.argv else d['budget']
cost=d['mean']+d['delta']*(d['strip_minus']+4*d['strip_plus'])+eps
print('cost',cost,'margin',d['limit']-cost)
assert cost<=d['limit'],('over budget',cost)
# Test Vaughan split, coefficientwise in formal log p. For each prime p, its
# coefficient in log n is v_p(n), and in Lambda(n) is 1[n=p^j, j>=1].
N=512
def divs(n):
    return [a for a in range(1,n+1) if n%a==0]
D=[[]]+[divs(n) for n in range(1,N+1)]
mu=[0,1]
for n in range(2,N+1):mu.append(-sum(mu[a] for a in D[n][:-1]))
count=0
for U,V in [(3,5),(8,8),(12,4)]:
    for n in range(max(U,V)+1,N+1):
        for p in D[n]:
            if len(D[p])!=2:continue
            powers=[]
            t=p
            while n%t==0:
                powers.append(t)
                t*=p
            lhs=int(n in powers)
            short=sum(mu[m]*sum((n//m)%t==0 and t>V for t in powers)
                      for m in D[n] if m<=U)
            tail=sum(mu[m]*sum((n//m)%t==0 and t>V for t in powers)
                     for m in D[n] if m>U)
            assert lhs==short+(0 if '--red-tail' in sys.argv else tail),('split',U,V,n,p,lhs,short,tail)
            count+=1
print('formal log coordinates',count)
