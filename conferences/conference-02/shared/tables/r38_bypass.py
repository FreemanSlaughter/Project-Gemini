"""R38 Island 1. Exact 35-label example and one weighted singleton test."""
from r37_mark_radius import parts, z, prod, Q, Path, json
from math import comb
d=json.loads(Path(__file__).with_suffix('.json').read_text())
n=35
S={tuple(v):Q(a) for v,a in d['probabilities']}
A=[p for j in range(15) for p in parts(j)]+[(j,) for j in range(15,34)]
V={v:z(v) for v in parts(n)}
assert all(v in V and len(v)>1 and a>=0 for v,a in S.items())
B=sum(2*prod(v)*a for v,a in S.items() if len(v)==2)/34
C=sum(6*prod(v)*a for v,a in S.items() if len(v)==3)/561
assert B==1 and Q(99036,100000)<C<Q(99037,100000)
# Mix half the even-count law and half a forced 17 + even-count remainder.
# Auxiliary B=1, C=3*17*17/561, all required marks true by deletion.
aux=Q(3*17*17,561)
t=(1-C)/(aux-C)
assert 0<t<1 and (1-t)*C+t*aux==1
assert max(V[v]*a for v,a in S.items())>2*10**8
print('example support, C, auxiliary fraction',len(S),float(C),float(t))
y=d['prices']
scale=d['scale']
assert len(y)==len(A)+1==528 and max(y[508:])<=0
coeff=dict.fromkeys(V,0)
for i,p in enumerate(A):
    u=Q(0)
    for r in parts(n-sum(p)):
        v=tuple(sorted(p+r))
        x=V[v]//z(r)
        if i<510 and v in S:
            u+=x*S[v]
        coeff[v]+=y[i]*x
    if i<510:
        assert u==1,(p,u)
for v,q in coeff.items():
    if len(v)==1:
        assert q==y[0]>0
        continue
    a=2*prod(v) if len(v)==2 else 0
    b=6*prod(v) if len(v)==3 else 0
    assert 561*(34*q+y[-1]*a)<=34*scale*b,(v,q)
gap=Q(sum(y)-scale,scale)
cost=Q(-sum(y[508:-1]),scale)
print('gap, extra singleton cost, forced excess, T floor',gap,cost,float(gap/cost),float(35*gap*scale/y[0]))
assert gap>Q(53,10000) and gap/cost>Q(3,100) and 35*gap*scale/y[0]>Q(72,10000)
