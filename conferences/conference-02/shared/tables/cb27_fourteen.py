"""A local quartic sign law through 14. Run --red to demand extension."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import json, sys
if not __debug__: raise RuntimeError('assertions required')

def rat(q): return dict(num=q.numerator,den=q.denominator)
def subsets(seq):
    for j in range(len(seq)+1):
        yield from combinations(seq,j)
def partitions(n):
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        bit=1<<(n-1)
        yield p+(bit,)
        for i in range(len(p)):
            yield p[:i]+(p[i]|bit,)+p[i+1:]

lens=[23001,25002,44004,46008,47016,70032]
mass=[sum(x for i,x in enumerate(lens) if s>>i&1) for s in range(64)]
assert len(set(mass))==64 and all(15*abs(2*x-sum(lens))>sum(lens) for x in mass)
types=[(),(1,),(1,1),(1,1,1),(2,),(1,2),(3,)]
law={0:[32,12,2,2,12,0,0],2:[30,20,10,0,5,0,0],4:[113,0,0,0,0,0,0]}
assert sum(r[0] for r in law.values())==175
for k,probs in law.items():
    def m(C): return probs[types.index(tuple(sorted(C)))]
    for C in types:
        if len(C)+k>4: assert m(C)==0
        atoms=[]
        for B in subsets(tuple(range(len(C)))):
            left=tuple(C[i] for i in range(len(C)) if i not in B)
            neg=tuple(C[i] for i in B)
            atoms.append(sum((-1)**len(U)*m(neg+U) for U in subsets(left)))
        assert min(atoms)>=0 and sum(atoms)==probs[0]
def incidence(p):
    cnt=Counter(tuple(sorted(b.bit_count() for b in S)) for S in subsets(p)
                if 2*mass[sum(S)]<sum(lens))
    assert set(cnt)<=set(types)
    return tuple(cnt[t] for t in types)
rows=Counter()
parts=list(partitions(6))
assert len(set(parts))==len(parts)==203
for p in parts:
    rows[len(p),incidence(p)]+=1
    for S in subsets(p):
        if 2*mass[sum(S)]<sum(lens):
            rows[len(S)+1,incidence(S)]+=1
def z(k,t):
    return sum((-2)**i*Q(comb(t,i)*comb(k,i),comb(14,i)) for i in range(k+1))
def score(h,t):
    return sum(z(k,t)*sum(n*(-2)**len(C)*p for n,C,p in zip(h,types,r,strict=True))
               for k,r in law.items())/175
cases=[]
for (l,h),count in sorted(rows.items()):
    margins=[1+(-1)**(l+t)*score(h,t) for t in range(15)]
    assert min(margins)>=0,(l,h,margins)
    cases.append(dict(length=l,incidence=h,count=count,densities=list(map(rat,margins))))
h=incidence((1,2,4,8,16,32))
density=1+score(h,0)
assert density==Q(526,175)>3
assert len(cases)==17
# On 15 slots, every 14-subset has even count a.s., forcing constant signs.
# An independent check uses the pure quartic polynomial one step beyond.
red=min(1+(-1)**(l+15)*score(h,15) for l,h in rows)
print('PASS',density,len(parts),len(cases),'minimum at 15',red)
assert red<0
if '--red' in sys.argv: assert red>=0,'negative density on quartic extrapolation to t=15'
if '--red-law' in sys.argv: assert law[2][0]+law[4][0]==0,'even on every deletion forces all signs equal'
doc=dict(scope='separated patch, pure quartic, low sign laws through 14 tiny positions',
         lengths=lens,types=types,joint={k:list(map(lambda x:rat(Q(x,175)),r)) for k,r in law.items()},
         cases=cases,density=rat(density),extrapolated_min=rat(red))
path=Path(__file__).with_suffix('.json')
wire=json.dumps(doc,indent=2)+'\n'
if '--make' in sys.argv:path.write_text(wire)
assert wire==path.read_text()
