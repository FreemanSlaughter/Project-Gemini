"""An exact twin-free law with B=C=1 at n=30, cutoff 12.
Use beside r37_mark_radius.py and r38_refute.json.
"""
from r37_mark_radius import parts, Q, z, Counter, Path, json, prod
from math import comb
n=30
V=set(parts(n))
def check(h):
    assert all(v in V and a>=0 for v,a in h.items()) and h.get((n,),0)==0
    laws=[(Counter(v),a/z(v)) for v,a in h.items() if a]
    count=0
    for j in range(13):
        for p in parts(j):
            multiplicities=list(Counter(p).items())
            s=sum(u*prod(comb(d[i],k) for i,k in multiplicities) for d,u in laws if all(d[i]>=k for i,k in multiplicities))
            assert s==Q(1,z(p))
            count+=1
    assert count==272
    for k in [2,3]:
        yield sum(h.get(v,0)*Q((2 if k==2 else 6)*prod(v),z(v)*comb(n-1,k-1))
                  for v in V if len(v)==k)
h={tuple(v):Q(t) for v,t in json.loads(Path(__file__).with_suffix('.json').read_text())}
b,c=check(h)
assert b==1 and Q(94648,100000)<c<Q(94649,100000)
# Half even permutation, half spare 13 with even residual permutation.
g={v:Q(1 if len(v)%2==0 else 13*v.count(13)) for v in V}
b2,c2=check(g)
assert b2==1 and c2==Q(3*13*16,comb(n-1,2))
t=(1-c)/(c2-c)
assert 0<t<1
f={v:(1-t)*h.get(v,0)+t*g[v] for v in V}
assert tuple(check(f))==(1,1)
print('B=1, initial C',float(c),'auxiliary C',c2,'mixture weight',float(t))
print('T=0, B=C=1. max h',float(max(f.values())))
